# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class LeadsReportRecordsRequest(DaraModel):
    def __init__(
        self,
        leads_id: int = None,
        page_no: int = None,
        page_size: int = None,
    ):
        # The primary key ID of the lead. This parameter is required.
        # 
        # This parameter is required.
        self.leads_id = leads_id
        # The page number. Pages start from 1.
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
        if self.leads_id is not None:
            result['LeadsId'] = self.leads_id

        if self.page_no is not None:
            result['PageNo'] = self.page_no

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('LeadsId') is not None:
            self.leads_id = m.get('LeadsId')

        if m.get('PageNo') is not None:
            self.page_no = m.get('PageNo')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        return self

