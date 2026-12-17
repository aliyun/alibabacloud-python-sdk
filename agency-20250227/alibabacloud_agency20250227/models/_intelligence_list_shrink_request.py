# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class IntelligenceListShrinkRequest(DaraModel):
    def __init__(
        self,
        account_name: str = None,
        business_relation_type: int = None,
        customer_name: str = None,
        employee_account_name: str = None,
        follow_days_max: int = None,
        follow_days_min: int = None,
        gmt_create_end: str = None,
        gmt_create_start: str = None,
        intelligence_name: str = None,
        intelligence_status_list_shrink: str = None,
        order_direction: str = None,
        order_field: str = None,
        page_no: int = None,
        page_size: int = None,
    ):
        # The customer logon name. Exact match is supported. The system first queries the corresponding UID based on the logon name and then filters the list based on the UID.
        self.account_name = account_name
        # The account relation type filter. Valid values: 1 (Cloud relation) and 2 (MaaS relation).
        self.business_relation_type = business_relation_type
        # The customer name. Fuzzy match is supported.
        self.customer_name = customer_name
        # The account name of the follow-up employee. Exact match is supported. Returns customers directly followed up by this employee and that the caller has permission to view.
        self.employee_account_name = employee_account_name
        # The maximum follow-up duration in business days. This parameter takes effect only for groups that are being followed up. Only groups with a follow-up duration less than or equal to this value are returned.
        self.follow_days_max = follow_days_max
        # The minimum follow-up duration in business days. This parameter takes effect only for groups that are being followed up. Only groups with a follow-up duration greater than or equal to this value are returned.
        self.follow_days_min = follow_days_min
        # The end time of the group creation time range. The value is inclusive. Format: yyyy-MM-dd.
        self.gmt_create_end = gmt_create_end
        # The start time of the group creation time range. The value is inclusive. Format: yyyy-MM-dd.
        self.gmt_create_start = gmt_create_start
        # The intelligence name. Fuzzy match is supported. If any intelligence name in a group matches, the group is returned.
        self.intelligence_name = intelligence_name
        # The group status filter. Multiple values are supported and evaluated as a union. Valid values: 1 (Unprocessed), 2 (Following up), 3 (No intention), 4 (Interested), and 5 (Invalid).
        self.intelligence_status_list_shrink = intelligence_status_list_shrink
        # The sort direction. This parameter takes effect only when OrderField is set to followDays. Valid value: asc (ascending order of follow-up duration, with the shortest duration first).
        self.order_direction = order_direction
        # The sort field. Default value: latest (descending order of the latest intelligence time). You can also sort by follow-up duration by setting this parameter to followDays.
        self.order_field = order_field
        # The page number. Pages start from 1. Default value: 1.
        # 
        # This parameter is required.
        self.page_no = page_no
        # The number of entries per page. Default value: 20.
        # 
        # This parameter is required.
        self.page_size = page_size

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.account_name is not None:
            result['AccountName'] = self.account_name

        if self.business_relation_type is not None:
            result['BusinessRelationType'] = self.business_relation_type

        if self.customer_name is not None:
            result['CustomerName'] = self.customer_name

        if self.employee_account_name is not None:
            result['EmployeeAccountName'] = self.employee_account_name

        if self.follow_days_max is not None:
            result['FollowDaysMax'] = self.follow_days_max

        if self.follow_days_min is not None:
            result['FollowDaysMin'] = self.follow_days_min

        if self.gmt_create_end is not None:
            result['GmtCreateEnd'] = self.gmt_create_end

        if self.gmt_create_start is not None:
            result['GmtCreateStart'] = self.gmt_create_start

        if self.intelligence_name is not None:
            result['IntelligenceName'] = self.intelligence_name

        if self.intelligence_status_list_shrink is not None:
            result['IntelligenceStatusList'] = self.intelligence_status_list_shrink

        if self.order_direction is not None:
            result['OrderDirection'] = self.order_direction

        if self.order_field is not None:
            result['OrderField'] = self.order_field

        if self.page_no is not None:
            result['PageNo'] = self.page_no

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccountName') is not None:
            self.account_name = m.get('AccountName')

        if m.get('BusinessRelationType') is not None:
            self.business_relation_type = m.get('BusinessRelationType')

        if m.get('CustomerName') is not None:
            self.customer_name = m.get('CustomerName')

        if m.get('EmployeeAccountName') is not None:
            self.employee_account_name = m.get('EmployeeAccountName')

        if m.get('FollowDaysMax') is not None:
            self.follow_days_max = m.get('FollowDaysMax')

        if m.get('FollowDaysMin') is not None:
            self.follow_days_min = m.get('FollowDaysMin')

        if m.get('GmtCreateEnd') is not None:
            self.gmt_create_end = m.get('GmtCreateEnd')

        if m.get('GmtCreateStart') is not None:
            self.gmt_create_start = m.get('GmtCreateStart')

        if m.get('IntelligenceName') is not None:
            self.intelligence_name = m.get('IntelligenceName')

        if m.get('IntelligenceStatusList') is not None:
            self.intelligence_status_list_shrink = m.get('IntelligenceStatusList')

        if m.get('OrderDirection') is not None:
            self.order_direction = m.get('OrderDirection')

        if m.get('OrderField') is not None:
            self.order_field = m.get('OrderField')

        if m.get('PageNo') is not None:
            self.page_no = m.get('PageNo')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        return self

