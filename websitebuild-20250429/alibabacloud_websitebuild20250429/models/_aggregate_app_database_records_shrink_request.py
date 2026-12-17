# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class AggregateAppDatabaseRecordsShrinkRequest(DaraModel):
    def __init__(
        self,
        biz_id: str = None,
        distinct_field: str = None,
        filters_shrink: str = None,
        group_by_shrink: str = None,
        include_deleted: bool = None,
        limit: int = None,
        metrics_shrink: str = None,
        mode: str = None,
        table: str = None,
    ):
        # The business ID of the target site. Use a site that the current account has permissions to manage and that has been initialized with the standard CMS.
        self.biz_id = biz_id
        # The name of the field used to query distinct values. This parameter is only applicable to the distinct_values mode.
        self.distinct_field = distinct_field
        # The filter conditions in JSON format.
        self.filters_shrink = filters_shrink
        # The array of grouping fields.
        self.group_by_shrink = group_by_shrink
        # Specifies whether to include soft-deleted primary records. Default value: false.
        self.include_deleted = include_deleted
        # The maximum number of rows to return for the statistical results. Maximum value: 2000.
        self.limit = limit
        # The array of aggregation metrics.
        self.metrics_shrink = metrics_shrink
        # The statistical method. group_agg performs grouping and aggregation by field, distinct_values queries deduplicate values, and jsonb_specs_summary summarizes item specifications.
        self.mode = mode
        # The name of the site content table. Use lowercase table names. The available options depend on the operation. For example, products represents items.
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

        if self.filters_shrink is not None:
            result['Filters'] = self.filters_shrink

        if self.group_by_shrink is not None:
            result['GroupBy'] = self.group_by_shrink

        if self.include_deleted is not None:
            result['IncludeDeleted'] = self.include_deleted

        if self.limit is not None:
            result['Limit'] = self.limit

        if self.metrics_shrink is not None:
            result['Metrics'] = self.metrics_shrink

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
            self.filters_shrink = m.get('Filters')

        if m.get('GroupBy') is not None:
            self.group_by_shrink = m.get('GroupBy')

        if m.get('IncludeDeleted') is not None:
            self.include_deleted = m.get('IncludeDeleted')

        if m.get('Limit') is not None:
            self.limit = m.get('Limit')

        if m.get('Metrics') is not None:
            self.metrics_shrink = m.get('Metrics')

        if m.get('Mode') is not None:
            self.mode = m.get('Mode')

        if m.get('Table') is not None:
            self.table = m.get('Table')

        return self

