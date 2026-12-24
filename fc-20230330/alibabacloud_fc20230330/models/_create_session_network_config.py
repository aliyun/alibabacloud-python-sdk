# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict

from alibabacloud_fc20230330 import models as main_models
from darabonba.model import DaraModel

class CreateSessionNetworkConfig(DaraModel):
    def __init__(
        self,
        allow_out: List[str] = None,
        allow_public_traffic: bool = None,
        deny_out: List[str] = None,
        managed_identity: main_models.CreateSessionManagedIdentityConfig = None,
        mask_request_host: str = None,
        resource_credential_options: main_models.SessionResourceCredentialOptions = None,
        rules: Dict[str, List[main_models.SessionNetworkRule]] = None,
    ):
        # Allowed outbound destinations. Entries may be IP addresses, CIDR blocks, exact domains, or domains with a left-most wildcard label such as *.example.com. Allow rules take precedence over deny rules.
        self.allow_out = allow_out
        # Specifies whether unauthenticated public traffic is allowed on the session ingress path. This parameter can only be set during creation. If omitted, the server default is used.
        self.allow_public_traffic = allow_public_traffic
        # Denied outbound destinations. Entries accept the same IP, CIDR, and domain formats as allowOut. A matching allow rule takes precedence over a deny rule.
        self.deny_out = deny_out
        # Managed identity configuration supplied at session creation, including the workload identity, signing settings, and optional OAuth configuration. This declaration is not echoed in Session responses.
        self.managed_identity = managed_identity
        # The literal Host header value used when forwarding incoming requests to the sandbox. This parameter can only be set during creation. If omitted or left empty, the Host header remains unchanged. Variable placeholders are not supported.
        self.mask_request_host = mask_request_host
        # Current effective, non-sensitive OAuth options returned by Session read APIs. This field is read-only.
        self.resource_credential_options = resource_credential_options
        # The request transformation rules configured for exact target hosts. It supports transform.headers and transform.headerValueReplacements.
        self.rules = rules

    def validate(self):
        if self.managed_identity:
            self.managed_identity.validate()
        if self.resource_credential_options:
            self.resource_credential_options.validate()
        if self.rules:
            for v1 in self.rules.values():
                for v2 in v1:
                     if v2:
                        v2.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.allow_out is not None:
            result['allowOut'] = self.allow_out

        if self.allow_public_traffic is not None:
            result['allowPublicTraffic'] = self.allow_public_traffic

        if self.deny_out is not None:
            result['denyOut'] = self.deny_out

        if self.managed_identity is not None:
            result['managedIdentity'] = self.managed_identity.to_map()

        if self.mask_request_host is not None:
            result['maskRequestHost'] = self.mask_request_host

        if self.resource_credential_options is not None:
            result['resourceCredentialOptions'] = self.resource_credential_options.to_map()

        result['rules'] = {}
        if self.rules is not None:
            for k1, v1 in self.rules.items():
                l1 = []
                for k2 in v1:
                    l1.append(k2.to_map() if k2 else None)
                result['rules'][k1] = l1

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('allowOut') is not None:
            self.allow_out = m.get('allowOut')

        if m.get('allowPublicTraffic') is not None:
            self.allow_public_traffic = m.get('allowPublicTraffic')

        if m.get('denyOut') is not None:
            self.deny_out = m.get('denyOut')

        if m.get('managedIdentity') is not None:
            temp_model = main_models.CreateSessionManagedIdentityConfig()
            self.managed_identity = temp_model.from_map(m.get('managedIdentity'))

        if m.get('maskRequestHost') is not None:
            self.mask_request_host = m.get('maskRequestHost')

        if m.get('resourceCredentialOptions') is not None:
            temp_model = main_models.SessionResourceCredentialOptions()
            self.resource_credential_options = temp_model.from_map(m.get('resourceCredentialOptions'))

        self.rules = {}
        if m.get('rules') is not None:
            for k1, v1 in m.get('rules').items():
                l1 = []
                for k2 in v1:
                    temp_model = main_models.SessionNetworkRule()
                    l1.append(temp_model.from_map(k2))
                self.rules[k1] = l1

        return self

