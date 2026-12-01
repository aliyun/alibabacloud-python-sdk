# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict, Any

from darabonba.model import DaraModel

class E2BNetwork(DaraModel):
    def __init__(
        self,
        allow_out: List[str] = None,
        allow_public_traffic: bool = None,
        deny_out: List[str] = None,
        mask_request_host: str = None,
        rules: Dict[str, List[Dict[str, Any]]] = None,
    ):
        # The allowlist for outbound access from the sandbox. After configuration, the sandbox can only access the destinations in the list.
        self.allow_out = allow_out
        # Specifies whether Direct Internet Access to the sandbox is allowed.
        self.allow_public_traffic = allow_public_traffic
        # The denylist for outbound access from the sandbox. After configuration, the sandbox cannot access the destinations in the list.
        self.deny_out = deny_out
        # The domain name used to rewrite the request Host header when accessing the sandbox. If not configured, the original Host header remains unchanged.
        self.mask_request_host = mask_request_host
        # The key is the exact destination hostname or the E2B reserved key @fc.sandbox.identity, and the value is a list of rule objects. The number of hostnames and replacement entries is subject to account quota limits. GetSandboxInner echoes the current hostname rules and configured OAuth options in the same format. User tokens are only used during writes.
        self.rules = rules

    def validate(self):
        pass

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

        if self.mask_request_host is not None:
            result['maskRequestHost'] = self.mask_request_host

        if self.rules is not None:
            result['rules'] = self.rules

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('allowOut') is not None:
            self.allow_out = m.get('allowOut')

        if m.get('allowPublicTraffic') is not None:
            self.allow_public_traffic = m.get('allowPublicTraffic')

        if m.get('denyOut') is not None:
            self.deny_out = m.get('denyOut')

        if m.get('maskRequestHost') is not None:
            self.mask_request_host = m.get('maskRequestHost')

        if m.get('rules') is not None:
            self.rules = m.get('rules')

        return self

