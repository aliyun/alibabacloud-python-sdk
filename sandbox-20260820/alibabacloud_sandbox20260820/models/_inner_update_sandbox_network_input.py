# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict, Any

from darabonba.model import DaraModel

class InnerUpdateSandboxNetworkInput(DaraModel):
    def __init__(
        self,
        allow_internet_access: bool = None,
        allow_out: List[str] = None,
        deny_out: List[str] = None,
        rules: Dict[str, List[Dict[str, Any]]] = None,
    ):
        # The switch for outbound public network access from the sandbox. When set to false, it collapses to the default deny policy of the platform and shares the same outbound policy with allowOut and denyOut. This field is included in the full replacement. If omitted, no deny entries are appended based on this switch. However, if allowOut is not empty and denyOut is empty, denyOut is automatically set to 0.0.0.0/0, and IPv4 outbound traffic to destinations other than those in allowOut is denied.
        self.allow_internet_access = allow_internet_access
        # The destinations allowed for outbound access, which can be IP addresses, CIDR blocks, exact domain names, or domain names with a wildcard only in the leftmost label (such as *.example.com). allowOut takes precedence over denyOut. The maximum list length depends on the account quota. If omitted, the existing allow list is cleared.
        self.allow_out = allow_out
        # The destinations denied for outbound access, in the same format as allowOut. If a destination matches both allow and deny rules, the allow rule takes precedence. The maximum list length depends on the account quota. If omitted, the existing deny list is cleared.
        self.deny_out = deny_out
        # The outbound network rules where the key is an exact destination hostname or the E2B reserved key @fc.sandbox.identity, and the value is a list of rule objects. The number of hosts and replacement entries is subject to the account quota limit. Omitting rules or passing a null object clears the standard host rules. OAuth options tables are updated individually. Omitting the corresponding reserved header retains the original table, while passing the character string "{}" clears the table.
        self.rules = rules

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.allow_internet_access is not None:
            result['allowInternetAccess'] = self.allow_internet_access

        if self.allow_out is not None:
            result['allowOut'] = self.allow_out

        if self.deny_out is not None:
            result['denyOut'] = self.deny_out

        if self.rules is not None:
            result['rules'] = self.rules

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('allowInternetAccess') is not None:
            self.allow_internet_access = m.get('allowInternetAccess')

        if m.get('allowOut') is not None:
            self.allow_out = m.get('allowOut')

        if m.get('denyOut') is not None:
            self.deny_out = m.get('denyOut')

        if m.get('rules') is not None:
            self.rules = m.get('rules')

        return self

