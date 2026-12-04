# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListProjectMvRecommendationsRequest(DaraModel):
    def __init__(
        self,
        from_: str = None,
        order: str = None,
        page_number: int = None,
        page_size: int = None,
        sort_field: str = None,
        table_name: str = None,
        to: str = None,
        type: str = None,
    ):
        # The start date for the recommendation analysis. The format is yyyyMMdd.
        self.from_ = from_
        # The sort order. Valid values: asc for ascending order, and desc for descending order. Default value: desc.
        self.order = order
        # The page number. Pages start from 1. Default value: 1.
        self.page_number = page_number
        # The number of entries per page. The value must be a positive integer. Default value: 10.
        self.page_size = page_size
        # The field used for sorting. Valid values: score, level, inputSize, complexity, calculation, affectInstanceCount, and ds. Default value: score.
        self.sort_field = sort_field
        # The filter condition for source tables. Separate multiple table names with commas.
        self.table_name = table_name
        # The end date for the recommendation analysis. The format is yyyyMMdd.
        self.to = to
        # The operation types of the recommended SQL statements. A value of join indicates a join operation, and a value of aggregate indicates an aggregation operation. Separate multiple types with commas.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.from_ is not None:
            result['from'] = self.from_

        if self.order is not None:
            result['order'] = self.order

        if self.page_number is not None:
            result['pageNumber'] = self.page_number

        if self.page_size is not None:
            result['pageSize'] = self.page_size

        if self.sort_field is not None:
            result['sortField'] = self.sort_field

        if self.table_name is not None:
            result['tableName'] = self.table_name

        if self.to is not None:
            result['to'] = self.to

        if self.type is not None:
            result['type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('from') is not None:
            self.from_ = m.get('from')

        if m.get('order') is not None:
            self.order = m.get('order')

        if m.get('pageNumber') is not None:
            self.page_number = m.get('pageNumber')

        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')

        if m.get('sortField') is not None:
            self.sort_field = m.get('sortField')

        if m.get('tableName') is not None:
            self.table_name = m.get('tableName')

        if m.get('to') is not None:
            self.to = m.get('to')

        if m.get('type') is not None:
            self.type = m.get('type')

        return self

