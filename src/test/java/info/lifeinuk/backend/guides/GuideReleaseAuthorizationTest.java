package info.lifeinuk.backend.guides;

import java.nio.charset.StandardCharsets;
import java.security.KeyPair;
import java.security.KeyPairGenerator;
import java.security.Signature;
import java.time.Instant;
import java.util.Base64;
import org.junit.jupiter.api.Test;
import tools.jackson.databind.json.JsonMapper;
import static org.assertj.core.api.Assertions.*;

class GuideReleaseAuthorizationTest {
    private final JsonMapper json = JsonMapper.builder().build();

    @Test
    void onlyAnExactManifestAndCurrentProtectedCapabilityVerify() throws Exception {
        var keys = KeyPairGenerator.getInstance("RSA").generateKeyPair();
        var verifier = new GuideReleaseAuthorization(Base64.getEncoder().encodeToString(keys.getPublic().getEncoded()));
        byte[] manifest = """
                {"schema":"guide-release-v2","verifiedOn":"2026-11-27","validFrom":"2026-11-27T00:00:00Z",
                 "articles":{"one":{"category":"money","predecessor":null,"adoptDigest":null,"variants":{}}}}
                """.getBytes(StandardCharsets.UTF_8);
        String sha = GuideReleaseAuthorization.digest(manifest);
        long now = Instant.now().getEpochSecond();
        var claim = new GuideReleaseAuthorization.Claim("lifeinuk-backend-editorial-production-v1", "1".repeat(40),
                "123", "2", "a".repeat(64), "v1", sha, now - 1, now + 120);
        String valid = sign(keys, claim);
        String raw = Base64.getEncoder().encodeToString(manifest);
        assertThat(verifier.verify(valid, raw).actor()).isEqualTo("github:123:2:" + sha);
        assertThatThrownBy(() -> new GuideReleaseAuthorization("").verify(valid, raw))
                .isInstanceOf(GuideReleaseAuthorization.Refused.class);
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

    private String sign(KeyPair key, Object claim) throws Exception {
        byte[] raw = json.writeValueAsBytes(claim);
        Signature signer = Signature.getInstance("SHA256withRSA");
        signer.initSign(key.getPrivate());
        signer.update(raw);
        var base64 = Base64.getUrlEncoder().withoutPadding();
        return base64.encodeToString(raw) + "." + base64.encodeToString(signer.sign());
    }
}
