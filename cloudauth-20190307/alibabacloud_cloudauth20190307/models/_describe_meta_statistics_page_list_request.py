# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeMetaStatisticsPageListRequest(DaraModel):
    def __init__(
        self,
        api: str = None,
        current_page: int = None,
        end_date: int = None,
        page_size: int = None,
        start_date: int = None,
    ):
        # The product API. Valid values:
        # - **ID_CARD_2_META**: Two-element verification for ID cards.
        # - **ID_PERIOD**: Validity period verification for ID cards.
        # - **MOBILE_ONLINE_LENGTH**: Mobile number in-network duration.
        # - **MOBILE_ONLINE_STATUS**: Mobile number in-network status.
        # - **MOBILE_3_META_SIMPLE**: Simplified three-element verification for mobile numbers.
        # - **MOBILE_3_META**: Detailed three-element verification for mobile numbers.
        # - **MOBILE_2_META**: Two-element verification for mobile numbers.
        # - **BANK_CARD_N_META**: Detailed verification for bank cards.
        # - **MOBILE_DETECT**: Mobile number detection. 
        # - **VEHICLE_N_META**: Enhanced element verification for vehicles.
        # - **VEHICLE_PENTA_INFO**: Five-element information recognition for vehicles.
        # - **VEHICLE_LICENSE_INFO**: Vehicle information recognition.
        # - **VEHICLE_INSURE_DATE**: Vehicle insurance date query.
        # - **VEHICLE_CHECK**: Element verification for vehicles.
        # 
        # This parameter is required.
        self.api = api
        # The current page number.
        # 
        # This parameter is required.
        self.current_page = current_page
        # The end time of the query. The value is a UNIX timestamp.
        # 
        # This parameter is required.
        self.end_date = end_date
        # The number of entries per page.
        # 
        # This parameter is required.
        self.page_size = page_size
        # The start time of the query. The timestamp is in milliseconds.
        # 
        # This parameter is required.
        self.start_date = start_date

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.api is not None:
            result['Api'] = self.api

        if self.current_page is not None:
            result['CurrentPage'] = self.current_page

        if self.end_date is not None:
            result['EndDate'] = self.end_date

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.start_date is not None:
            result['StartDate'] = self.start_date

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Api') is not None:
            self.api = m.get('Api')

        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        if m.get('EndDate') is not None:
            self.end_date = m.get('EndDate')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('StartDate') is not None:
            self.start_date = m.get('StartDate')

        return self

