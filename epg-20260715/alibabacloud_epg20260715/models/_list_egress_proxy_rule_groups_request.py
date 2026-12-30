# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_epg20260715 import models as main_models
from darabonba.model import DaraModel

class ListEgressProxyRuleGroupsRequest(DaraModel):
    def __init__(
        self,
        egress_proxy_rule_group_ids: List[str] = None,
        egress_proxy_rule_group_names: List[str] = None,
        max_results: int = None,
        next_token: str = None,
        resource_group_id: str = None,
        skip: int = None,
        status: str = None,
        tag: List[main_models.ListEgressProxyRuleGroupsRequestTag] = None,
    ):
        # The list of egress proxy rule group IDs.
        self.egress_proxy_rule_group_ids = egress_proxy_rule_group_ids
        # The list of egress proxy rule group names.
        self.egress_proxy_rule_group_names = egress_proxy_rule_group_names
        # The maximum number of entries per page. Valid values: 0 to 1000. Default value: 20.
        self.max_results = max_results
        # The token for the next query. Valid values:
        # 
        # - Leave this parameter empty for the first query or when no next query is required.
        # - If a next query is required, set the value to the NextToken value returned by the previous API call.
        self.next_token = next_token
        # The ID of the resource group.
        self.resource_group_id = resource_group_id
        # The number of entries to skip. The value must be greater than or equal to 0. Default value: 0.
        self.skip = skip
        # Filters the results by the status of the egress proxy rule group. Valid values:
        # 
        # - **Provisioning**: being created
        # 
        # - **Available**: available
        # 
        # - **Configuring**: being modified
        # 
        # - **Attaching**: being associated
        # 
        # - **Detaching**: being disassociated
        self.status = status
        # The list of tags used to filter the results.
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
        if self.egress_proxy_rule_group_ids is not None:
            result['EgressProxyRuleGroupIds'] = self.egress_proxy_rule_group_ids

        if self.egress_proxy_rule_group_names is not None:
            result['EgressProxyRuleGroupNames'] = self.egress_proxy_rule_group_names

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.resource_group_id is not None:
            result['ResourceGroupId'] = self.resource_group_id

        if self.skip is not None:
            result['Skip'] = self.skip

        if self.status is not None:
            result['Status'] = self.status

        result['Tag'] = []
        if self.tag is not None:
            for k1 in self.tag:
                result['Tag'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EgressProxyRuleGroupIds') is not None:
            self.egress_proxy_rule_group_ids = m.get('EgressProxyRuleGroupIds')

        if m.get('EgressProxyRuleGroupNames') is not None:
            self.egress_proxy_rule_group_names = m.get('EgressProxyRuleGroupNames')

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('ResourceGroupId') is not None:
            self.resource_group_id = m.get('ResourceGroupId')

        if m.get('Skip') is not None:
            self.skip = m.get('Skip')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        self.tag = []
        if m.get('Tag') is not None:
            for k1 in m.get('Tag'):
                temp_model = main_models.ListEgressProxyRuleGroupsRequestTag()
                self.tag.append(temp_model.from_map(k1))

        return self

class ListEgressProxyRuleGroupsRequestTag(DaraModel):
    def __init__(
        self,
        key: str = None,
        value: str = None,
    ):
        # The tag key. The key can be up to 128 characters in length. It cannot start with `aliyun` or `acs:`, and cannot contain `http://` or `https://`.
        self.key = key
        # The tag value. The value can be up to 256 characters in length and cannot contain `http://` or `https://`.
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

