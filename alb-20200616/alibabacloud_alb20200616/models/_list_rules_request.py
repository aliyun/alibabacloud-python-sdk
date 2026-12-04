# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_alb20200616 import models as main_models
from darabonba.model import DaraModel

class ListRulesRequest(DaraModel):
    def __init__(
        self,
        direction: str = None,
        listener_ids: List[str] = None,
        load_balancer_ids: List[str] = None,
        max_results: int = None,
        next_token: str = None,
        rule_ids: List[str] = None,
        tag: List[main_models.ListRulesRequestTag] = None,
    ):
        # The direction of the forwarding rule. Valid values:
        # 
        # - **Request** (default): request type. Performs condition matching and corresponding processing on packets sent from the client to ALB.
        # 
        # - **Response**: response type. Performs condition matching and corresponding processing on packets returned from backend server groups to ALB.
        # 
        # >ALB Basic Edition instances do not support the Response type.
        self.direction = direction
        # The list of listener IDs. You can query up to 20 listeners at a time.
        self.listener_ids = listener_ids
        # The list of load balancing instance IDs. You can query up to 20 instances at a time.
        self.load_balancer_ids = load_balancer_ids
        # The maximum number of data records to read in this request.
        # 
        # Valid values: **1 to 100**.
        # 
        # Default value: **20**, which indicates that no value is specified.
        # 
        # > This parameter is optional.
        self.max_results = max_results
        # The pagination token that is used in the next request to retrieve a new page of results. Valid values:
        # 
        # - You do not need to specify this parameter for the first request or if no next query exists.
        # 
        # - If a next query exists, set the value to the **NextToken** value returned in the previous API call.
        self.next_token = next_token
        # The list of forwarding rules. You can query up to 20 forwarding rules at a time.
        self.rule_ids = rule_ids
        # The tags.
        self.tag = tag

    def validate(self):
        if self.tag:
            for v1 in self.tag:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.direction is not None:
            result['Direction'] = self.direction

        if self.listener_ids is not None:
            result['ListenerIds'] = self.listener_ids

        if self.load_balancer_ids is not None:
            result['LoadBalancerIds'] = self.load_balancer_ids

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.rule_ids is not None:
            result['RuleIds'] = self.rule_ids

        result['Tag'] = []
        if self.tag is not None:
            for k1 in self.tag:
                result['Tag'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Direction') is not None:
            self.direction = m.get('Direction')

        if m.get('ListenerIds') is not None:
            self.listener_ids = m.get('ListenerIds')

        if m.get('LoadBalancerIds') is not None:
            self.load_balancer_ids = m.get('LoadBalancerIds')

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('RuleIds') is not None:
            self.rule_ids = m.get('RuleIds')

        self.tag = []
        if m.get('Tag') is not None:
            for k1 in m.get('Tag'):
                temp_model = main_models.ListRulesRequestTag()
                self.tag.append(temp_model.from_map(k1))

        return self

class ListRulesRequestTag(DaraModel):
    def __init__(
        self,
        key: str = None,
        value: str = None,
    ):
        # The tag key. The tag key can be up to 128 characters in length and cannot start with aliyun or acs:. It cannot contain http:// or https://.
        self.key = key
        # The tag value. The tag value can be up to 128 characters in length and cannot start with aliyun or acs:. It cannot contain http:// or https://.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.key is not None:
            result['Key'] = self.key

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Key') is not None:
            self.key = m.get('Key')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

