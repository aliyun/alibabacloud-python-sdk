# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DeleteTerminalPolicyRequest(DaraModel):
    def __init__(
        self,
        terminal_policy_id: str = None,
    ):
        # The ID of the endpoint policy to delete.
        self.terminal_policy_id = terminal_policy_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.terminal_policy_id is not None:
            result['TerminalPolicyId'] = self.terminal_policy_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('TerminalPolicyId') is not None:
            self.terminal_policy_id = m.get('TerminalPolicyId')

        return self

