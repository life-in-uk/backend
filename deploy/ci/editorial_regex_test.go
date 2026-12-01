package editorial

import (
	"os"
	"regexp"
	"strings"
	"testing"
)

func TestAuthorizationInFixedSSMDocument(t *testing.T) {
	raw, err := os.ReadFile("../../infra/aws/ssm-editorial-unified.yml")
	if err != nil {
		t.Fatal(err)
	}
	_, authorization, ok := strings.Cut(string(raw), "\n  authorization:\n")
	if !ok {
		t.Fatal("authorization parameter missing")
	}
	pattern := regexp.MustCompile("(?m)^    allowedPattern: '([^'\n]+)'$").FindStringSubmatch(authorization)
	if pattern == nil {
		t.Fatal("authorization pattern missing")
	}
	policy, err := regexp.Compile(pattern[1]) // Go's RE2 engine, as used by SSM Agent.
	if err != nil {
		t.Fatal(err)
	}
	for _, c := range []struct {
		token string
		want  bool
	}{
		{"A._-a", true},
		{strings.Repeat("a", 3000) + "." + strings.Repeat("b", 800), true},
		{strings.Repeat("a", 3001) + ".b", false},
		{"a." + strings.Repeat("b", 801), false},
		{"", false}, {".a", false}, {"a.", false}, {"a..b", false}, {"a/b", false},
		{"a.b=", false}, {"a.b\n", false}, {"a.\"b", false}, {"a.\x00", false}, {"$HOME.b", false},
	} {
		if policy.MatchString(c.token) != c.want {
			t.Errorf("unexpected authorization result for token of length %d (wanted %v)", len(c.token), c.want)
		}
	}
}
