package info.lifeinuk.backend.guides;

import java.nio.charset.StandardCharsets;
import java.security.KeyPair;
import java.security.KeyPairGenerator;
import java.security.Signature;
import java.time.Instant;
import java.util.HexFormat;
import java.util.Map;
import java.util.UUID;
import javax.crypto.Mac;
import javax.crypto.spec.SecretKeySpec;
import java.util.Base64;
import org.junit.jupiter.api.Test;
import tools.jackson.databind.json.JsonMapper;
import static org.assertj.core.api.Assertions.*;

class GuideReleaseAuthorizationTest {
    static final String AUDIENCE = "lifeinuk-backend-editorial:111122223333:sandbox";
    static final String RUNNER_KEY = "f1".repeat(32);
    private static final JsonMapper json = JsonMapper.builder().build();

    @Test
    void onlyAnExactManifestAndCurrentProtectedCapabilityVerify() throws Exception {
        var keys = KeyPairGenerator.getInstance("RSA").generateKeyPair();
        var verifier = new GuideReleaseAuthorization(publicKey(keys), AUDIENCE, RUNNER_KEY);
        byte[] manifest = """
                {"schema":"guide-release-v2","verifiedOn":"2026-11-27","validFrom":"2026-11-27T00:00:00Z",
                 "articles":{"one":{"category":"money","predecessor":null,"adoptDigest":null,"variants":{}}}}
                """.getBytes(StandardCharsets.UTF_8);
        String sha = GuideReleaseAuthorization.digest(manifest);
        long now = Instant.now().getEpochSecond();
        var claim = new GuideReleaseAuthorization.Claim(AUDIENCE, "1".repeat(40),
                "123", "2", "a".repeat(64), "v1", sha, now - 1, now + 120);
        String valid = sign(keys, claim);
        String raw = Base64.getEncoder().encodeToString(manifest);
        assertThat(verifier.verify(valid, raw).actor()).isEqualTo("github:123:2:" + sha);
        assertThatThrownBy(() -> new GuideReleaseAuthorization("", "", "").verify(valid, raw))
                .isInstanceOf(GuideReleaseAuthorization.Refused.class);
        var production = new GuideReleaseAuthorization(publicKey(keys), "lifeinuk-backend-editorial:919693204623:production", RUNNER_KEY);
        assertThatThrownBy(() -> production.verify(valid, raw)).isInstanceOf(GuideReleaseAuthorization.Refused.class);
        assertThatThrownBy(() -> new GuideReleaseAuthorization(publicKey(keys), AUDIENCE, ""))
                .isInstanceOf(IllegalStateException.class);
        var unknown = KeyPairGenerator.getInstance("RSA").generateKeyPair();
        assertThatThrownBy(() -> verifier.verify(sign(unknown, claim), raw)).isInstanceOf(GuideReleaseAuthorization.Refused.class);
        byte[] different = manifest.clone();
        different[0] = ' ';
        assertThatThrownBy(() -> verifier.verify(valid, Base64.getEncoder().encodeToString(different)))
                .isInstanceOf(GuideReleaseAuthorization.Refused.class);
        for (var invalid : new GuideReleaseAuthorization.Claim[] {
            new GuideReleaseAuthorization.Claim("other", claim.commit(), "123", "2", claim.packageSha256(), "v1", sha, now - 1, now + 120),
            new GuideReleaseAuthorization.Claim(claim.audience(), claim.commit(), "123", "2", claim.packageSha256(), "v1", sha, now - 100, now - 1),
            new GuideReleaseAuthorization.Claim(claim.audience(), claim.commit(), "123", "2", claim.packageSha256(), "v1", sha, now + 100, now + 200)
        }) {
            assertThatThrownBy(() -> verifier.verify(sign(keys, invalid), raw)).isInstanceOf(GuideReleaseAuthorization.Refused.class);
        }
        var duplicates = ("{\"schema\":\"wrong\"," + new String(manifest, StandardCharsets.UTF_8).substring(1))
                .getBytes(StandardCharsets.UTF_8);
        var duplicateClaim = new GuideReleaseAuthorization.Claim(claim.audience(), claim.commit(), "123", "2",
                claim.packageSha256(), "v1", GuideReleaseAuthorization.digest(duplicates), now - 1, now + 120);
        assertThatThrownBy(() -> verifier.verify(sign(keys, duplicateClaim), Base64.getEncoder().encodeToString(duplicates)))
                .isInstanceOf(GuideReleaseAuthorization.Refused.class);
    }

    @Test
    void runnerProofIsBoundToExactCapabilityBackupAndCheckpoint() throws Exception {
        var keys = KeyPairGenerator.getInstance("RSA").generateKeyPair();
        var verifier = new GuideReleaseAuthorization(publicKey(keys), AUDIENCE, RUNNER_KEY);
        UUID batch = UUID.randomUUID();
        var locales = new java.util.HashMap<String, GuideReleaseAuthorization.LocalePin>();
        for (String locale : GuideContentBatchService.LOCALES) {
            locales.put(locale, new GuideReleaseAuthorization.LocalePin(UUID.randomUUID(), "a".repeat(64)));
        }
        var cp = new GuideReleaseAuthorization.Checkpoint(batch, UUID.randomUUID(), locales);
        var proof = proof("capability", cp);
        var signed = runnerHeaders(proof);
        assertThat(verifier.verifyRunner(signed.get("runnerProof"), signed.get("runnerMac"), "capability", batch)).isEqualTo(cp);
        assertThatThrownBy(() -> verifier.verifyRunner(null, null, "capability", batch))
                .isInstanceOf(GuideReleaseAuthorization.Refused.class);
        assertThatThrownBy(() -> verifier.verifyRunner(signed.get("runnerProof"), signed.get("runnerMac"), "new-capability", batch))
                .isInstanceOf(GuideReleaseAuthorization.Refused.class);
        assertThatThrownBy(() -> verifier.verifyRunner(signed.get("runnerProof"), signed.get("runnerMac"), "capability", UUID.randomUUID()))
                .isInstanceOf(GuideReleaseAuthorization.Refused.class);
        var bytes = Base64.getDecoder().decode(signed.get("runnerProof"));
        var changed = json.readTree(bytes);
        for (String field : java.util.List.of("backupName", "backupSha256", "importReceiptSha256")) {
            var modified = (tools.jackson.databind.node.ObjectNode) changed.deepCopy();
            modified.remove(field);
            var absent = runnerHeaders(modified);
            assertThatThrownBy(() -> verifier.verifyRunner(absent.get("runnerProof"), absent.get("runnerMac"), "capability", batch))
                    .isInstanceOf(GuideReleaseAuthorization.Refused.class);
            modified.put(field, "e".repeat(64));
            var tampered = runnerHeaders(modified);
            assertThatThrownBy(() -> verifier.verifyRunner(tampered.get("runnerProof"), signed.get("runnerMac"), "capability", batch))
                    .isInstanceOf(GuideReleaseAuthorization.Refused.class);
        }
    }

    static GuideReleaseAuthorization.RunnerProof proof(String token, GuideReleaseAuthorization.Checkpoint checkpoint) {
        return new GuideReleaseAuthorization.RunnerProof("editorial-publication-v1", AUDIENCE,
                GuideReleaseAuthorization.digest(token), "life_in_uk-20261127T100000Z-pre-unified-editorial.dump",
                "a".repeat(64), "b".repeat(64), checkpoint);
    }

    static Map<String, String> runnerHeaders(Object proof) throws Exception {
        byte[] bytes = json.writeValueAsBytes(proof);
        Mac mac = Mac.getInstance("HmacSHA256");
        mac.init(new SecretKeySpec(HexFormat.of().parseHex(RUNNER_KEY), "HmacSHA256"));
        return Map.of("runnerProof", Base64.getEncoder().encodeToString(bytes),
                "runnerMac", HexFormat.of().formatHex(mac.doFinal(bytes)));
    }

    static String publicKey(KeyPair keys) {
        return Base64.getEncoder().encodeToString(keys.getPublic().getEncoded());
    }

    static String sign(KeyPair key, Object claim) throws Exception {
        byte[] raw = json.writeValueAsBytes(claim);
        Signature signer = Signature.getInstance("SHA256withRSA");
        signer.initSign(key.getPrivate());
        signer.update(raw);
        var base64 = Base64.getUrlEncoder().withoutPadding();
        return base64.encodeToString(raw) + "." + base64.encodeToString(signer.sign());
    }
}
