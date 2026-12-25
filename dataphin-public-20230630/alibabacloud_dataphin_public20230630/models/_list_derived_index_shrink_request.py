# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListDerivedIndexShrinkRequest(DaraModel):
    def __init__(
        self,
        biz_unit_id: int = None,
        derived_index_filter_criteria_shrink: str = None,
        env: str = None,
        op_tenant_id: int = None,
        op_user_id: str = None,
        pagination_criteria_shrink: str = None,
        project_id: int = None,
        search_criteria_shrink: str = None,
    ):
        # Required. The ID of the business unit to query. If ProjectId is also specified, the project must belong to this business unit.
        # 
        # This parameter is required.
        self.biz_unit_id = biz_unit_id
        # Optional. A JSON object used to filter derived metrics by parent atomic metric, business condition, statistical granularity, and other attributes. Each sub-item is an array of strings. Numeric IDs must also be enclosed in double quotation marks. We recommend that you omit SummaryIds for now.
        self.derived_index_filter_criteria_shrink = derived_index_filter_criteria_shrink
        # For dual-environment projects, set this parameter to DEV to query the development environment or PROD to query the production environment. For basic projects, only PROD is supported. If omitted, the default value is PROD.
        self.env = env
        # The tenant ID.
        # 
        # This parameter is required.
        self.op_tenant_id = op_tenant_id
        # The ID of the operator.
        self.op_user_id = op_user_id
        # Optional. A JSON object. To query by page, use Page and PageSize. To query by offset, use Offset and PageSize. By default, 10 records are retrieved starting from the first record.
        self.pagination_criteria_shrink = pagination_criteria_shrink
        # Optional. If specified, the project must belong to the business unit specified by BizUnitId and you must have view permissions on the project. If omitted, only projects in the business unit that the current user can view are queried.
        self.project_id = project_id
        # Optional. A JSON object used to perform fuzzy search on names by using the Keyword field. To filter by owner, use DerivedIndexFilterCriteria.Creator.
        self.search_criteria_shrink = search_criteria_shrink

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.biz_unit_id is not None:
            result['BizUnitId'] = self.biz_unit_id

        if self.derived_index_filter_criteria_shrink is not None:
            result['DerivedIndexFilterCriteria'] = self.derived_index_filter_criteria_shrink

        if self.env is not None:
            result['Env'] = self.env

        if self.op_tenant_id is not None:
            result['OpTenantId'] = self.op_tenant_id

        if self.op_user_id is not None:
            result['OpUserId'] = self.op_user_id

        if self.pagination_criteria_shrink is not None:
            result['PaginationCriteria'] = self.pagination_criteria_shrink

        if self.project_id is not None:
            result['ProjectId'] = self.project_id

        if self.search_criteria_shrink is not None:
            result['SearchCriteria'] = self.search_criteria_shrink

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BizUnitId') is not None:
            self.biz_unit_id = m.get('BizUnitId')

        if m.get('DerivedIndexFilterCriteria') is not None:
            self.derived_index_filter_criteria_shrink = m.get('DerivedIndexFilterCriteria')

        if m.get('Env') is not None:
            self.env = m.get('Env')

        if m.get('OpTenantId') is not None:
            self.op_tenant_id = m.get('OpTenantId')

        if m.get('OpUserId') is not None:
            self.op_user_id = m.get('OpUserId')

        if m.get('PaginationCriteria') is not None:
            self.pagination_criteria_shrink = m.get('PaginationCriteria')

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        if m.get('SearchCriteria') is not None:
            self.search_criteria_shrink = m.get('SearchCriteria')

        return self

