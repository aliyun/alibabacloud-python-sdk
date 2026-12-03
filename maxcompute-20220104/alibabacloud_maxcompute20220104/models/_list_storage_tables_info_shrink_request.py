# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListStorageTablesInfoShrinkRequest(DaraModel):
    def __init__(
        self,
        asc_order: bool = None,
        date: str = None,
        order_column: str = None,
        page_number: int = None,
        page_size: int = None,
        recent_days: int = None,
        region: str = None,
        schema: str = None,
        table_prefix: str = None,
        tenant_id: str = None,
        types_shrink: str = None,
    ):
        # Specifies whether to sort the results in ascending order when orderColumn is specified. A value of true indicates ascending order, and a value of false indicates descending order. Default value: false.
        self.asc_order = asc_order
        # The statistical snapshot date. The format is yyyyMMdd. The date must be earlier than the current day.
        # 
        # This parameter is required.
        self.date = date
        # The field used for sorting. Valid values: totalStorageFileCount, totalStorage, standardStorageFileCount, standardStorage, longTermStorageFileCount, longTermStorage, lowFreqStorageFileCount, lowFreqStorage, totalFrequency, and totalInputAmount. If this parameter is not specified, no sorting is applied.
        self.order_column = order_column
        # The page number. Pages start from 1. Default value: 1.
        self.page_number = page_number
        # The number of entries per page. Default value: 10. Maximum value: 100. If the value exceeds 100, it is processed as 100.
        self.page_size = page_size
        # The number of days to look back for calculating the total storage change rate. The value must be greater than 0. Default value: 1. For example, a value of 7 indicates that the storage usage on the statistical date is compared with the snapshot from 7 days ago.
        self.recent_days = recent_days
        # The region ID.
        self.region = region
        # The name of the schema to query. If this parameter is not specified, the default schema is queried.
        self.schema = schema
        # The table name prefix used to filter tables by name. For example, sales matches tables whose names start with sales.
        self.table_prefix = table_prefix
        # The tenant ID. You can view the tenant ID by logging on to the MaxCompute console and choosing **Tenant Management** > **Tenant Properties** in the left-side navigation pane.
        self.tenant_id = tenant_id
        # The storage type filter. Valid values:
        # - standardStorage: standard storage
        # - lowFreqStorage: infrequent access storage
        # - longTermStorage: long-term storage
        # - mixedStorage: mixed storage
        # If this parameter is not specified, tables are not filtered by storage type.
        self.types_shrink = types_shrink

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.asc_order is not None:
            result['ascOrder'] = self.asc_order

        if self.date is not None:
            result['date'] = self.date

        if self.order_column is not None:
            result['orderColumn'] = self.order_column

        if self.page_number is not None:
            result['pageNumber'] = self.page_number

        if self.page_size is not None:
            result['pageSize'] = self.page_size

        if self.recent_days is not None:
            result['recentDays'] = self.recent_days

        if self.region is not None:
            result['region'] = self.region

        if self.schema is not None:
            result['schema'] = self.schema

        if self.table_prefix is not None:
            result['tablePrefix'] = self.table_prefix

        if self.tenant_id is not None:
            result['tenantId'] = self.tenant_id

        if self.types_shrink is not None:
            result['types'] = self.types_shrink

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ascOrder') is not None:
            self.asc_order = m.get('ascOrder')

        if m.get('date') is not None:
            self.date = m.get('date')

        if m.get('orderColumn') is not None:
            self.order_column = m.get('orderColumn')

        if m.get('pageNumber') is not None:
            self.page_number = m.get('pageNumber')

        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')

        if m.get('recentDays') is not None:
            self.recent_days = m.get('recentDays')

        if m.get('region') is not None:
            self.region = m.get('region')

        if m.get('schema') is not None:
            self.schema = m.get('schema')

        if m.get('tablePrefix') is not None:
            self.table_prefix = m.get('tablePrefix')

        if m.get('tenantId') is not None:
            self.tenant_id = m.get('tenantId')

        if m.get('types') is not None:
            self.types_shrink = m.get('types')

        return self

