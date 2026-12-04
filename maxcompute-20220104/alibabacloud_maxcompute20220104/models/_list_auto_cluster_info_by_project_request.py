# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListAutoClusterInfoByProjectRequest(DaraModel):
    def __init__(
        self,
        order: bool = None,
        page_number: int = None,
        page_size: int = None,
        schema: str = None,
        since_created: bool = None,
        sort_field: str = None,
        table: str = None,
    ):
        # Specifies the sort order. A value of true indicates ascending order. A value of false indicates descending order. Default value: false.
        self.order = order
        # The page number. Pages start from 1. Default value: 1.
        self.page_number = page_number
        # The number of entries per page. Default value: 10.
        self.page_size = page_size
        # The name of the schema to which the table belongs.
        self.schema = schema
        # Specifies the scope of benefit statistics. A value of false indicates that the daily benefits in the latest batch of data are retrieved. A value of true indicates that the cumulative benefits after clustering is applied are calculated. Default value: false.
        self.since_created = since_created
        # The sort field. Valid values: savedTime, savedCu, savedShuffle, benefitJobCount, and date. Default value: savedCu.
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
        if self.order is not None:
            result['order'] = self.order

        if self.page_number is not None:
            result['pageNumber'] = self.page_number

        if self.page_size is not None:
            result['pageSize'] = self.page_size

        if self.schema is not None:
            result['schema'] = self.schema

        if self.since_created is not None:
            result['sinceCreated'] = self.since_created

        if self.sort_field is not None:
            result['sortField'] = self.sort_field

        if self.table is not None:
            result['table'] = self.table

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('order') is not None:
            self.order = m.get('order')

        if m.get('pageNumber') is not None:
            self.page_number = m.get('pageNumber')

        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')

        if m.get('schema') is not None:
            self.schema = m.get('schema')

        if m.get('sinceCreated') is not None:
            self.since_created = m.get('sinceCreated')

        if m.get('sortField') is not None:
            self.sort_field = m.get('sortField')

        if m.get('table') is not None:
            self.table = m.get('table')

        return self

