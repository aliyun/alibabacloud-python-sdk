# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class QuerySourceModelResponseBody(DaraModel):
    def __init__(
        self,
        data: List[List[str]] = None,
        header: List[str] = None,
    ):
        # The data rows in the query result. If no data is matched, an empty array [] is returned.
        self.data = data
        # The column names matched by this query. The order corresponds one-to-one with the values in each data row. If no results are found, an empty array [] is returned.
        self.header = header

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data is not None:
            result['data'] = self.data

        if self.header is not None:
            result['header'] = self.header

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('data') is not None:
            self.data = m.get('data')

        if m.get('header') is not None:
            self.header = m.get('header')

        return self

