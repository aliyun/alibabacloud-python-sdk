# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DeleteUserClawRequest(DaraModel):
    def __init__(
        self,
        claw_id: str = None,
    ):
        # The unique ID of the SasClaw instance to be deleted. The ID is a 32-character hexadecimal string without hyphens, formatted as a UUID. This parameter is required. If it is empty, a PARAM_ERROR error is returned. If the instance does not exist or does not belong to the current account, a NOT_FOUND error is returned.
        self.claw_id = claw_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.claw_id is not None:
            result['ClawId'] = self.claw_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClawId') is not None:
            self.claw_id = m.get('ClawId')

        return self

