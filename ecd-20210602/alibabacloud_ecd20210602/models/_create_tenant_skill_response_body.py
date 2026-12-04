# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateTenantSkillResponseBody(DaraModel):
    def __init__(
        self,
        request_id: str = None,
        skill_id: str = None,
    ):
        # The request ID.
        self.request_id = request_id
        # The unique identifier of the skill.
        self.skill_id = skill_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.skill_id is not None:
            result['SkillId'] = self.skill_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('SkillId') is not None:
            self.skill_id = m.get('SkillId')

        return self

