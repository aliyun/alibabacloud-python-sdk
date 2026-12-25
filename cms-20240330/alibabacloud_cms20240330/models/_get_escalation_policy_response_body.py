# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class GetEscalationPolicyResponseBody(DaraModel):
    def __init__(
        self,
        escalation_policy: main_models.IncidentEscalationPolicyForView = None,
        request_id: str = None,
    ):
        self.escalation_policy = escalation_policy
        # Id of the request
        self.request_id = request_id

    def validate(self):
        if self.escalation_policy:
            self.escalation_policy.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.escalation_policy is not None:
            result['escalationPolicy'] = self.escalation_policy.to_map()

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('escalationPolicy') is not None:
            temp_model = main_models.IncidentEscalationPolicyForView()
            self.escalation_policy = temp_model.from_map(m.get('escalationPolicy'))

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

