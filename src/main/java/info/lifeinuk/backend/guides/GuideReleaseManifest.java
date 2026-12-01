package info.lifeinuk.backend.guides;

import java.nio.charset.StandardCharsets;
import java.security.MessageDigest;
import java.security.NoSuchAlgorithmException;
import java.time.Instant;
import java.time.LocalDate;
import java.util.Base64;
import java.util.HexFormat;
import java.util.Map;
import java.util.UUID;
import tools.jackson.core.StreamReadFeature;
import tools.jackson.databind.DeserializationFeature;
import tools.jackson.databind.json.JsonMapper;

/** Reviewed release data supplied by the authenticated fixed publisher. */
final class GuideReleaseManifest {
    private static final JsonMapper JSON = JsonMapper.builder().enable(StreamReadFeature.STRICT_DUPLICATE_DETECTION)
            .enable(DeserializationFeature.FAIL_ON_TRAILING_TOKENS).build();

    private GuideReleaseManifest() {}

    static Release parse(Request request) {
        if (request.manifest() == null || request.manifest().length() > 256_000
                || !matches(request.manifestSha256(), "[0-9a-f]{64}")
                || !matches(request.runId(), "[1-9][0-9]{0,14}") || !matches(request.attempt(), "[1-9][0-9]{0,4}")
                || request.batch() == null || request.batch().locales() == null
                || !request.batch().locales().keySet().equals(GuideContentBatchService.LOCALES)) throw new Refused();
        try {
            byte[] raw = Base64.getDecoder().decode(request.manifest());
            if (!digest(raw).equals(request.manifestSha256())) throw new Refused();
            Manifest manifest = JSON.readValue(raw, Manifest.class);
            if (!"guide-release-v2".equals(manifest.schema()) || manifest.articles() == null
                    || manifest.articles().isEmpty() || manifest.articles().size() > 20) throw new Refused();
            return new Release(request.manifestSha256(), request.runId(), request.attempt(), manifest);
        } catch (RuntimeException invalid) {
            throw new Refused();
        }
    }

    private static boolean matches(String value, String regex) {
        return value != null && value.matches(regex);
    }

    private static String digest(byte[] raw) {
        try {
            return HexFormat.of().formatHex(MessageDigest.getInstance("SHA-256").digest(raw));
        } catch (NoSuchAlgorithmException unavailable) {
            throw new IllegalStateException(unavailable);
        }
    }

    static String digest(String text) { return digest(text.getBytes(StandardCharsets.UTF_8)); }

    record Request(String manifest, String manifestSha256, String runId, String attempt, BatchPin batch) {}
    record BatchPin(UUID batchId, UUID sourceRevisionId, Map<String, LocalePin> locales) {}
    record LocalePin(UUID localeRevisionId, String contentHash) {}
    record Manifest(String schema, LocalDate verifiedOn, Instant validFrom, Map<String, Article> articles) {}
    record Article(String category, Parent predecessor, String adoptDigest, Map<String, Variant> variants) {}
    record Parent(UUID sourceRevisionId, Map<String, String> contentHashes) {}
    record Variant(String fileSha256, String contentSha256) {}

    record Release(String manifestSha256, String runId, String attempt, Manifest manifest) {
        String actor() { return "github:" + runId + ":" + attempt + ":" + manifestSha256; }
        boolean sameRelease(String actor) {
            return actor != null && actor.matches("github:[1-9][0-9]{0,14}:[1-9][0-9]{0,4}:" + manifestSha256);
        }
    }

    static class Refused extends RuntimeException {
        Refused() { super("Editorial publication differs from the reviewed release"); }
    }
}
