# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetStorageSuggestionByProjectRequest(DaraModel):
    def __init__(
        self,
        asc_order: bool = None,
        order_column: str = None,
        page_number: int = None,
        page_size: int = None,
        partition: str = None,
        region: str = None,
        schema: str = None,
        suggest_type: str = None,
        table: str = None,
        tenant_id: str = None,
        type: str = None,
    ):
        # Specifies whether to sort the results in ascending order by the specified field. Default value: false, which indicates descending order.
        self.asc_order = asc_order
        # The sort field. Valid values: size, price, suggestedPrice, savedPrice, lastAccessTime, and createTime. Default value: savedPrice.
        self.order_column = order_column
        # The page number. Pages start from 1. Default value: 1.
        self.page_number = page_number
        # The number of records to return per page. Default value: 10. Maximum value: 100.
        self.page_size = page_size
        # The partition name or partition expression prefix. If omitted, all partitions are queried.
        self.partition = partition
        # The MaxCompute region ID. If omitted, the region in the request context is used.
        self.region = region
        # The schema to which the table belongs. Default value: default.
        self.schema = schema
        # The suggested storage type. Valid values: standard (standard storage), lowfrequency (low-frequency storage), and longterm (long-term storage).
        self.suggest_type = suggest_type
        # The table name prefix. If omitted, all tables are queried.
        self.table = table
        # The MaxCompute tenant ID. If omitted, the tenant in the request context is used.
        self.tenant_id = tenant_id
        # The current storage type. Valid values: standard (standard storage), lowfrequency (low-frequency storage), and longterm (long-term storage).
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

        if self.order_column is not None:
            result['orderColumn'] = self.order_column

        if self.page_number is not None:
            result['pageNumber'] = self.page_number

        if self.page_size is not None:
            result['pageSize'] = self.page_size

        if self.partition is not None:
            result['partition'] = self.partition

        if self.region is not None:
            result['region'] = self.region

        if self.schema is not None:
            result['schema'] = self.schema

        if self.suggest_type is not None:
            result['suggestType'] = self.suggest_type

        if self.table is not None:
            result['table'] = self.table

        if self.tenant_id is not None:
            result['tenantId'] = self.tenant_id

        if self.type is not None:
            result['type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ascOrder') is not None:
            self.asc_order = m.get('ascOrder')

        if m.get('orderColumn') is not None:
            self.order_column = m.get('orderColumn')

        if m.get('pageNumber') is not None:
            self.page_number = m.get('pageNumber')

        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')

        if m.get('partition') is not None:
            self.partition = m.get('partition')

        if m.get('region') is not None:
            self.region = m.get('region')

        if m.get('schema') is not None:
            self.schema = m.get('schema')

        if m.get('suggestType') is not None:
            self.suggest_type = m.get('suggestType')

        if m.get('table') is not None:
            self.table = m.get('table')

        if m.get('tenantId') is not None:
            self.tenant_id = m.get('tenantId')

        if m.get('type') is not None:
            self.type = m.get('type')

        return self

