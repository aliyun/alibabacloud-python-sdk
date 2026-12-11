# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class VisitListRequest(DaraModel):
    def __init__(
        self,
        creator_name: str = None,
        customer_name: str = None,
        customer_uid: int = None,
        page_num: int = None,
        page_size: int = None,
        status: int = None,
        visit_begin_date: str = None,
        visit_end_date: str = None,
        visit_id: int = None,
    ):
        # The name of the visitor.
        self.creator_name = creator_name
        # The customer name. Fuzzy match is supported. This parameter is optional.
        self.customer_name = customer_name
        # The customer UID. This parameter is optional.
        self.customer_uid = customer_uid
        # The page number. Pages start from 1. Default value: 1.
        self.page_num = page_num
        # The number of entries per page. Default value: 20. Maximum value: 100.
        self.page_size = page_size
        # The status of the visit note.
        # - 2: No note recorded.
        # - 3: Note recorded.
        self.status = status
        # The lower limit of the visit plan start date. Format: yyyy-MM-dd. This parameter is optional.
        self.visit_begin_date = visit_begin_date
        # The upper limit of the visit plan start date. Format: yyyy-MM-dd. This parameter is optional.
        self.visit_end_date = visit_end_date
        # The visit ID. Exact match is supported. This parameter is optional.
        self.visit_id = visit_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.creator_name is not None:
            result['CreatorName'] = self.creator_name

        if self.customer_name is not None:
            result['CustomerName'] = self.customer_name

        if self.customer_uid is not None:
            result['CustomerUid'] = self.customer_uid

        if self.page_num is not None:
            result['PageNum'] = self.page_num

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.status is not None:
            result['Status'] = self.status

        if self.visit_begin_date is not None:
            result['VisitBeginDate'] = self.visit_begin_date

        if self.visit_end_date is not None:
            result['VisitEndDate'] = self.visit_end_date

        if self.visit_id is not None:
            result['VisitId'] = self.visit_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CreatorName') is not None:
            self.creator_name = m.get('CreatorName')

        if m.get('CustomerName') is not None:
            self.customer_name = m.get('CustomerName')

        if m.get('CustomerUid') is not None:
            self.customer_uid = m.get('CustomerUid')

        if m.get('PageNum') is not None:
            self.page_num = m.get('PageNum')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('VisitBeginDate') is not None:
            self.visit_begin_date = m.get('VisitBeginDate')

        if m.get('VisitEndDate') is not None:
            self.visit_end_date = m.get('VisitEndDate')

        if m.get('VisitId') is not None:
            self.visit_id = m.get('VisitId')

        return self

