package info.lifeinuk.backend.guides;

import java.nio.charset.StandardCharsets;
import java.security.MessageDigest;
import java.time.Instant;
import java.time.LocalDate;
import java.time.format.DateTimeFormatterBuilder;
import java.util.Objects;
import java.util.HexFormat;
import java.util.List;
import java.util.Map;
import java.util.Set;
import java.util.UUID;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import tools.jackson.databind.JsonNode;
import tools.jackson.databind.json.JsonMapper;

@Service
class GuideContentBatchService {
    static final Set<String> LOCALES = Set.of("zh-CN", "zh-TW", "en", "ur", "hi");
    private static final Set<String> TRANSLATIONS = Set.of("zh-TW", "en", "ur", "hi");
    private final GuideContentBatchStore batches;
    private final GuideRevisionService revisions;
    private final GuideImportReader reader;
    private final GuidePublicationService publications;
    private final GuidePublicationStore publicationHistory;
    private final JsonMapper json = JsonMapper.builder().build();

    GuideContentBatchService(GuideContentBatchStore batches, GuideRevisionService revisions,
            GuideImportReader reader, GuidePublicationService publications, GuidePublicationStore publicationHistory) {
        this.batches = batches; this.revisions = revisions;
        this.reader = reader; this.publications = publications;
        this.publicationHistory = publicationHistory;
    }

    @Transactional
    public BatchReceipt create(JsonNode request) {
        fields(request, Set.of("idempotencyKey", "policyVersion", "sourceVersion", "validFrom", "validUntil",
                "basedOnRevisionId", "source"), "batch request");
        String key = identifier(request, "idempotencyKey", 200);
        String policyVersion = identifier(request, "policyVersion", 120);
        String sourceVersion = identifier(request, "sourceVersion", 120);
        Instant validFrom = instant(request, "validFrom", false);
        Instant validUntil = instant(request, "validUntil", true);
        if (validUntil != null && !validUntil.isAfter(validFrom)) throw new IllegalArgumentException("validUntil must be after validFrom");
        UUID basedOn = request.hasNonNull("basedOnRevisionId") ? uuid(request.get("basedOnRevisionId"), "basedOnRevisionId") : null;
        if (!request.has("source") || request.get("source").isNull()) throw new IllegalArgumentException("source is required");
        var source = reader.parse(json.writeValueAsString(request.get("source")).getBytes(StandardCharsets.UTF_8));
        if (source.status() != GuideStatus.DRAFT || source.publishedAt() != null || source.evidence() == null) {
            throw new IllegalArgumentException("Chinese source must be DRAFT with null publishedAt and explicit evidence");
        }
        String sourceDigest = GuideContentDigest.digest(source);
        String requestDigest = sha256(String.join("\n", source.slug(), key, policyVersion, sourceVersion,
                validFrom.toString(), validUntil == null ? "" : validUntil.toString(), sourceDigest,
                basedOn == null ? "" : basedOn.toString()));
        batches.lockIdempotencyKey(key);
        var existing = batches.byIdempotencyKey(key);
        if (existing.isPresent()) {
            if (!requestDigest.equals(existing.get().requestDigest())) throw new IdempotencyConflict("Idempotency key was used with different content");
            return receipt(existing.get());
        }
        batches.lockSlug(source.slug());
        var revisionResult = revisions.create(source, basedOn, "n8n-content-draft", true, "content-batch:" + key);
        var revision = revisionResult.revision();
        UUID batchId = UUID.randomUUID();
        var batch = batches.insertBatch(batchId, source.slug(), revision.id(), revision.draftDigest(), key,
                requestDigest, policyVersion, sourceVersion, validFrom, validUntil, "n8n-content-draft");
        batches.addLocale(UUID.randomUUID(), batchId, "zh-CN", revision.id(), revision.canonicalForm(), revision.draftDigest());
        return receipt(batch);
    }

    @Transactional
    public LocaleReceipt translate(UUID batchId, String locale, byte[] payload) {
        requireTranslationLocale(locale);
        var batch = lockBatch(batchId);
        batches.requireOpenDraft(batch);
        var translated = reader.parse(payload);
        if (translated.status() != GuideStatus.DRAFT || translated.publishedAt() != null || translated.evidence() == null) {
            throw new IllegalArgumentException("Locale content must be DRAFT with null publishedAt and explicit evidence");
        }
        if (!batch.slug().equals(translated.slug())) throw new IllegalArgumentException("Locale slug must match the Chinese source");
        var sourceRevision = revisions.find(batch.sourceRevisionId()).orElseThrow(() -> new IllegalStateException("Source revision missing"));
        var source = revisions.definition(sourceRevision.canonicalForm());
        if (!source.category().equals(translated.category())) {
            throw new IllegalArgumentException("Locale category must match the Chinese source");
        }
        validateSourceReferences(source, translated);
        String canonical = GuideContentDigest.canonicalForm(translated);
        String hash = GuideContentDigest.digest(translated);
        var stored = batches.replaceLocale(UUID.randomUUID(), batchId, locale, batch.sourceRevisionId(), canonical, hash);
        return localeReceipt(stored);
    }

    @Transactional
    public LocaleReceipt failTranslation(UUID batchId, String locale, String failureCode) {
        requireTranslationLocale(locale);
        if (!Set.of("MODEL_ERROR", "INVALID_OUTPUT", "SOURCE_MISMATCH", "TIMEOUT").contains(failureCode)) {
            throw new IllegalArgumentException("Unsupported failure code");
        }
        var batch = lockBatch(batchId);
        batches.requireOpenDraft(batch);
        return localeReceipt(batches.failLocale(UUID.randomUUID(), batchId, locale, batch.sourceRevisionId(), failureCode));
    }

    @Transactional
    public LocaleReceipt review(UUID batchId, String locale, JsonNode request, String reviewer) {
        if (!LOCALES.contains(locale)) throw new IllegalArgumentException("Unsupported locale");
        fields(request, Set.of("contentHash", "passed", "findings"), "review request");
        String hash = text(request, "contentHash", 64);
        if (!Set.of("claude-independent", "mock-adapter", "codex-local-review").contains(reviewer)) {
            throw new IllegalArgumentException("Unsupported authenticated reviewer identity");
        }
        if (!hash.matches("[0-9a-f]{64}")) throw new IllegalArgumentException("contentHash must be lower-case SHA-256");
        if (!request.has("passed") || !request.get("passed").isBoolean()) throw new IllegalArgumentException("passed must be boolean");
        JsonNode findings = request.get("findings");
        if (findings == null || !findings.isArray() || findings.size() > 100) throw new IllegalArgumentException("findings must be an array of at most 100 items");
        String result = json.writeValueAsString(findings);
        if (result.length() > 64_000) throw new IllegalArgumentException("review findings exceed the size limit");
        var batch = lockBatch(batchId);
        batches.requireOpenDraft(batch);
        var reviewed = batches.review(batchId, locale, hash, result, reviewer, request.get("passed").booleanValue());
        return localeReceipt(reviewed);
    }

    @Transactional(readOnly = true)
    public BatchDetail detail(UUID batchId) {
        var batch = batches.byId(batchId).orElseThrow(() -> new NotFound("Batch not found"));
        return new BatchDetail(receipt(batch), batches.locales(batchId).stream().map(GuideContentBatchService::localeReceipt).toList());
    }

    @Transactional(readOnly = true)
    public List<BatchReceipt> recentBatches() {
        return batches.recentBatches(100).stream().map(GuideContentBatchService::receipt).toList();
    }

    @Transactional(readOnly = true)
    public OwnerBatchDetail ownerDetail(UUID batchId) {
        var batch = batches.byId(batchId).orElseThrow(() -> new NotFound("Batch not found"));
        var stored = batches.locales(batchId);
        var locales = stored.stream().map(row -> new OwnerLocaleDetail(
                row.id(), row.batchId(), row.locale(), row.sourceRevisionId(), row.canonicalForm(), row.contentHash(),
                row.validationStatus(), row.reviewStatus(), row.reviewedHash(), row.reviewResult(), row.reviewer(), row.failureCode())).toList();
        String reviewDigest = "READY".equals(batch.status()) && fiveReviewed(stored) ? adoptionDigest(batch, stored) : null;
        JsonNode retirement = "RETIRED".equals(batch.status()) ? json.readTree(batches.retirement(batchId)) : null;
        return new OwnerBatchDetail(receipt(batch), batch.policyVersion(), batch.sourceVersion(), locales, reviewDigest, retirement);
    }

    @Transactional(readOnly = true)
    public TranslationPackage translationPackage(UUID batchId) {
        var batch = batches.byId(batchId).orElseThrow(() -> new NotFound("Batch not found"));
        var sourceLocale = batches.locale(batchId, "zh-CN").orElseThrow(() -> new IllegalStateException("Chinese source is missing"));
        JsonNode guide = parseCanonicalGuide(sourceLocale.canonicalForm());
        var source = reader.parse(json.writeValueAsString(guide).getBytes(StandardCharsets.UTF_8));
        String digest = GuideContentDigest.digest(source);
        if (!digest.equals(batch.sourceDigest()) || !digest.equals(sourceLocale.contentHash())) {
            throw new IllegalStateException("Stored Chinese source hash does not match its content");
        }
        var template = json.createObjectNode();
        template.put("contractVersion", "translation-package-v1");
        template.put("batchId", batch.id().toString());
        template.put("sourceRevisionId", batch.sourceRevisionId().toString());
        template.put("sourceContentHash", digest);
        var translations = template.putArray("translations");
        for (String locale : List.of("zh-TW", "en", "ur", "hi")) {
            var item = translations.addObject();
            item.put("locale", locale);
            item.put("sourceRevisionId", batch.sourceRevisionId().toString());
            item.put("sourceContentHash", digest);
            item.set("guide", guide.deepCopy());
        }
        var instructions = "Translate the Guide content into zh-TW, en, ur and hi. Translate title, summary, content, evidence[].statement and evidence[].supports[].note. Preserve Guide structure, slug, category, status, dates, source references, evidence keys, support sourceKey values, locators and excerpts exactly. Keep status DRAFT and publishedAt null. Return only the JSON object in responseTemplate, with all four entries retained; do not add fields or change batchId/sourceRevisionId/sourceContentHash.";
        return new TranslationPackage("translation-package-v1", batch.id(), batch.slug(), batch.sourceRevisionId(), digest,
                guide, List.of("zh-TW", "en", "ur", "hi"), instructions, template);
    }

    @Transactional
    public List<LocaleReceipt> importTranslations(UUID batchId, JsonNode request) {
        fields(request, Set.of("contractVersion", "batchId", "sourceRevisionId", "sourceContentHash", "translations"),
                "translation package");
        if (!"translation-package-v1".equals(text(request, "contractVersion", 80))) {
            throw new IllegalArgumentException("contractVersion must be translation-package-v1");
        }
        UUID suppliedBatch = uuid(request.get("batchId"), "batchId");
        UUID suppliedSourceRevision = uuid(request.get("sourceRevisionId"), "sourceRevisionId");
        String suppliedHash = text(request, "sourceContentHash", 64);
        var batch = lockBatch(batchId);
        if (!batch.id().equals(suppliedBatch) || !batch.sourceRevisionId().equals(suppliedSourceRevision)
                || !batch.sourceDigest().equals(suppliedHash)) {
            throw new GuideContentBatchStore.StaleLocaleRevision("Translation package is linked to a different or stale Chinese source revision");
        }
        if (batches.latestForSlug(batch.slug()).map(latest -> !latest.id().equals(batchId)).orElse(true)) {
            throw new GuideContentBatchStore.StaleLocaleRevision("A newer Guide batch exists; export translations from the latest source");
        }
        batches.requireOpenDraft(batch);
        var entries = request.get("translations");
        if (entries == null || !entries.isArray() || entries.size() != 4) {
            throw new IllegalArgumentException("translations must contain exactly zh-TW, en, ur and hi");
        }
        var expectedLocales = Set.of("zh-TW", "en", "ur", "hi");
        var found = new java.util.HashSet<String>();
        var validated = new java.util.ArrayList<ValidatedTranslation>();
        var sourceRow = batches.locale(batchId, "zh-CN").orElseThrow();
        var source = reader.parse(json.writeValueAsString(parseCanonicalGuide(sourceRow.canonicalForm())).getBytes(StandardCharsets.UTF_8));
        if (!GuideContentDigest.digest(source).equals(batch.sourceDigest())) {
            throw new GuideContentBatchStore.StaleLocaleRevision("Chinese source content no longer matches its stored hash");
        }
        for (int index = 0; index < entries.size(); index++) {
            var entry = entries.get(index);
            fields(entry, Set.of("locale", "sourceRevisionId", "sourceContentHash", "guide"), "translations[" + index + "]");
            String locale = text(entry, "locale", 8);
            if (!expectedLocales.contains(locale) || !found.add(locale)) {
                throw new IllegalArgumentException("translations contains an unsupported or duplicate locale: " + locale);
            }
            if (!suppliedSourceRevision.equals(uuid(entry.get("sourceRevisionId"), "translations[" + index + "].sourceRevisionId"))
                    || !suppliedHash.equals(text(entry, "sourceContentHash", 64))) {
                throw new GuideContentBatchStore.StaleLocaleRevision("A translation does not reference the exact exported Chinese revision and hash");
            }
            var guide = entry.get("guide");
            if (guide == null || !guide.isObject()) throw new IllegalArgumentException("translations[" + index + "].guide must be an object");
            var definition = reader.parse(json.writeValueAsString(guide).getBytes(StandardCharsets.UTF_8));
            if (definition.status() != GuideStatus.DRAFT || definition.publishedAt() != null || definition.evidence() == null)
                throw new IllegalArgumentException("Imported locale content must remain DRAFT with explicit evidence and null publishedAt");
            if (!batch.slug().equals(definition.slug()) || !source.category().equals(definition.category()))
                throw new IllegalArgumentException("Imported locale slug and category must match the Chinese source");
            validateSourceReferences(source, definition);
            validated.add(new ValidatedTranslation(locale, json.writeValueAsString(guide).getBytes(StandardCharsets.UTF_8)));
        }
        if (!found.equals(expectedLocales)) throw new IllegalArgumentException("translations must contain exactly zh-TW, en, ur and hi");
        var results = new java.util.ArrayList<LocaleReceipt>();
        for (var translation : validated) results.add(translate(batchId, translation.locale(), translation.payload()));
        return List.copyOf(results);
    }

    private JsonNode parseCanonicalGuide(String canonical) {
        try {
            JsonNode guide = json.readTree(canonical.getBytes(StandardCharsets.UTF_8));
            if (!(guide instanceof tools.jackson.databind.node.ObjectNode object))
                throw new IllegalStateException("Stored canonical Guide content is not an object");
            object.remove("canonicalization");
            return object;
        } catch (tools.jackson.core.JacksonException invalid) {
            throw new IllegalStateException("Stored canonical Guide content is invalid", invalid);
        }
    }

    @Transactional(readOnly = true)
    public ExpiryReport expiryReport() {
        return new ExpiryReport(Instant.now(), batches.expiryCandidates());
    }

    @Transactional
    public JsonNode retire(UUID batchId, JsonNode request, String actor) {
        actor = GuideRevisionService.operator(actor);
        fields(request, Set.of("expectReviewDigest", "reason"), "retirement request");
        String expected = text(request, "expectReviewDigest", 64);
        if (!expected.matches("[0-9a-f]{64}")) {
            throw new IllegalArgumentException("expectReviewDigest must be lower-case SHA-256");
        }
        String reason = text(request, "reason", 2000).strip();
        if (reason.indexOf('\0') >= 0) throw new IllegalArgumentException("reason contains a null character");
        var batch = lockBatch(batchId);
        if ("RETIRED".equals(batch.status())) {
            var audit = json.readTree(batches.retirement(batchId));
            if (!expected.equals(audit.get("reviewDigest").stringValue()) || !actor.equals(audit.get("actor").stringValue())
                    || !reason.equals(audit.get("reason").stringValue())) {
                throw new IdempotencyConflict("Retirement request differs from the recorded decision");
            }
            return audit;
        }
        if (!"READY".equals(batch.status()) || batch.approvedAt() != null) {
            throw new GuideContentBatchStore.IncompleteBatch("Only an unpublished READY batch can be retired");
        }
        // Same lock order as the unified publisher. The second lock also fences direct revision publication.
        publicationHistory.lockSlug(batch.slug());
        if (publicationHistory.forRevision(batch.sourceRevisionId()).isPresent()
                || batches.currentLocales(batch.slug()).stream().anyMatch(row -> row.batchId().equals(batchId))) {
            throw new GuideContentBatchStore.IncompleteBatch("A published batch cannot be retired");
        }
        var locales = batches.locales(batchId);
        if (!fiveReviewed(locales) || !expected.equals(adoptionDigest(batch, locales))) {
            throw new GuideContentBatchStore.StaleLocaleRevision("The batch review evidence has changed");
        }
        var revision = revisions.find(batch.sourceRevisionId()).orElseThrow();
        var audit = json.createObjectNode().put("batchId", batchId.toString()).put("slug", batch.slug())
                .put("status", "RETIRED").put("actor", actor).put("retiredAt", Instant.now().toString())
                .put("reason", reason).put("reviewDigest", expected)
                .put("sourceRevisionId", batch.sourceRevisionId().toString()).put("sourceDigest", batch.sourceDigest())
                .put("basedOnRevisionId", revision.basedOnRevisionId() == null ? null : revision.basedOnRevisionId().toString());
        var reviews = audit.putArray("locales");
        for (var locale : locales) {
            reviews.addObject().put("locale", locale.locale()).put("localeRevisionId", locale.id().toString())
                    .put("contentHash", locale.contentHash()).put("reviewedHash", locale.reviewedHash());
        }
        return json.readTree(batches.retire(batchId, json.writeValueAsString(audit)));
    }

    @Transactional
    public BatchReceipt approve(UUID batchId, String actor) {
        actor = GuideRevisionService.operator(actor);
        var batch = lockBatch(batchId);
        requireLatestBatch(batch, batchId);
        if (batch.validUntil() != null && !batch.validUntil().isAfter(Instant.now())) {
            batches.expire(batchId);
            throw new IllegalStateException("Expired content cannot be approved");
        }
        batches.approve(batchId, actor);
        return receipt(batches.byId(batchId).orElseThrow());
    }

    @Transactional
    public BatchReceipt publish(UUID batchId, PublishRequest request, String actor) {
        actor = GuideRevisionService.operator(actor);
        var batch = lockBatch(batchId);
        requireLatestBatch(batch, batchId);
        if (!"APPROVED".equals(batch.status())) throw new GuideContentBatchStore.IncompleteBatch("Batch needs explicit human approval");
        if (batch.validUntil() != null && !batch.validUntil().isAfter(Instant.now())) {
            batches.expire(batchId);
            throw new IllegalStateException("Expired content cannot be published");
        }
        if (batch.validFrom().isAfter(Instant.now())) {
            throw new IllegalStateException("Content cannot be published before its validity begins");
        }
        var revisionsForBatch = batches.locales(batchId);
        if (!fiveReviewed(revisionsForBatch)) throw new GuideContentBatchStore.IncompleteBatch("Batch review hashes are incomplete or stale");
        publications.publish(new GuidePublicationService.PublishRequest(batch.sourceRevisionId(), batch.sourceDigest(),
                request.expectCurrentPublicationId(), request.checklistId(), request.verifiedOn(), true, actor));
        batches.publish(batchId);
        return receipt(batches.byId(batchId).orElseThrow());
    }

    /** The reviewed release manifest is checked under the same locks as the two state transitions. */
    @Transactional
    public BatchReceipt publishRelease(UUID batchId, GuideReleaseManifest.Release release,
            GuideReleaseManifest.BatchPin checkpoint) {
        var batch = lockBatch(batchId);
        requireLatestBatch(batch, batchId);
        var manifest = release.manifest();
        var article = manifest.articles().get(batch.slug());
        var revision = revisions.find(batch.sourceRevisionId()).orElseThrow();
        requireRelease(article != null && manifest.validFrom() != null && manifest.verifiedOn() != null
                && manifest.validFrom().equals(batch.validFrom()) && batch.validUntil() == null
                && revisions.definition(revision.canonicalForm()).category().equals(article.category())
                && article.variants() != null && article.variants().keySet().equals(LOCALES)
                && article.variants().values().stream().allMatch(Objects::nonNull));
        var locales = batches.locales(batchId);
        requireRelease(batchId.equals(checkpoint.batchId()) && batch.sourceRevisionId().equals(checkpoint.sourceRevisionId())
                && fiveReviewed(locales) && locales.stream().allMatch(row ->
                new GuideReleaseManifest.LocalePin(row.id(), row.contentHash()).equals(checkpoint.locales().get(row.locale()))
                && "claude-independent".equals(row.reviewer())
                && row.contentHash().equals(article.variants().get(row.locale()).contentSha256())
                && row.contentHash().equals(GuideReleaseManifest.digest(row.canonicalForm()))));
        var parent = article.predecessor();
        requireRelease(Objects.equals(revision.basedOnRevisionId(), parent == null ? null : parent.sourceRevisionId()));
        if (article.adoptDigest() == null) {
            String source = "unified:" + release.manifestSha256();
            requireRelease("guide-release-v2".equals(batch.policyVersion()) && source.equals(batch.sourceVersion())
                    && (source + ":" + GuideReleaseManifest.digest(batch.slug())).equals(batch.idempotencyKey()));
            JsonNode findings = json.valueToTree(List.of(Map.of(
                    "source", "Reviewed main release manifest and technical editorial validation",
                    "manifestSha256", release.manifestSha256(),
                    "verifiedOn", manifest.verifiedOn().toString(),
                    "limitations", "Independent professional and fluent human-language review are outside this technical check.")));
            requireRelease(locales.stream().allMatch(row -> row.reviewResult() != null
                    && findings.equals(json.readTree(row.reviewResult()))));
        } else {
            requireRelease(parent != null && article.adoptDigest().equals(adoptionDigest(batch, locales)));
        }
        publicationHistory.lockSlug(batch.slug());
        var open = publicationHistory.open(batch.slug());
        String checklist = GuideQualityGate.Checklist.forCategory(article.category()).id;
        if ("PUBLISHED".equals(batch.status())) {
            var published = open.orElseThrow(GuideReleaseManifest.Refused::new);
            requireRelease(published.revisionId().equals(batch.sourceRevisionId())
                    && release.sameRelease(batch.approvedBy()) && published.publishedBy().equals(batch.approvedBy())
                    && checklist.equals(published.checklistId()) && manifest.verifiedOn().equals(published.verifiedOn())
                    && batches.currentLocales(batch.slug()).size() == LOCALES.size()
                    && batches.currentLocales(batch.slug()).stream().allMatch(pointer ->
                        pointer.batchId().equals(batchId) && locales.stream().anyMatch(locale ->
                            locale.locale().equals(pointer.locale()) && locale.id().equals(pointer.revisionId()))));
            return receipt(batch);
        }
        requireRelease("READY".equals(batch.status()));
        if (parent == null) {
            requireRelease(open.isEmpty() && publicationHistory.history(batch.slug()).isEmpty()
                    && !publicationHistory.projectionExists(batch.slug()));
        } else {
            requireRelease(open.isPresent() && open.get().revisionId().equals(parent.sourceRevisionId())
                    && parent.contentHashes().keySet().equals(LOCALES)
                    && LOCALES.stream().allMatch(locale -> batches.current(batch.slug(), locale)
                        .filter(row -> row.sourceRevisionId().equals(parent.sourceRevisionId())
                            && row.contentHash().equals(parent.contentHashes().get(locale))).isPresent()));
        }
        String actor = release.actor();
        approve(batchId, actor);
        return publish(batchId, new PublishRequest(open.map(GuidePublicationStore.Publication::id).orElse(null),
                checklist, manifest.verifiedOn()), actor);
    }

    static String adoptionDigest(GuideContentBatchStore.Batch batch, List<GuideContentBatchStore.LocaleRevision> locales) {
        var time = new DateTimeFormatterBuilder().appendInstant(6).toFormatter();
        var lines = new java.util.ArrayList<>(List.of("guide-release-adoption-v1", batch.id().toString(),
                batch.sourceRevisionId().toString(), batch.policyVersion(), batch.sourceVersion(),
                time.format(batch.validFrom()), batch.validUntil() == null ? "" : time.format(batch.validUntil())));
        locales.stream().sorted(java.util.Comparator.comparing(GuideContentBatchStore.LocaleRevision::locale))
                .forEach(row -> lines.add(String.join(":", row.locale(), row.id().toString(), row.contentHash(),
                        row.reviewer(), time.format(row.reviewedAt()), GuideReleaseManifest.digest(row.reviewResult()))));
        return GuideReleaseManifest.digest(String.join("\n", lines));
    }

    private static void requireRelease(boolean condition) {
        if (!condition) throw new GuideReleaseManifest.Refused();
    }

    private GuideContentBatchStore.Batch lockBatch(UUID batchId) {
        var batch = batches.byId(batchId).orElseThrow(() -> new NotFound("Batch not found"));
        batches.lockSlug(batch.slug());
        return batches.byId(batchId).orElseThrow(() -> new NotFound("Batch not found"));
    }

    private static BatchReceipt receipt(GuideContentBatchStore.Batch batch) {
        return new BatchReceipt(batch.id(), batch.slug(), batch.sourceRevisionId(), batch.sourceDigest(), batch.status(),
                batch.validFrom(), batch.validUntil());
    }
    private static LocaleReceipt localeReceipt(GuideContentBatchStore.LocaleRevision row) {
        return new LocaleReceipt(row.id(), row.batchId(), row.locale(), row.sourceRevisionId(), row.contentHash(),
                row.validationStatus(), row.reviewStatus(), row.reviewedHash(), row.failureCode(), row.reviewer());
    }
    private static boolean fiveReviewed(List<GuideContentBatchStore.LocaleRevision> rows) {
        return LOCALES.size() == rows.size() && rows.stream().allMatch(row -> "VALID".equals(row.validationStatus())
                && "PASSED".equals(row.reviewStatus()) && row.contentHash().equals(row.reviewedHash()));
    }
    private void requireLatestBatch(GuideContentBatchStore.Batch batch, UUID batchId) {
        if (batches.latestForSlug(batch.slug()).map(latest -> !latest.id().equals(batchId)).orElse(true)) {
            throw new GuideContentBatchStore.StaleLocaleRevision(
                    "A newer Guide batch exists; superseded batches cannot be approved or published");
        }
    }
    private static void requireTranslationLocale(String locale) {
        if (!TRANSLATIONS.contains(locale)) throw new IllegalArgumentException("Only zh-TW, en, ur and hi are translation locales");
    }
    static void validateSourceReferences(GuideImportDefinition source, GuideImportDefinition translated) {
        if (!source.sources().equals(translated.sources())) {
            throw new IllegalArgumentException("Locale source references, organisations and titles must match the Chinese source in order");
        }
        var sourceEvidence = source.evidence().stream().map(GuideImportDefinition.Evidence::key).sorted().toList();
        var translatedEvidence = translated.evidence().stream().map(GuideImportDefinition.Evidence::key).sorted().toList();
        if (!sourceEvidence.equals(translatedEvidence)) throw new IllegalArgumentException("Locale evidence keys must match the Chinese source");
        for (int i = 0; i < source.evidence().size(); i++) {
            var sourceItem = source.evidence().get(i);
            var translatedItem = translated.evidence().stream().filter(item -> item.key().equals(sourceItem.key())).findFirst().orElseThrow();
            if (sourceItem.supports().size() != translatedItem.supports().size()) {
                throw new IllegalArgumentException("Locale evidence support count must match the Chinese source");
            }
            for (int supportIndex = 0; supportIndex < sourceItem.supports().size(); supportIndex++) {
                var sourceSupport = sourceItem.supports().get(supportIndex);
                var translatedSupport = translatedItem.supports().get(supportIndex);
                if (!sourceSupport.sourceKey().equals(translatedSupport.sourceKey())
                        || !java.util.Objects.equals(sourceSupport.locator(), translatedSupport.locator())
                        || !java.util.Objects.equals(sourceSupport.excerpt(), translatedSupport.excerpt())) {
                    throw new IllegalArgumentException("Locale evidence source keys, locators and excerpts must match the Chinese source exactly");
                }
            }
        }
    }
    private static void fields(JsonNode node, Set<String> allowed, String label) {
        if (node == null || !node.isObject()) throw new IllegalArgumentException(label + " must be an object");
        for (var field : node.properties()) if (!allowed.contains(field.getKey())) throw new IllegalArgumentException(label + " contains unsupported field: " + field.getKey());
    }
    private static String identifier(JsonNode node, String name, int max) {
        String value = text(node, name, max);
        if (!value.matches("[A-Za-z0-9][A-Za-z0-9._:-]{0," + (max - 1) + "}")) throw new IllegalArgumentException(name + " has invalid characters");
        return value;
    }
    private static String text(JsonNode node, String name, int max) {
        var value = node.get(name);
        if (value == null || !value.isString() || value.stringValue().isBlank() || value.stringValue().length() > max) {
            throw new IllegalArgumentException(name + " is required and must be bounded text");
        }
        return value.stringValue();
    }
    private static Instant instant(JsonNode node, String name, boolean nullable) {
        var value = node.get(name);
        if ((value == null || value.isNull()) && nullable) return null;
        if (value == null || !value.isString()) throw new IllegalArgumentException(name + " must be an ISO instant");
        try { return Instant.parse(value.stringValue()); }
        catch (RuntimeException invalid) { throw new IllegalArgumentException(name + " must be an ISO instant"); }
    }
    private static UUID uuid(JsonNode value, String name) {
        if (value == null || !value.isString()) throw new IllegalArgumentException(name + " must be a UUID");
        try { return UUID.fromString(value.stringValue()); }
        catch (IllegalArgumentException invalid) { throw new IllegalArgumentException(name + " must be a UUID"); }
    }
    private static String sha256(String value) {
        try { return HexFormat.of().formatHex(MessageDigest.getInstance("SHA-256").digest(value.getBytes(StandardCharsets.UTF_8))); }
        catch (java.security.NoSuchAlgorithmException impossible) { throw new IllegalStateException(impossible); }
    }

    record BatchReceipt(UUID batchId, String slug, UUID sourceRevisionId, String sourceContentHash, String status,
            Instant validFrom, Instant validUntil) { }
    record BatchDetail(BatchReceipt batch, List<LocaleReceipt> locales) { }
    record OwnerBatchDetail(BatchReceipt batch, String policyVersion, String sourceVersion, List<OwnerLocaleDetail> locales,
            String reviewDigest, JsonNode retirement) { }
    record OwnerLocaleDetail(UUID localeRevisionId, UUID batchId, String locale, UUID sourceRevisionId,
            String canonicalContent, String contentHash, String validationStatus, String reviewStatus,
            String reviewedHash, String reviewResult, String reviewer, String failureCode) { }
    record TranslationPackage(String contractVersion, UUID batchId, String slug, UUID sourceRevisionId,
            String sourceContentHash, JsonNode sourceGuide, List<String> requiredLocales, String instructions,
            JsonNode responseTemplate) { }
    private record ValidatedTranslation(String locale, byte[] payload) { }
    record ExpiryReport(Instant generatedAt, List<GuideContentBatchStore.ExpiryCandidate> candidates) { }
    record LocaleReceipt(UUID localeRevisionId, UUID batchId, String locale, UUID sourceRevisionId, String contentHash,
            String validationStatus, String reviewStatus, String reviewedHash, String failureCode, String reviewer) { }
    record PublishRequest(UUID expectCurrentPublicationId, String checklistId, LocalDate verifiedOn) { }
    static class IdempotencyConflict extends IllegalStateException { IdempotencyConflict(String message) { super(message); } }
    static class NotFound extends IllegalArgumentException { NotFound(String message) { super(message); } }
}
