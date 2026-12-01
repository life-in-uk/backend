package info.lifeinuk.backend.guides;

import java.nio.charset.StandardCharsets;
import java.security.GeneralSecurityException;
import java.security.KeyFactory;
import java.security.MessageDigest;
import java.security.PublicKey;
import java.security.Signature;
import java.security.spec.X509EncodedKeySpec;
import java.time.Instant;
import java.time.LocalDate;
import java.util.Base64;
import java.util.HexFormat;
import java.util.Map;
import java.util.UUID;
import javax.crypto.Mac;
import javax.crypto.spec.SecretKeySpec;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.stereotype.Component;
import tools.jackson.core.StreamReadFeature;
import tools.jackson.databind.DeserializationFeature;
import tools.jackson.databind.json.JsonMapper;

/** Verifies a narrowly scoped authorization signed by the protected GitHub publisher's KMS key. */
@Component
class GuideReleaseAuthorization {
    private static final JsonMapper JSON = JsonMapper.builder().enable(StreamReadFeature.STRICT_DUPLICATE_DETECTION)
            .enable(DeserializationFeature.FAIL_ON_TRAILING_TOKENS).build();
    private final PublicKey publicKey;
    private final String audience;
    private final byte[] runnerKey;

    GuideReleaseAuthorization(@Value("${life-in-uk.editorial.release-public-key:}") String encodedKey,
            @Value("${life-in-uk.editorial.release-audience:}") String audience,
            @Value("${life-in-uk.editorial.release-runner-key:}") String runnerKey) {
        this.audience = audience;
        try {
            if (!(encodedKey.isBlank() && audience.isBlank() && runnerKey.isBlank())
                    && (encodedKey.isBlank()
                    || !matches(audience, "lifeinuk-backend-editorial:(919693204623:production|(?!919693204623)[0-9]{12}:sandbox)")
                    || !matches(runnerKey, "[0-9a-f]{64}"))) {
                throw new IllegalArgumentException("Incomplete or invalid editorial release configuration");
            }
            this.runnerKey = runnerKey.isBlank() ? null : HexFormat.of().parseHex(runnerKey);
            publicKey = encodedKey.isBlank() ? null : KeyFactory.getInstance("RSA")
                    .generatePublic(new X509EncodedKeySpec(Base64.getDecoder().decode(encodedKey)));
        } catch (IllegalArgumentException | GeneralSecurityException invalid) {
            throw new IllegalStateException("Invalid editorial release verification key", invalid);
        }
    }

    Authorized verify(String token, String encodedManifest) {
        if (publicKey == null || token == null || token.length() > 4096 || encodedManifest == null
                || encodedManifest.length() > 256_000) throw new Refused();
        try {
            String[] parts = token.split("\\.", -1);
            if (parts.length != 2) throw new Refused();
            byte[] claimBytes = Base64.getUrlDecoder().decode(parts[0]);
            Signature signature = Signature.getInstance("SHA256withRSA");
            signature.initVerify(publicKey);
            signature.update(claimBytes);
            if (!signature.verify(Base64.getUrlDecoder().decode(parts[1]))) throw new Refused();
            Claim claim = JSON.readValue(claimBytes, Claim.class);
            byte[] manifestBytes = Base64.getDecoder().decode(encodedManifest);
            Instant now = Instant.now();
            if (!audience.equals(claim.audience()) || !digest(manifestBytes).equals(claim.manifestSha256())
                    || !matches(claim.commit(), "[0-9a-f]{40}") || !matches(claim.packageSha256(), "[0-9a-f]{64}")
                    || !matches(claim.packageVersion(), "[A-Za-z0-9._~+/=-]{1,1024}") || "null".equals(claim.packageVersion())
                    || !matches(claim.runId(), "[1-9][0-9]{0,14}") || !matches(claim.attempt(), "[1-9][0-9]{0,4}")
                    || claim.issuedAt() > now.plusSeconds(30).getEpochSecond()
                    || claim.issuedAt() < now.minusSeconds(1800).getEpochSecond()
                    || claim.expiresAt() <= now.getEpochSecond() || claim.expiresAt() <= claim.issuedAt()
                    || claim.expiresAt() - claim.issuedAt() > 1800) throw new Refused();
            Manifest manifest = JSON.readValue(manifestBytes, Manifest.class);
            if (!"guide-release-v2".equals(manifest.schema()) || manifest.articles() == null
                    || manifest.articles().isEmpty() || manifest.articles().size() > 20) throw new Refused();
            return new Authorized(claim, manifest);
        } catch (GeneralSecurityException | RuntimeException invalid) {
            throw new Refused();
        }
    }

    Checkpoint verifyRunner(String encodedProof, String proofMac, String token, UUID batchId) {
        if (runnerKey == null || encodedProof == null || encodedProof.length() > 8192
                || !matches(proofMac, "[0-9a-f]{64}")) throw new Refused();
        try {
            byte[] proof = Base64.getDecoder().decode(encodedProof);
            Mac mac = Mac.getInstance("HmacSHA256");
            mac.init(new SecretKeySpec(runnerKey, "HmacSHA256"));
            if (!MessageDigest.isEqual(mac.doFinal(proof), HexFormat.of().parseHex(proofMac))) throw new Refused();
            RunnerProof verified = JSON.readValue(proof, RunnerProof.class);
            Checkpoint cp = verified.checkpoint();
            if (!"editorial-publication-v1".equals(verified.purpose()) || !audience.equals(verified.audience())
                    || !digest(token).equals(verified.authorizationSha256())
                    || !matches(verified.backupName(), "life_in_uk-[0-9]{8}T[0-9]{6}Z-pre-unified-editorial[.]dump")
                    || !matches(verified.backupSha256(), "[0-9a-f]{64}")
                    || !matches(verified.importReceiptSha256(), "[0-9a-f]{64}")
                    || cp == null || !batchId.equals(cp.batchId()) || cp.sourceRevisionId() == null
                    || cp.locales() == null || !cp.locales().keySet().equals(GuideContentBatchService.LOCALES)) {
                throw new Refused();
            }
            return cp;
        } catch (GeneralSecurityException | RuntimeException invalid) {
            throw new Refused();
        }
    }

    record RunnerProof(String purpose, String audience, String authorizationSha256, String backupName,
            String backupSha256, String importReceiptSha256, Checkpoint checkpoint) {}
    record Checkpoint(UUID batchId, UUID sourceRevisionId, Map<String, LocalePin> locales) {}
    record LocalePin(UUID localeRevisionId, String contentHash) {}

    static String digest(byte[] bytes) {
        try {
            return HexFormat.of().formatHex(MessageDigest.getInstance("SHA-256").digest(bytes));
        } catch (GeneralSecurityException unavailable) {
            throw new IllegalStateException(unavailable);
        }
    }

    static String digest(String text) { return digest(text.getBytes(StandardCharsets.UTF_8)); }
    private static boolean matches(String value, String pattern) { return value != null && value.matches(pattern); }

    record Claim(String audience, String commit, String runId, String attempt, String packageSha256,
            String packageVersion, String manifestSha256, long issuedAt, long expiresAt) {}
    record Manifest(String schema, LocalDate verifiedOn, Instant validFrom, Map<String, Article> articles) {}
    record Article(String category, Parent predecessor, String adoptDigest, Map<String, Variant> variants) {}
    record Parent(UUID sourceRevisionId, Map<String, String> contentHashes) {}
    record Variant(String fileSha256, String contentSha256) {}

    record Authorized(Claim claim, Manifest manifest) {
        void requireUnexpired() {
            if (claim.expiresAt() <= Instant.now().getEpochSecond()) throw new Refused();
        }

        String actor() { return "github:" + claim.runId() + ":" + claim.attempt() + ":" + claim.manifestSha256(); }
        boolean sameRelease(String actor) {
            return actor != null && actor.matches("github:[1-9][0-9]{0,14}:[1-9][0-9]{0,4}:" + claim.manifestSha256());
        }
    }

    static class Refused extends RuntimeException {
        Refused() { super("Editorial release authorization refused"); }
    }
}
