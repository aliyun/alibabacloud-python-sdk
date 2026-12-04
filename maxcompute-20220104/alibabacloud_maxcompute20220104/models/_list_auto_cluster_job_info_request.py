# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListAutoClusterJobInfoRequest(DaraModel):
    def __init__(
        self,
        order: bool = None,
        page_number: int = None,
        page_size: int = None,
        schema: str = None,
        since_created: bool = None,
        sort_field: str = None,
    ):
        # The sort order. A value of true indicates ascending order. A value of false indicates descending order. Default value: false.
        self.order = order
        # The page number. Pages start from 1. Default value: 1.
        self.page_number = page_number
        # The number of entries per page. Default value: 10.
        self.page_size = page_size
        # The name of the schema to which the table belongs.
        self.schema = schema
        # The scope of benefit statistics. A value of false indicates that the daily benefits from the latest batch of data are retrieved. A value of true indicates that the cumulative benefits after auto-clustering is applied are calculated. Default value: false.
        self.since_created = since_created
        # The sort field. Valid values: `savedTime`, `savedCu`, and `savedShuffle`. Default value: `savedCu`.
        self.sort_field = sort_field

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

        return self

