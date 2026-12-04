# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListAutoClusterSuggestionByProjectRequest(DaraModel):
    def __init__(
        self,
        date: str = None,
        order: bool = None,
        page_number: int = None,
        page_size: int = None,
        schema: str = None,
        sort_field: str = None,
        table: str = None,
    ):
        # The date of the analysis batch in the yyyyMMdd format. If this parameter is not specified, the latest batch of the corresponding dataset is used.
        self.date = date
        # The sort order. A value of true indicates ascending order, and a value of false indicates descending order. Default value: false.
        self.order = order
        # The page number. Pages start from page 1. Default value: 1.
        self.page_number = page_number
        # The number of entries per page. Default value: 10.
        self.page_size = page_size
        # The name of the schema to which the table belongs.
        self.schema = schema
        # The field used for sorting. Valid values: score, savedShuffle, and bucketNum. Default value: score.
        self.sort_field = sort_field
        # The name of the MaxCompute table.
        self.table = table

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.date is not None:
            result['date'] = self.date

        if self.order is not None:
            result['order'] = self.order

        if self.page_number is not None:
            result['pageNumber'] = self.page_number

        if self.page_size is not None:
            result['pageSize'] = self.page_size

        if self.schema is not None:
            result['schema'] = self.schema

        if self.sort_field is not None:
            result['sortField'] = self.sort_field

        if self.table is not None:
            result['table'] = self.table

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('date') is not None:
            self.date = m.get('date')

        if m.get('order') is not None:
            self.order = m.get('order')

        if m.get('pageNumber') is not None:
            self.page_number = m.get('pageNumber')

        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')

        if m.get('schema') is not None:
            self.schema = m.get('schema')

        if m.get('sortField') is not None:
            self.sort_field = m.get('sortField')

        if m.get('table') is not None:
            self.table = m.get('table')

        return self

