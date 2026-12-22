# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dataphin_public20230630 import models as main_models
from darabonba.model import DaraModel

class ListSummaryTablesRequest(DaraModel):
    def __init__(
        self,
        biz_unit_id: int = None,
        env: str = None,
        op_tenant_id: int = None,
        op_user_id: str = None,
        query: main_models.ListSummaryTablesRequestQuery = None,
    ):
        # Required. The business unit ID. Only aggregate tables in visible projects under this unit in the current environment are returned.
        # 
        # This parameter is required.
        self.biz_unit_id = biz_unit_id
        # Optional. Default value: PROD. The basic mode uses only PROD (production environment). The standard mode supports DEV (development environment) or PROD (production environment). List and detail queries use the same environment.
        self.env = env
        # The tenant ID.
        # 
        # This parameter is required.
        self.op_tenant_id = op_tenant_id
        # The ID of the operator.
        self.op_user_id = op_user_id
        # Optional. Pass pagination and filter conditions as a JSON object. If omitted, the first page with 20 entries per page is queried. Example: {"PeriodTypes":["DAY"],"Page":1,"PageSize":20}.
        self.query = query

    def validate(self):
        if self.query:
            self.query.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.biz_unit_id is not None:
            result['BizUnitId'] = self.biz_unit_id

        if self.env is not None:
            result['Env'] = self.env

        if self.op_tenant_id is not None:
            result['OpTenantId'] = self.op_tenant_id

        if self.op_user_id is not None:
            result['OpUserId'] = self.op_user_id

        if self.query is not None:
            result['Query'] = self.query.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BizUnitId') is not None:
            self.biz_unit_id = m.get('BizUnitId')

        if m.get('Env') is not None:
            self.env = m.get('Env')

        if m.get('OpTenantId') is not None:
            self.op_tenant_id = m.get('OpTenantId')

        if m.get('OpUserId') is not None:
            self.op_user_id = m.get('OpUserId')

        if m.get('Query') is not None:
            temp_model = main_models.ListSummaryTablesRequestQuery()
            self.query = temp_model.from_map(m.get('Query'))

        return self

class ListSummaryTablesRequestQuery(DaraModel):
    def __init__(
        self,
        keyword: str = None,
        page: int = None,
        page_size: int = None,
        period_types: List[str] = None,
    ):
        # Optional. Enter a part of the English or Chinese name for fuzzy match. If omitted or only blank spaces are passed, no name filtering is applied.
        self.keyword = keyword
        # Optional. The page number starts from 1. Default value: 1. Increment Page by 1 for each subsequent page while keeping other filter conditions unchanged.
        self.page = page
        # Optional. The number of entries per page. Default value: 20. Both Page and PageSize must be positive integers, and their product must not exceed 2147483647.
        self.page_size = page_size
        # Optional. Pass an array of time granularity strings. Valid values: DAY (day), HOUR (hour), and MINUTE (minute). Example: ["DAY","HOUR"]. If omitted or an empty array [] is passed, no time granularity filtering is applied.
        self.period_types = period_types

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.keyword is not None:
            result['Keyword'] = self.keyword

        if self.page is not None:
            result['Page'] = self.page

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.period_types is not None:
            result['PeriodTypes'] = self.period_types

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Keyword') is not None:
            self.keyword = m.get('Keyword')

        if m.get('Page') is not None:
            self.page = m.get('Page')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('PeriodTypes') is not None:
            self.period_types = m.get('PeriodTypes')

        return self

