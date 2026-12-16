# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict, Any

from darabonba.model import DaraModel

class AggregateAppDatabaseRecordsRequest(DaraModel):
    def __init__(
        self,
        biz_id: str = None,
        distinct_field: str = None,
        filters: List[Dict[str, Any]] = None,
        group_by: List[str] = None,
        include_deleted: bool = None,
        limit: int = None,
        metrics: List[Dict[str, Any]] = None,
        mode: str = None,
        table: str = None,
    ):
        self.biz_id = biz_id
        self.distinct_field = distinct_field
        self.filters = filters
        self.group_by = group_by
        self.include_deleted = include_deleted
        self.limit = limit
        self.metrics = metrics
        self.mode = mode
        self.table = table

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.biz_id is not None:
            result['BizId'] = self.biz_id

        if self.distinct_field is not None:
            result['DistinctField'] = self.distinct_field

        if self.filters is not None:
            result['Filters'] = self.filters

        if self.group_by is not None:
            result['GroupBy'] = self.group_by

        if self.include_deleted is not None:
            result['IncludeDeleted'] = self.include_deleted

        if self.limit is not None:
            result['Limit'] = self.limit

        if self.metrics is not None:
            result['Metrics'] = self.metrics

        if self.mode is not None:
            result['Mode'] = self.mode

        if self.table is not None:
            result['Table'] = self.table

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BizId') is not None:
            self.biz_id = m.get('BizId')

        if m.get('DistinctField') is not None:
            self.distinct_field = m.get('DistinctField')

        if m.get('Filters') is not None:
            self.filters = m.get('Filters')

        if m.get('GroupBy') is not None:
            self.group_by = m.get('GroupBy')

        if m.get('IncludeDeleted') is not None:
            self.include_deleted = m.get('IncludeDeleted')

        if m.get('Limit') is not None:
            self.limit = m.get('Limit')

        if m.get('Metrics') is not None:
            self.metrics = m.get('Metrics')

        if m.get('Mode') is not None:
            self.mode = m.get('Mode')

        if m.get('Table') is not None:
            self.table = m.get('Table')

        return self

