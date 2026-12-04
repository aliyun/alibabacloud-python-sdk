# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListGlobalDesktopRuleRelRequest(DaraModel):
    def __init__(
        self,
        biz_region_id: str = None,
        bound: bool = None,
        business_channel: str = None,
        desktop_id: str = None,
        desktop_name: str = None,
        desktop_status: str = None,
        page_number: int = None,
        page_size: int = None,
        rule_id: str = None,
        rule_type: str = None,
    ):
        # The region ID.
        self.biz_region_id = biz_region_id
        # Specifies whether the cloud desktop is bound.
        self.bound = bound
        # The business channel of WUYING Workspace.
        self.business_channel = business_channel
        # The ID of the cloud desktop.
        self.desktop_id = desktop_id
        # The name of the cloud desktop.
        self.desktop_name = desktop_name
        # The status of the cloud desktop.
        self.desktop_status = desktop_status
        # The page number of the current page in a paging query.
        self.page_number = page_number
        # The maximum number of entries to return per page in a paging query.
        self.page_size = page_size
        # The rule ID.
        self.rule_id = rule_id
        # The rule type.
        self.rule_type = rule_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.biz_region_id is not None:
            result['BizRegionId'] = self.biz_region_id

        if self.bound is not None:
            result['Bound'] = self.bound

        if self.business_channel is not None:
            result['BusinessChannel'] = self.business_channel

        if self.desktop_id is not None:
            result['DesktopId'] = self.desktop_id

        if self.desktop_name is not None:
            result['DesktopName'] = self.desktop_name

        if self.desktop_status is not None:
            result['DesktopStatus'] = self.desktop_status

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.rule_id is not None:
            result['RuleId'] = self.rule_id

        if self.rule_type is not None:
            result['RuleType'] = self.rule_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BizRegionId') is not None:
            self.biz_region_id = m.get('BizRegionId')

        if m.get('Bound') is not None:
            self.bound = m.get('Bound')

        if m.get('BusinessChannel') is not None:
            self.business_channel = m.get('BusinessChannel')

        if m.get('DesktopId') is not None:
            self.desktop_id = m.get('DesktopId')

        if m.get('DesktopName') is not None:
            self.desktop_name = m.get('DesktopName')

        if m.get('DesktopStatus') is not None:
            self.desktop_status = m.get('DesktopStatus')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('RuleId') is not None:
            self.rule_id = m.get('RuleId')

        if m.get('RuleType') is not None:
            self.rule_type = m.get('RuleType')

        return self

