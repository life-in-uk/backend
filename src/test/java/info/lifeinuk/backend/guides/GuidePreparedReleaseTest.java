package info.lifeinuk.backend.guides;

import java.nio.file.Files;
import java.nio.file.Path;
import java.time.Instant;
import java.util.Optional;
import java.util.UUID;
import java.util.zip.ZipFile;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.condition.EnabledIfEnvironmentVariable;
import tools.jackson.databind.json.JsonMapper;
import static org.assertj.core.api.Assertions.assertThat;

class GuidePreparedReleaseTest {
    @Test
    @EnabledIfEnvironmentVariable(named = "TEST_EDITORIAL_RELEASE_ARCHIVES", matches = ".+")
    void reviewedReleaseFilesPassTheActualJavaReaderAndQualityGate() throws Exception {
        var dir = Path.of(System.getenv("TEST_EDITORIAL_RELEASE_ARCHIVES"));
        var reader = new GuideImportReader();
        var gate = new GuideQualityGate(new GuideRevisionService(null, reader));
        var json = JsonMapper.builder().build();
        var now = Instant.now();
        try (var archives = Files.list(dir)) {
            for (var archive : archives.sorted().toList()) {
                try (var zipped = new ZipFile(archive.toFile())) {
                    var manifest = json.readTree(read(zipped, "EDITORIAL-MANIFEST.json"));
                    for (var item : manifest.get("articles").properties()) {
                        String slug = item.getKey();
                        String prefix = "guides/" + slug + "/";
                        var source = reader.parse(read(zipped, prefix + "zh-CN.json"));
                        for (String locale : GuideContentBatchService.LOCALES) {
                            var guide = reader.parse(read(zipped, prefix + locale + ".json"));
                            var expected = item.getValue().get("variants").get(locale).get("contentSha256").asString();
                            assertThat(GuideContentDigest.digest(guide)).as("%s %s", slug, locale).isEqualTo(expected);
                            GuideContentBatchService.validateSourceReferences(source, guide);
                            var draft = new GuideRevision(UUID.randomUUID(), slug, 1, GuideContentDigest.VERSION,
                                    GuideContentDigest.canonicalForm(guide), expected, null, now, "ci", "ci", false, null);
                            assertThat(gate.check(draft, Optional.empty(), now).of(GuideQualityGate.Severity.BLOCKING))
                                    .as("%s %s", slug, locale).isEmpty();
                        }
                    }
                }
            }
        }
    }

    private byte[] read(ZipFile archive, String name) throws Exception {
        try (var in = archive.getInputStream(archive.getEntry(name))) {
            return in.readAllBytes();
        }
    }
}
