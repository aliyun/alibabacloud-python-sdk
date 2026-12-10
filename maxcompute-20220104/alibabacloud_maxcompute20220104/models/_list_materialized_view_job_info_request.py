# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListMaterializedViewJobInfoRequest(DaraModel):
    def __init__(
        self,
        from_: str = None,
        page_number: int = None,
        page_size: int = None,
    ):
        # The start date for job statistics, including the current day. If this parameter is omitted, the query starts from 5 days before the current date. The format is yyyyMMdd.
        self.from_ = from_
        # The page number. Pages start from 1. Default value: 1.
        self.page_number = page_number
        # The number of entries per page. The value must be a positive integer. Default value: 10.
        self.page_size = page_size

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.from_ is not None:
            result['from'] = self.from_

        if self.page_number is not None:
            result['pageNumber'] = self.page_number

        if self.page_size is not None:
            result['pageSize'] = self.page_size

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('from') is not None:
            self.from_ = m.get('from')

        if m.get('pageNumber') is not None:
            self.page_number = m.get('pageNumber')

        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')

        return self

