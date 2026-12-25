# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListConsumerGroupQuotaRulesRequest(DaraModel):
    def __init__(
        self,
        gateway_id: str = None,
        keyword: str = None,
        page_number: int = None,
        page_size: int = None,
        rule_status: str = None,
    ):
        # The ID of the gateway. This parameter is optional. If specified, the results are filtered by the exact gateway ID.
        self.gateway_id = gateway_id
        # The keyword for the rule name. This parameter is optional. If specified, the results are filtered by fuzzy match on the rule name.
        self.keyword = keyword
        # The page number. Default value: 1.
        self.page_number = page_number
        # The number of entries per page. Default value: 10. Valid values: 1 to 500.
        self.page_size = page_size
        # The status of the rule. This parameter is optional. Valid values: enabled and disabled. If not specified, all statuses are queried.
        self.rule_status = rule_status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.gateway_id is not None:
            result['gatewayId'] = self.gateway_id

        if self.keyword is not None:
            result['keyword'] = self.keyword

        if self.page_number is not None:
            result['pageNumber'] = self.page_number

        if self.page_size is not None:
            result['pageSize'] = self.page_size

        if self.rule_status is not None:
            result['ruleStatus'] = self.rule_status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('gatewayId') is not None:
            self.gateway_id = m.get('gatewayId')

        if m.get('keyword') is not None:
            self.keyword = m.get('keyword')

        if m.get('pageNumber') is not None:
            self.page_number = m.get('pageNumber')

        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')

        if m.get('ruleStatus') is not None:
            self.rule_status = m.get('ruleStatus')

        return self

