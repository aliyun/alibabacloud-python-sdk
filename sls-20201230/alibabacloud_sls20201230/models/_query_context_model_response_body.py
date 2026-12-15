# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class QueryContextModelResponseBody(DaraModel):
    def __init__(
        self,
        data: List[List[str]] = None,
        header: List[str] = None,
    ):
        # The array of result rows. Each row is an array whose elements correspond one-to-one in order with the header. An empty array [] is returned if no matches are found.
        self.data = data
        # The array of column names. The columns vary based on the projection in the SPL query. If no explicit projection is specified, the default columns are kind, metadata, schema, and spec.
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

