# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class OutboundQueryRecordListRequest(DaraModel):
    def __init__(
        self,
        call_status: int = None,
        call_time_end: str = None,
        call_time_start: str = None,
        caller_name: str = None,
        customer_name: str = None,
        language: str = None,
        lead_name: str = None,
        page_num: int = None,
        page_size: int = None,
        phone_last_4: str = None,
        sort_field: str = None,
        sort_order: str = None,
        view_partner_uid: int = None,
        view_ram_uid: int = None,
    ):
        # The call status filter. Valid values:
        # - 1: Waiting for answer.
        # - 2: Connecting.
        # - 3: Call completed.
        # - 4: No answer.
        # - 5: Rejected.
        # - 6: Call failed.
        # - 7: Canceled by agent.
        self.call_status = call_status
        # The end time of the outbound call, which is the record creation time. Format: yyyy-MM-dd HH:mm:ss.
        self.call_time_end = call_time_end
        # The start time of the outbound call, which is the record creation time. Format: yyyy-MM-dd HH:mm:ss.
        self.call_time_start = call_time_start
        # The caller name for exact search.
        self.caller_name = caller_name
        # The customer name for fuzzy search.
        self.customer_name = customer_name
        # The language code for display.
        self.language = language
        # The lead name for fuzzy search.
        self.lead_name = lead_name
        # The page number. Pages start from 1.
        # 
        # This parameter is required.
        self.page_num = page_num
        # The number of entries per page. Minimum value: 1. Maximum value: 100. Default value: 50.
        # 
        # This parameter is required.
        self.page_size = page_size
        # The last four digits of the phone number.
        self.phone_last_4 = phone_last_4
        # The field used for sorting. Valid value: callStartTime.
        self.sort_field = sort_field
        # The sort order. Valid values: asc, desc.
        self.sort_order = sort_order
        # The UID of the partner whose records you want to view. This parameter takes effect only when called by a primary account and must be consistent with the partner to which the caller belongs. Otherwise, the query is performed based on the caller identity.
        self.view_partner_uid = view_partner_uid
        # The UID of the RAM user whose records you want to view. This parameter takes effect only when called by a RAM user and must be consistent with the caller. Otherwise, the query is performed based on the caller identity.
        self.view_ram_uid = view_ram_uid

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.call_status is not None:
            result['CallStatus'] = self.call_status

        if self.call_time_end is not None:
            result['CallTimeEnd'] = self.call_time_end

        if self.call_time_start is not None:
            result['CallTimeStart'] = self.call_time_start

        if self.caller_name is not None:
            result['CallerName'] = self.caller_name

        if self.customer_name is not None:
            result['CustomerName'] = self.customer_name

        if self.language is not None:
            result['Language'] = self.language

        if self.lead_name is not None:
            result['LeadName'] = self.lead_name

        if self.page_num is not None:
            result['PageNum'] = self.page_num

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.phone_last_4 is not None:
            result['PhoneLast4'] = self.phone_last_4

        if self.sort_field is not None:
            result['SortField'] = self.sort_field

        if self.sort_order is not None:
            result['SortOrder'] = self.sort_order

        if self.view_partner_uid is not None:
            result['ViewPartnerUid'] = self.view_partner_uid

        if self.view_ram_uid is not None:
            result['ViewRamUid'] = self.view_ram_uid

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CallStatus') is not None:
            self.call_status = m.get('CallStatus')

        if m.get('CallTimeEnd') is not None:
            self.call_time_end = m.get('CallTimeEnd')

        if m.get('CallTimeStart') is not None:
            self.call_time_start = m.get('CallTimeStart')

        if m.get('CallerName') is not None:
            self.caller_name = m.get('CallerName')

        if m.get('CustomerName') is not None:
            self.customer_name = m.get('CustomerName')

        if m.get('Language') is not None:
            self.language = m.get('Language')

        if m.get('LeadName') is not None:
            self.lead_name = m.get('LeadName')

        if m.get('PageNum') is not None:
            self.page_num = m.get('PageNum')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('PhoneLast4') is not None:
            self.phone_last_4 = m.get('PhoneLast4')

        if m.get('SortField') is not None:
            self.sort_field = m.get('SortField')

        if m.get('SortOrder') is not None:
            self.sort_order = m.get('SortOrder')

        if m.get('ViewPartnerUid') is not None:
            self.view_partner_uid = m.get('ViewPartnerUid')

        if m.get('ViewRamUid') is not None:
            self.view_ram_uid = m.get('ViewRamUid')

        return self

