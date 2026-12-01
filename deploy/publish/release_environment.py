"""Explicit target configuration shared by the protected job and fixed host runner."""

from dataclasses import dataclass
import json
import os
import re
import stat

import ci_release as ci

PRODUCTION_ACCOUNT = "919693204623"
PRODUCTION_HOST = "lifeinuk.info"


@dataclass(frozen=True)
class Target:
    account: str
    name: str
    bucket: str
    host: str

    @property
    def audience(self):
        return f"lifeinuk-backend-editorial:{self.account}:{self.name}"

    @property
    def origin(self):
        return f"https://{self.host}"

    @property
    def backup_uri(self):
        return f"s3://{self.bucket}/postgres/"

    @classmethod
    def parse(cls, raw):
        target = cls(**ci.read_json(raw))
        ci.require(re.fullmatch(r"[0-9]{12}", target.account) and target.name in {"production", "sandbox"},
                   "Invalid editorial account or environment.")
        production = target.name == "production"
        ci.require(production == (target.account == PRODUCTION_ACCOUNT)
                   and target.bucket == f"lifeinuk-{'backups' if production else 'editorial-sandbox'}-{target.account}-eu-west-2",
                   "Editorial bucket and AWS account must match the target environment.")
        ci.require(re.fullmatch(r"(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z]{2,63}", target.host)
                   and (target.host == PRODUCTION_HOST if production else
                        not (target.host == PRODUCTION_HOST or target.host.endswith("." + PRODUCTION_HOST))),
                   "Invalid editorial public host for the target environment.")
        return target

    @classmethod
    def workflow(cls):
        return cls.parse(os.environ["EDITORIAL_TARGET"].encode())

    @classmethod
    def installed(cls):
        path = ci.CONF / "unified-target.json"
        properties = path.stat(follow_symlinks=False)
        ci.require(stat.S_ISREG(properties.st_mode) and properties.st_uid == 0
                   and stat.S_IMODE(properties.st_mode) == 0o600, "Editorial host target must be private and root-owned.")
        return cls.parse(path.read_bytes())

    def require_account(self, caller):
        ci.require(json.loads(caller)["Account"] == self.account, "AWS credentials belong to another account.")
