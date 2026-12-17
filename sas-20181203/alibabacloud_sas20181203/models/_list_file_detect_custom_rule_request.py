# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class ListFileDetectCustomRuleRequest(DaraModel):
    def __init__(
        self,
        current_page: int = None,
        event_name: str = None,
        id_list: List[int] = None,
        page_size: int = None,
        risk_level: str = None,
        source: str = None,
        status: int = None,
    ):
        # The current page number. Default value: 1.
        self.current_page = current_page
        # The name of the threat tag.
        self.event_name = event_name
        # The rule IDs.
        self.id_list = id_list
        # The number of entries per page. Default value: 20.
        self.page_size = page_size
        # The risk level. Valid values:
        # 
        # - **high**: High-risk.
        # 
        # - **medium**: Medium-risk.
        # 
        # - **low**: Low-risk.
        self.risk_level = risk_level
        # The product type for which the rule takes effect. Valid values:
        # - **OSS**: Object Storage Service (OSS) file detection.
        # - **NAS**: File Storage NAS file detection.
        # If this parameter is not specified, rules are not filtered by product.
        self.source = source
        # The enabling status. Valid values:
        # 
        # - **0**: Disabled.
        # 
        # - **1**: Enabled.
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.current_page is not None:
            result['CurrentPage'] = self.current_page

        if self.event_name is not None:
            result['EventName'] = self.event_name

        if self.id_list is not None:
            result['IdList'] = self.id_list

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.risk_level is not None:
            result['RiskLevel'] = self.risk_level

        if self.source is not None:
            result['Source'] = self.source

        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        if m.get('EventName') is not None:
            self.event_name = m.get('EventName')

        if m.get('IdList') is not None:
            self.id_list = m.get('IdList')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('RiskLevel') is not None:
            self.risk_level = m.get('RiskLevel')

        if m.get('Source') is not None:
            self.source = m.get('Source')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

