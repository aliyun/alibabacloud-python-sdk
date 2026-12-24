# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class CreateSessionManagedIdentityRoleConfig(DaraModel):
    def __init__(
        self,
        domains: List[str] = None,
        fail_strategy: str = None,
        session_policy: str = None,
    ):
        # The domains eligible for request signing. If omitted or set to null, the platform defaults are used. An empty array disables managed identity signing. Exact domains and wildcard suffixes such as *.aliyuncs.com are supported.
        self.domains = domains
        # The behavior when managed identity credentials cannot be obtained. Valid values: Block and Allow.
        self.fail_strategy = fail_strategy
        # A JSON object string that further restricts the temporary credentials.
        self.session_policy = session_policy

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.domains is not None:
            result['domains'] = self.domains

        if self.fail_strategy is not None:
            result['failStrategy'] = self.fail_strategy

        if self.session_policy is not None:
            result['sessionPolicy'] = self.session_policy

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('domains') is not None:
            self.domains = m.get('domains')

        if m.get('failStrategy') is not None:
            self.fail_strategy = m.get('failStrategy')

        if m.get('sessionPolicy') is not None:
            self.session_policy = m.get('sessionPolicy')

        return self

