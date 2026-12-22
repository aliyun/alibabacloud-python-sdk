# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dataphin_public20230630 import models as main_models
from darabonba.model import DaraModel

class ListLogicalTablesRequest(DaraModel):
    def __init__(
        self,
        env: str = None,
        op_tenant_id: int = None,
        op_user_id: str = None,
        project_id: int = None,
        query: main_models.ListLogicalTablesRequestQuery = None,
    ):
        # Optional. Default value: PROD. In basic mode, only PROD (production environment) is used. In standard mode, you can select DEV (development environment) or PROD (production environment). Use the same environment for list and detail queries.
        self.env = env
        # The tenant ID.
        # 
        # This parameter is required.
        self.op_tenant_id = op_tenant_id
        # The operator ID.
        self.op_user_id = op_user_id
        # Required. The ID of the target project that you have view permissions for. Reuse this ID when querying details.
        # 
        # This parameter is required.
        self.project_id = project_id
        # Optional. Pass pagination and filter conditions as a JSON object. If omitted, the first page is queried with 20 entries per page. Example: {"TableType":"FACT","SubTypes":["TRANSACTION_FACT"],"Page":1,"PageSize":20}.
        self.query = query

    def validate(self):
        if self.query:
            self.query.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.env is not None:
            result['Env'] = self.env

        if self.op_tenant_id is not None:
            result['OpTenantId'] = self.op_tenant_id

        if self.op_user_id is not None:
            result['OpUserId'] = self.op_user_id

        if self.project_id is not None:
            result['ProjectId'] = self.project_id

        if self.query is not None:
            result['Query'] = self.query.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Env') is not None:
            self.env = m.get('Env')

        if m.get('OpTenantId') is not None:
            self.op_tenant_id = m.get('OpTenantId')

        if m.get('OpUserId') is not None:
            self.op_user_id = m.get('OpUserId')

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        if m.get('Query') is not None:
            temp_model = main_models.ListLogicalTablesRequestQuery()
            self.query = temp_model.from_map(m.get('Query'))

        return self

class ListLogicalTablesRequestQuery(DaraModel):
    def __init__(
        self,
        data_domain_ids: List[int] = None,
        dev_statuses: List[str] = None,
        keyword: str = None,
        page: int = None,
        page_size: int = None,
        period_types: List[str] = None,
        sub_types: List[str] = None,
        table_type: str = None,
    ):
        # Optional. Pass an array of positive integer IDs for data domains to retain only tables in the selected data domains. If omitted or set to [], no data domain filtering is applied.
        self.data_domain_ids = data_domain_ids
        # Optional. Pass an array of development statuses. Valid values: DRAFT (draft), DEVELOPING (developing), SUBMITTING (submitting), and SUBMITTED (submitted). Example: ["DRAFT","DEVELOPING"]. If omitted or set to [], no status restriction is applied.
        self.dev_statuses = dev_statuses
        # Optional. Enter a part of the English or Chinese name for fuzzy match. If omitted or only blank spaces are passed, no name filtering is applied.
        self.keyword = keyword
        # Optional. The page number, starting from 1. Default value: 1. Increment Page by 1 for each subsequent page while keeping other filter conditions unchanged.
        self.page = page
        # Optional. The number of entries per page. Default value: 20. Both Page and PageSize must be positive integers, and their product must not exceed 2147483647.
        self.page_size = page_size
        # Optional. Pass an array of period type strings. Valid values: DAY (day), HOUR (hour), and MINUTE (minute). Example: ["DAY","HOUR"]. If omitted or set to [], no period type filtering is applied.
        self.period_types = period_types
        # Optional. Pass an array of subtype strings. For DIM, valid values are NORMAL_DIM (normal), ENUM_DIM (enumeration), and VIRTUAL_DIM (virtual). For FACT, valid values are TRANSACTION_FACT (transaction), SNAPSHOT_FACT (snapshot), and ACCUMULATING_FACT (accumulating). If TableType is specified at the same time, all elements must belong to that type. If omitted or set to [], no subtype filtering is applied. Filtering by hierarchy dimension is not supported.
        self.sub_types = sub_types
        # Optional. Set to DIM to query dimension tables, or FACT to query fact tables. If omitted, both types of tables are returned. Pass enum names in uppercase.
        self.table_type = table_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data_domain_ids is not None:
            result['DataDomainIds'] = self.data_domain_ids

        if self.dev_statuses is not None:
            result['DevStatuses'] = self.dev_statuses

        if self.keyword is not None:
            result['Keyword'] = self.keyword

        if self.page is not None:
            result['Page'] = self.page

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.period_types is not None:
            result['PeriodTypes'] = self.period_types

        if self.sub_types is not None:
            result['SubTypes'] = self.sub_types

        if self.table_type is not None:
            result['TableType'] = self.table_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DataDomainIds') is not None:
            self.data_domain_ids = m.get('DataDomainIds')

        if m.get('DevStatuses') is not None:
            self.dev_statuses = m.get('DevStatuses')

        if m.get('Keyword') is not None:
            self.keyword = m.get('Keyword')

        if m.get('Page') is not None:
            self.page = m.get('Page')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('PeriodTypes') is not None:
            self.period_types = m.get('PeriodTypes')

        if m.get('SubTypes') is not None:
            self.sub_types = m.get('SubTypes')

        if m.get('TableType') is not None:
            self.table_type = m.get('TableType')

        return self

