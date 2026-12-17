# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class EnableAlertEventIntegrationPolicyResponseBody(DaraModel):
    def __init__(
        self,
        alert_event_integration_policy_id: str = None,
        request_id: str = None,
    ):
        # The returned integration ID.
        self.alert_event_integration_policy_id = alert_event_integration_policy_id
        # Id of the request
        self.request_id = request_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.alert_event_integration_policy_id is not None:
            result['alertEventIntegrationPolicyId'] = self.alert_event_integration_policy_id

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('alertEventIntegrationPolicyId') is not None:
            self.alert_event_integration_policy_id = m.get('alertEventIntegrationPolicyId')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

