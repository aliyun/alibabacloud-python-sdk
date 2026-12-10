# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class ListAlertEventIntegrationPoliciesResponseBody(DaraModel):
    def __init__(
        self,
        alert_event_integration_policy_list: List[main_models.AlertEventIntegrationPolicyForView] = None,
        max_results: int = None,
        next_token: str = None,
        request_id: str = None,
    ):
        # The list of integrations.
        self.alert_event_integration_policy_list = alert_event_integration_policy_list
        # The maximum number of results returned.
        self.max_results = max_results
        # The pagination token.
        self.next_token = next_token
        # The request ID.
        self.request_id = request_id

    def validate(self):
        if self.alert_event_integration_policy_list:
            for v1 in self.alert_event_integration_policy_list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['alertEventIntegrationPolicyList'] = []
        if self.alert_event_integration_policy_list is not None:
            for k1 in self.alert_event_integration_policy_list:
                result['alertEventIntegrationPolicyList'].append(k1.to_map() if k1 else None)

        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.alert_event_integration_policy_list = []
        if m.get('alertEventIntegrationPolicyList') is not None:
            for k1 in m.get('alertEventIntegrationPolicyList'):
                temp_model = main_models.AlertEventIntegrationPolicyForView()
                self.alert_event_integration_policy_list.append(temp_model.from_map(k1))

        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

