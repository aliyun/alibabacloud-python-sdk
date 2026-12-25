# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dataphin_public20230630 import models as main_models
from darabonba.model import DaraModel

class ListDerivedIndexRequest(DaraModel):
    def __init__(
        self,
        biz_unit_id: int = None,
        derived_index_filter_criteria: main_models.ListDerivedIndexRequestDerivedIndexFilterCriteria = None,
        env: str = None,
        op_tenant_id: int = None,
        op_user_id: str = None,
        pagination_criteria: main_models.ListDerivedIndexRequestPaginationCriteria = None,
        project_id: int = None,
        search_criteria: main_models.ListDerivedIndexRequestSearchCriteria = None,
    ):
        # Required. The ID of the business unit to query. If ProjectId is also specified, the project must belong to this business unit.
        # 
        # This parameter is required.
        self.biz_unit_id = biz_unit_id
        # Optional. A JSON object used to filter derived metrics by parent atomic metric, business condition, statistical granularity, and other attributes. Each sub-item is an array of strings. Numeric IDs must also be enclosed in double quotation marks. We recommend that you omit SummaryIds for now.
        self.derived_index_filter_criteria = derived_index_filter_criteria
        # For dual-environment projects, set this parameter to DEV to query the development environment or PROD to query the production environment. For basic projects, only PROD is supported. If omitted, the default value is PROD.
        self.env = env
        # The tenant ID.
        # 
        # This parameter is required.
        self.op_tenant_id = op_tenant_id
        # The ID of the operator.
        self.op_user_id = op_user_id
        # Optional. A JSON object. To query by page, use Page and PageSize. To query by offset, use Offset and PageSize. By default, 10 records are retrieved starting from the first record.
        self.pagination_criteria = pagination_criteria
        # Optional. If specified, the project must belong to the business unit specified by BizUnitId and you must have view permissions on the project. If omitted, only projects in the business unit that the current user can view are queried.
        self.project_id = project_id
        # Optional. A JSON object used to perform fuzzy search on names by using the Keyword field. To filter by owner, use DerivedIndexFilterCriteria.Creator.
        self.search_criteria = search_criteria

    def validate(self):
        if self.derived_index_filter_criteria:
            self.derived_index_filter_criteria.validate()
        if self.pagination_criteria:
            self.pagination_criteria.validate()
        if self.search_criteria:
            self.search_criteria.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.biz_unit_id is not None:
            result['BizUnitId'] = self.biz_unit_id

        if self.derived_index_filter_criteria is not None:
            result['DerivedIndexFilterCriteria'] = self.derived_index_filter_criteria.to_map()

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
        if m.get('BizUnitId') is not None:
            self.biz_unit_id = m.get('BizUnitId')

        if m.get('DerivedIndexFilterCriteria') is not None:
            temp_model = main_models.ListDerivedIndexRequestDerivedIndexFilterCriteria()
            self.derived_index_filter_criteria = temp_model.from_map(m.get('DerivedIndexFilterCriteria'))

        if m.get('Env') is not None:
            self.env = m.get('Env')

        if m.get('OpTenantId') is not None:
            self.op_tenant_id = m.get('OpTenantId')

        if m.get('OpUserId') is not None:
            self.op_user_id = m.get('OpUserId')

        if m.get('PaginationCriteria') is not None:
            temp_model = main_models.ListDerivedIndexRequestPaginationCriteria()
            self.pagination_criteria = temp_model.from_map(m.get('PaginationCriteria'))

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        if m.get('SearchCriteria') is not None:
            temp_model = main_models.ListDerivedIndexRequestSearchCriteria()
            self.search_criteria = temp_model.from_map(m.get('SearchCriteria'))

        return self

class ListDerivedIndexRequestSearchCriteria(DaraModel):
    def __init__(
        self,
        keyword: str = None,
        owner_id_list: List[str] = None,
    ):
        # Performs a fuzzy search by English or Chinese name. If omitted, no restriction is applied to the name.
        self.keyword = keyword
        # This field is not used for the current derived metric name search. We recommend that you omit it. To query by owner, pass DerivedIndexFilterCriteria.Creator.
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

class ListDerivedIndexRequestPaginationCriteria(DaraModel):
    def __init__(
        self,
        do_not_count: bool = None,
        offset: int = None,
        page: int = None,
        page_size: int = None,
    ):
        # If omitted or set to false, the total count is queried. Set this parameter to true to reduce the counting overhead. When paging, the pagination ends when the number of returned records is less than PageSize.
        self.do_not_count = do_not_count
        # The offset starts from 0. If a non-negative value is passed, it takes precedence over Page. Omit this parameter when querying by page number.
        self.offset = offset
        # The page number starts from 1. When paging by page number, specify a positive PageSize and omit Offset. If neither the page number nor the offset is specified, the query starts from the first record.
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

class ListDerivedIndexRequestDerivedIndexFilterCriteria(DaraModel):
    def __init__(
        self,
        atomic_index_id: List[str] = None,
        biz_condition_id: List[str] = None,
        biz_owner_id: List[str] = None,
        compute_type: List[str] = None,
        creator: List[str] = None,
        granularity_id: List[str] = None,
        index_catalog: List[str] = None,
        period_type: List[str] = None,
        stat_period: List[str] = None,
        status_list: List[str] = None,
        summary_ids: List[str] = None,
        theme_domain_id: List[str] = None,
    ):
        # An array of strings representing the IDs of parent atomic metrics. You can obtain the IDs from the Id field of the objects returned by ListAtomicIndex. Example: ["223528"].
        self.atomic_index_id = atomic_index_id
        # An array of strings representing the IDs of directly associated business conditions. You can obtain the IDs from the Id field of the objects returned by ListBizCondition. This parameter does not expand the sub-conditions of combined conditions.
        self.biz_condition_id = biz_condition_id
        # An array of strings representing the user IDs of business owners. This is different from the owner specified by Creator.
        self.biz_owner_id = biz_owner_id
        # An array of strings representing the computing methods. Valid values: "1" for automatic coding, "2" for expert coding, "3" for external table registration, and "4" for derived metric specific. This parameter is used to filter existing records.
        self.compute_type = compute_type
        # An array of strings representing the user IDs of owners. The system actually matches the current owner. After the owner is changed, the owner may be different from the creator.
        self.creator = creator
        # An array of strings representing the IDs of statistical granularities. Example: ["223551"]. Specify the identifier of the granularity itself, not the dimension ID within the granularity.
        self.granularity_id = granularity_id
        # An array of strings representing the IDs of metric catalogs. Obtain the Id field from CatalogDTOS in the list result and convert it to a string.
        self.index_catalog = index_catalog
        # An array of strings representing the types of computing periods. Valid values: "1" for day, "2" for hour, and "3" for minute. For example, ["1"] indicates a daily period. Use StatPeriod to filter by statistical window.
        self.period_type = period_type
        # An array of strings representing the IDs of statistical periods. You can obtain the IDs from the StatPeriodId field returned by ListStatPeriods. Example: ["120023"]. Do not pass values like 1d directly.
        self.stat_period = stat_period
        # An array of strings representing the codes of development statuses. Valid values: "0" for draft, "1" for submitting, "2" for submitted, and "100" for developing. For example, ["0","100"] is used to find working versions to be submitted.
        self.status_list = status_list
        # An array of strings representing the IDs of aggregate tables. The current implementation may misread IndexCatalog. Passing this parameter alone may cause an error, so we recommend that you omit it. To filter by the aggregate table of a business unit, you can check the UnitSummaryId field in the results page by page.
        self.summary_ids = summary_ids
        # An array of strings representing the IDs of data domains. This corresponds to DataDomainId. You cannot use the business unit ID.
        self.theme_domain_id = theme_domain_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.atomic_index_id is not None:
            result['AtomicIndexId'] = self.atomic_index_id

        if self.biz_condition_id is not None:
            result['BizConditionId'] = self.biz_condition_id

        if self.biz_owner_id is not None:
            result['BizOwnerId'] = self.biz_owner_id

        if self.compute_type is not None:
            result['ComputeType'] = self.compute_type

        if self.creator is not None:
            result['Creator'] = self.creator

        if self.granularity_id is not None:
            result['GranularityId'] = self.granularity_id

        if self.index_catalog is not None:
            result['IndexCatalog'] = self.index_catalog

        if self.period_type is not None:
            result['PeriodType'] = self.period_type

        if self.stat_period is not None:
            result['StatPeriod'] = self.stat_period

        if self.status_list is not None:
            result['StatusList'] = self.status_list

        if self.summary_ids is not None:
            result['SummaryIds'] = self.summary_ids

        if self.theme_domain_id is not None:
            result['ThemeDomainId'] = self.theme_domain_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AtomicIndexId') is not None:
            self.atomic_index_id = m.get('AtomicIndexId')

        if m.get('BizConditionId') is not None:
            self.biz_condition_id = m.get('BizConditionId')

        if m.get('BizOwnerId') is not None:
            self.biz_owner_id = m.get('BizOwnerId')

        if m.get('ComputeType') is not None:
            self.compute_type = m.get('ComputeType')

        if m.get('Creator') is not None:
            self.creator = m.get('Creator')

        if m.get('GranularityId') is not None:
            self.granularity_id = m.get('GranularityId')

        if m.get('IndexCatalog') is not None:
            self.index_catalog = m.get('IndexCatalog')

        if m.get('PeriodType') is not None:
            self.period_type = m.get('PeriodType')

        if m.get('StatPeriod') is not None:
            self.stat_period = m.get('StatPeriod')

        if m.get('StatusList') is not None:
            self.status_list = m.get('StatusList')

        if m.get('SummaryIds') is not None:
            self.summary_ids = m.get('SummaryIds')

        if m.get('ThemeDomainId') is not None:
            self.theme_domain_id = m.get('ThemeDomainId')

        return self

