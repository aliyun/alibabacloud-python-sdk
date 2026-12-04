# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetStorageSuggestionRequest(DaraModel):
    def __init__(
        self,
        asc_order: bool = None,
        order_column: str = None,
        page_number: int = None,
        page_size: int = None,
        project_prefix: str = None,
        region: str = None,
        tenant_id: str = None,
    ):
        # Specifies whether to sort the results in ascending order based on the specified field. Default value: false, which indicates descending order.
        self.asc_order = asc_order
        # The sort field. Valid values: price, suggestedPrice, and savedPrice. Default value: savedPrice.
        self.order_column = order_column
        # The page number. Pages start from 1. Default value: 1.
        self.page_number = page_number
        # The number of records to return per page. Default value: 10. Maximum value: 100.
        self.page_size = page_size
        # The project name prefix. If omitted, all projects are queried.
        self.project_prefix = project_prefix
        # The MaxCompute region ID. If omitted, the region in the request context is used.
        self.region = region
        # The MaxCompute tenant ID. If omitted, the tenant in the request context is used.
        self.tenant_id = tenant_id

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

        if self.project_prefix is not None:
            result['projectPrefix'] = self.project_prefix

        if self.region is not None:
            result['region'] = self.region

        if self.tenant_id is not None:
            result['tenantId'] = self.tenant_id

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

        if m.get('projectPrefix') is not None:
            self.project_prefix = m.get('projectPrefix')

        if m.get('region') is not None:
            self.region = m.get('region')

        if m.get('tenantId') is not None:
            self.tenant_id = m.get('tenantId')

        return self

