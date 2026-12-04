# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListSimilarJobInfosRequest(DaraModel):
    def __init__(
        self,
        asc_order: bool = None,
        from_: int = None,
        id: str = None,
        instance_id: str = None,
        order_column: str = None,
        page_number: int = None,
        page_size: int = None,
        to: int = None,
        type: str = None,
    ):
        self.asc_order = asc_order
        # This parameter is required.
        self.from_ = from_
        self.id = id
        self.instance_id = instance_id
        self.order_column = order_column
        self.page_number = page_number
        self.page_size = page_size
        # This parameter is required.
        self.to = to
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.asc_order is not None:
            result['ascOrder'] = self.asc_order

        if self.from_ is not None:
            result['from'] = self.from_

        if self.id is not None:
            result['id'] = self.id

        if self.instance_id is not None:
            result['instanceId'] = self.instance_id

        if self.order_column is not None:
            result['orderColumn'] = self.order_column

        if self.page_number is not None:
            result['pageNumber'] = self.page_number

        if self.page_size is not None:
            result['pageSize'] = self.page_size

        if self.to is not None:
            result['to'] = self.to

        if self.type is not None:
            result['type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ascOrder') is not None:
            self.asc_order = m.get('ascOrder')

        if m.get('from') is not None:
            self.from_ = m.get('from')

        if m.get('id') is not None:
            self.id = m.get('id')

        if m.get('instanceId') is not None:
            self.instance_id = m.get('instanceId')

        if m.get('orderColumn') is not None:
            self.order_column = m.get('orderColumn')

        if m.get('pageNumber') is not None:
            self.page_number = m.get('pageNumber')

        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')

        if m.get('to') is not None:
            self.to = m.get('to')

        if m.get('type') is not None:
            self.type = m.get('type')

        return self

