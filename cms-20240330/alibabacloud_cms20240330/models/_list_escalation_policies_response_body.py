# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class ListEscalationPoliciesResponseBody(DaraModel):
    def __init__(
        self,
        escalation_policy_list: List[main_models.IncidentEscalationPolicyForView] = None,
        max_results: int = None,
        next_token: str = None,
        request_id: str = None,
    ):
        # The list of alert escalation policies returned on the current page.
        self.escalation_policy_list = escalation_policy_list
        # The maximum number of entries returned in the current request.
        self.max_results = max_results
        # The pagination token used to retrieve the next page. To retrieve the next page, pass this value to the nextToken request parameter. Pagination ends when the token is empty. Even if the number of entries on the current page reaches the value of maxResults, the next page may still be empty.
        self.next_token = next_token
        # Id of the request
        self.request_id = request_id

    def validate(self):
        if self.escalation_policy_list:
            for v1 in self.escalation_policy_list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['escalationPolicyList'] = []
        if self.escalation_policy_list is not None:
            for k1 in self.escalation_policy_list:
                result['escalationPolicyList'].append(k1.to_map() if k1 else None)

        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.escalation_policy_list = []
        if m.get('escalationPolicyList') is not None:
            for k1 in m.get('escalationPolicyList'):
                temp_model = main_models.IncidentEscalationPolicyForView()
                self.escalation_policy_list.append(temp_model.from_map(k1))

        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

