# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dataphin_public20230630 import models as main_models
from darabonba.model import DaraModel

class ListAtomicIndexRequest(DaraModel):
    def __init__(
        self,
        atomic_index_filter_criteria: main_models.ListAtomicIndexRequestAtomicIndexFilterCriteria = None,
        biz_unit_id: int = None,
        env: str = None,
        op_tenant_id: int = None,
        op_user_id: str = None,
        pagination_criteria: main_models.ListAtomicIndexRequestPaginationCriteria = None,
        project_id: int = None,
        search_criteria: main_models.ListAtomicIndexRequestSearchCriteria = None,
    ):
        # Optional. A JSON object that specifies the atomic metric type, business entity, and development status. Specify only the fields that you want to filter by.
        self.atomic_index_filter_criteria = atomic_index_filter_criteria
        # Required. The business unit to query. If ProjectId is also specified, the project must belong to this business unit.
        # 
        # This parameter is required.
        self.biz_unit_id = biz_unit_id
        # For dual-environment projects, set this parameter to DEV to query the development environment or PROD to query the production environment. For basic projects, only PROD is supported. If omitted, the default value is PROD.
        self.env = env
        # The tenant ID.
        # 
        # This parameter is required.
        self.op_tenant_id = op_tenant_id
        # The operator ID.
        self.op_user_id = op_user_id
        # Optional. A JSON object. To query by page, use Page and PageSize. To query by offset, use Offset and PageSize. By default, 10 records are retrieved starting from the first record.
        self.pagination_criteria = pagination_criteria
        # Optional. If specified, the project must belong to the business unit specified by BizUnitId and you must have view permissions. If omitted, only the projects that the current user can view within the business unit are queried.
        self.project_id = project_id
        # Optional. A JSON object that provides name keywords or a range of owners. If both are specified, the query matches by name or owner.
        self.search_criteria = search_criteria

    def validate(self):
        if self.atomic_index_filter_criteria:
            self.atomic_index_filter_criteria.validate()
        if self.pagination_criteria:
            self.pagination_criteria.validate()
        if self.search_criteria:
            self.search_criteria.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.atomic_index_filter_criteria is not None:
            result['AtomicIndexFilterCriteria'] = self.atomic_index_filter_criteria.to_map()

        if self.biz_unit_id is not None:
            result['BizUnitId'] = self.biz_unit_id

        if self.env is not None:
            result['Env'] = self.env

        if self.op_tenant_id is not None:
            result['OpTenantId'] = self.op_tenant_id

        if self.op_user_id is not None:
            result['OpUserId'] = self.op_user_id

        if self.pagination_criteria is not None:
            result['PaginationCriteria'] = self.pagination_criteria.to_map()

        if self.project_id is not None:
            result['ProjectId'] = self.project_id

        if self.search_criteria is not None:
            result['SearchCriteria'] = self.search_criteria.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AtomicIndexFilterCriteria') is not None:
            temp_model = main_models.ListAtomicIndexRequestAtomicIndexFilterCriteria()
            self.atomic_index_filter_criteria = temp_model.from_map(m.get('AtomicIndexFilterCriteria'))

        if m.get('BizUnitId') is not None:
            self.biz_unit_id = m.get('BizUnitId')

        if m.get('Env') is not None:
            self.env = m.get('Env')

        if m.get('OpTenantId') is not None:
            self.op_tenant_id = m.get('OpTenantId')

        if m.get('OpUserId') is not None:
            self.op_user_id = m.get('OpUserId')

        if m.get('PaginationCriteria') is not None:
            temp_model = main_models.ListAtomicIndexRequestPaginationCriteria()
            self.pagination_criteria = temp_model.from_map(m.get('PaginationCriteria'))

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        if m.get('SearchCriteria') is not None:
            temp_model = main_models.ListAtomicIndexRequestSearchCriteria()
            self.search_criteria = temp_model.from_map(m.get('SearchCriteria'))

        return self

class ListAtomicIndexRequestSearchCriteria(DaraModel):
    def __init__(
        self,
        keyword: str = None,
        owner_id_list: List[str] = None,
    ):
        # Performs a fuzzy search by English or Chinese name. If omitted, no name filter is applied.
        self.keyword = keyword
        # An array of strings that represent owner user IDs. Used to match by owner. Pass user IDs instead of display names.
        self.owner_id_list = owner_id_list

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.keyword is not None:
            result['Keyword'] = self.keyword

        if self.owner_id_list is not None:
            result['OwnerIdList'] = self.owner_id_list

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Keyword') is not None:
            self.keyword = m.get('Keyword')

        if m.get('OwnerIdList') is not None:
            self.owner_id_list = m.get('OwnerIdList')

        return self

class ListAtomicIndexRequestPaginationCriteria(DaraModel):
    def __init__(
        self,
        do_not_count: bool = None,
        offset: int = None,
        page: int = None,
        page_size: int = None,
    ):
        # Specifies whether to skip counting the total number of records. If omitted or set to false, the total count is queried. Set this parameter to true to reduce counting overhead. When paginating, the pagination ends when the number of returned records is less than PageSize.
        self.do_not_count = do_not_count
        # Starts counting from 0. If a non-negative value is passed, it takes precedence over Page. Omit this parameter when querying by page number.
        self.offset = offset
        # Starts from 1. When paginating by page number, specify a positive PageSize and omit Offset. If neither the page number nor the offset is specified, the query starts from the first record.
        self.page = page
        # The maximum number of records to read at a time. If omitted or set to a value less than or equal to 0, the default value 10 is used.
        self.page_size = page_size

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.do_not_count is not None:
            result['DoNotCount'] = self.do_not_count

        if self.offset is not None:
            result['Offset'] = self.offset

        if self.page is not None:
            result['Page'] = self.page

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DoNotCount') is not None:
            self.do_not_count = m.get('DoNotCount')

        if m.get('Offset') is not None:
            self.offset = m.get('Offset')

        if m.get('Page') is not None:
            self.page = m.get('Page')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        return self

class ListAtomicIndexRequestAtomicIndexFilterCriteria(DaraModel):
    def __init__(
        self,
        atom_index_type: str = None,
        biz_entity_id_list: List[str] = None,
        status_list: List[str] = None,
    ):
        # Set this parameter to the string "0" to filter regular atomic metrics, or "1" to filter derived atomic metrics. If omitted, all types are queried. The return values are PROTO and DERIVED, respectively.
        self.atom_index_type = atom_index_type
        # An array of strings that represent business entity IDs. Use the ID of a business object or business activity. Specify one entity at a time, such as ["223386"].
        self.biz_entity_id_list = biz_entity_id_list
        # An array of strings that represent development status codes. Valid values: "0" for Draft, "1" for Submitting, "2" for Submitted, and "100" for Developing. For example, set this parameter to ["0","100"] to find working versions that are pending submission.
        self.status_list = status_list

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.atom_index_type is not None:
            result['AtomIndexType'] = self.atom_index_type

        if self.biz_entity_id_list is not None:
            result['BizEntityIdList'] = self.biz_entity_id_list

        if self.status_list is not None:
            result['StatusList'] = self.status_list

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AtomIndexType') is not None:
            self.atom_index_type = m.get('AtomIndexType')

        if m.get('BizEntityIdList') is not None:
            self.biz_entity_id_list = m.get('BizEntityIdList')

        if m.get('StatusList') is not None:
            self.status_list = m.get('StatusList')

        return self

