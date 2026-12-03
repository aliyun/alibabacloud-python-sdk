# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeHttpDDoSIntelligentAclRulesRequest(DaraModel):
    def __init__(
        self,
        page_number: int = None,
        page_size: int = None,
        rule_type: str = None,
        site_id: int = None,
    ):
        # The current page number.
        # 
        # This parameter is required.
        self.page_number = page_number
        # The number of entries per page.
        self.page_size = page_size
        # The rule type.
        self.rule_type = rule_type
        # The site ID. You can obtain the site ID by calling the [ListSites](~~ListSites~~) operation.
        # 
        # > The site must be subscribed to the Enterprise Edition plan and pass the DDoS version check. Otherwise, the operation returns a 403 SiteIdDDoSVersionCheckFailed error (the DDoS version check for the site failed) or a 400 ErrSiteIdNoteEnterprise error (the current site is not subscribed to the Enterprise Edition plan and cannot use this feature. Upgrade the site to the Enterprise Edition plan).
        # 
        # This parameter is required.
        self.site_id = site_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.rule_type is not None:
            result['RuleType'] = self.rule_type

        if self.site_id is not None:
            result['SiteId'] = self.site_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('RuleType') is not None:
            self.rule_type = m.get('RuleType')

        if m.get('SiteId') is not None:
            self.site_id = m.get('SiteId')

        return self

