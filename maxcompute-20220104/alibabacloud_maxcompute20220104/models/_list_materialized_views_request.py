# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListMaterializedViewsRequest(DaraModel):
    def __init__(
        self,
        from_: str = None,
        id: str = None,
        mv_filter: str = None,
        order: str = None,
        owner: str = None,
        page_number: int = None,
        page_size: int = None,
        sort_field: str = None,
        status: str = None,
        to: str = None,
    ):
        # The start date of the query. The format is yyyyMMdd.
        self.from_ = from_
        # The filter condition for recommendation IDs. Separate multiple IDs with commas.
        self.id = id
        # The name prefix of the materialized view.
        self.mv_filter = mv_filter
        # The sort order. Valid values: asc (ascending order) and desc (descending order). Default value: desc.
        self.order = order
        # The owner of the materialized view.
        self.owner = owner
        # The page number. Pages start from 1. Default value: 1.
        self.page_number = page_number
        # The number of entries per page. The value must be a positive integer. Default value: 10.
        self.page_size = page_size
        # The field used for sorting. Valid values: createTime, usedCount, savedCu, savedCalculation, savedTime, and the LastDay fields corresponding to the last four fields. Default value: createTime.
        self.sort_field = sort_field
        # The creation status used to filter materialized views. For example, CREATED indicates that the view is created, and CREATING indicates that the view is being created.
        self.status = status
        # The end date of the query. The format is yyyyMMdd.
        self.to = to

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.from_ is not None:
            result['from'] = self.from_

        if self.id is not None:
            result['id'] = self.id

        if self.mv_filter is not None:
            result['mvFilter'] = self.mv_filter

        if self.order is not None:
            result['order'] = self.order

        if self.owner is not None:
            result['owner'] = self.owner

        if self.page_number is not None:
            result['pageNumber'] = self.page_number

        if self.page_size is not None:
            result['pageSize'] = self.page_size

        if self.sort_field is not None:
            result['sortField'] = self.sort_field

        if self.status is not None:
            result['status'] = self.status

        if self.to is not None:
            result['to'] = self.to

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('from') is not None:
            self.from_ = m.get('from')

        if m.get('id') is not None:
            self.id = m.get('id')

        if m.get('mvFilter') is not None:
            self.mv_filter = m.get('mvFilter')

        if m.get('order') is not None:
            self.order = m.get('order')

        if m.get('owner') is not None:
            self.owner = m.get('owner')

        if m.get('pageNumber') is not None:
            self.page_number = m.get('pageNumber')

        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')

        if m.get('sortField') is not None:
            self.sort_field = m.get('sortField')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('to') is not None:
            self.to = m.get('to')

        return self

