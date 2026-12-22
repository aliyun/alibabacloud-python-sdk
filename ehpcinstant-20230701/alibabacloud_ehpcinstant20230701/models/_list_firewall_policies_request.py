# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_ehpcinstant20230701 import models as main_models
from darabonba.model import DaraModel

class ListFirewallPoliciesRequest(DaraModel):
    def __init__(
        self,
        filter: main_models.ListFirewallPoliciesRequestFilter = None,
        page_number: int = None,
        page_size: int = None,
    ):
        # The filter conditions for the query.
        self.filter = filter
        # The page number.
        self.page_number = page_number
        # The number of entries to return on each page for a paging query. Valid values: 1 to 100. Default value: 20.
        self.page_size = page_size

    def validate(self):
        if self.filter:
            self.filter.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.filter is not None:
            result['Filter'] = self.filter.to_map()

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Filter') is not None:
            temp_model = main_models.ListFirewallPoliciesRequestFilter()
            self.filter = temp_model.from_map(m.get('Filter'))

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        return self

class ListFirewallPoliciesRequestFilter(DaraModel):
    def __init__(
        self,
        firewall_policy_id: str = None,
        name: str = None,
    ):
        # The ID of the firewall policy.
        self.firewall_policy_id = firewall_policy_id
        # The name of the firewall.
        self.name = name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.firewall_policy_id is not None:
            result['FirewallPolicyId'] = self.firewall_policy_id

        if self.name is not None:
            result['Name'] = self.name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('FirewallPolicyId') is not None:
            self.firewall_policy_id = m.get('FirewallPolicyId')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        return self

