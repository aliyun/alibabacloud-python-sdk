# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class GetAlertEventIntegrationPolicyResponseBody(DaraModel):
    def __init__(
        self,
        alert_event_integration_policy: main_models.AlertEventIntegrationPolicyForView = None,
        request_id: str = None,
    ):
        # The integration object.
        self.alert_event_integration_policy = alert_event_integration_policy
        # Id of the request
        self.request_id = request_id

    def validate(self):
        if self.alert_event_integration_policy:
            self.alert_event_integration_policy.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.alert_event_integration_policy is not None:
            result['alertEventIntegrationPolicy'] = self.alert_event_integration_policy.to_map()

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('alertEventIntegrationPolicy') is not None:
            temp_model = main_models.AlertEventIntegrationPolicyForView()
            self.alert_event_integration_policy = temp_model.from_map(m.get('alertEventIntegrationPolicy'))

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

