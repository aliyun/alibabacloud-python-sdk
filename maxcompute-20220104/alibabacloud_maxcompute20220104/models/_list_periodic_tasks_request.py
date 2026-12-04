# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListPeriodicTasksRequest(DaraModel):
    def __init__(
        self,
        marker: str = None,
        max_item: int = None,
        order: bool = None,
        schema: str = None,
        sort_field: str = None,
        status: str = None,
        task_name_prefix: str = None,
    ):
        self.marker = marker
        self.max_item = max_item
        self.order = order
        self.schema = schema
        self.sort_field = sort_field
        self.status = status
        self.task_name_prefix = task_name_prefix

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.marker is not None:
            result['marker'] = self.marker

        if self.max_item is not None:
            result['maxItem'] = self.max_item

        if self.order is not None:
            result['order'] = self.order

        if self.schema is not None:
            result['schema'] = self.schema

        if self.sort_field is not None:
            result['sortField'] = self.sort_field

        if self.status is not None:
            result['status'] = self.status

        if self.task_name_prefix is not None:
            result['taskNamePrefix'] = self.task_name_prefix

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('marker') is not None:
            self.marker = m.get('marker')

        if m.get('maxItem') is not None:
            self.max_item = m.get('maxItem')

        if m.get('order') is not None:
            self.order = m.get('order')

        if m.get('schema') is not None:
            self.schema = m.get('schema')

        if m.get('sortField') is not None:
            self.sort_field = m.get('sortField')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('taskNamePrefix') is not None:
            self.task_name_prefix = m.get('taskNamePrefix')

        return self

