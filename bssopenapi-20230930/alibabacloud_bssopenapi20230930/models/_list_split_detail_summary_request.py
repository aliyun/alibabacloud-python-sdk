# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_bssopenapi20230930 import models as main_models
from darabonba.model import DaraModel

class ListSplitDetailSummaryRequest(DaraModel):
    def __init__(
        self,
        common_filters: List[main_models.ListSplitDetailSummaryRequestCommonFilters] = None,
        cost_categories_filters: List[main_models.ListSplitDetailSummaryRequestCostCategoriesFilters] = None,
        ec_id_account_ids: List[main_models.ListSplitDetailSummaryRequestEcIdAccountIds] = None,
        max_results: int = None,
        nbid: str = None,
        next_token: str = None,
        period: main_models.ListSplitDetailSummaryRequestPeriod = None,
        tag_filters: List[main_models.ListSplitDetailSummaryRequestTagFilters] = None,
    ):
        # The list of common filter conditions. Each item specifies the filter field, matching operation, and values through FilterField, Operation, and Values. For supported combinations, refer to the supplementary description of request parameters below.
        self.common_filters = common_filters
        # Filters results by cost category. Each condition specifies a cost category name and the category values to match.
        self.cost_categories_filters = cost_categories_filters
        # The list of enterprises and accounts. If this parameter is empty, the current account is queried.
        self.ec_id_account_ids = ec_id_account_ids
        # The maximum number of split bill summary records returned per page.
        self.max_results = max_results
        # The ID of the primary sales site. If this parameter is empty, the ID of the sales site to which the current user belongs is used by default.
        self.nbid = nbid
        # The pagination cursor. Omit this parameter for the first query. To query the next page, pass the NextToken returned from the previous page as is, and keep the billing cycle and filter conditions consistent.
        self.next_token = next_token
        # The billing cycle and time granularity for the query. For daily queries, specify a date range within the same billing month. For monthly queries, specify a single billing month.
        # 
        # This parameter is required.
        self.period = period
        # Filters results by custom tags on cloud resources. Each condition specifies a tag key and the values to match.
        self.tag_filters = tag_filters

    def validate(self):
        if self.common_filters:
            for v1 in self.common_filters:
                 if v1:
                    v1.validate()
        if self.cost_categories_filters:
            for v1 in self.cost_categories_filters:
                 if v1:
                    v1.validate()
        if self.ec_id_account_ids:
            for v1 in self.ec_id_account_ids:
                 if v1:
                    v1.validate()
        if self.period:
            self.period.validate()
        if self.tag_filters:
            for v1 in self.tag_filters:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['CommonFilters'] = []
        if self.common_filters is not None:
            for k1 in self.common_filters:
                result['CommonFilters'].append(k1.to_map() if k1 else None)

        result['CostCategoriesFilters'] = []
        if self.cost_categories_filters is not None:
            for k1 in self.cost_categories_filters:
                result['CostCategoriesFilters'].append(k1.to_map() if k1 else None)

        result['EcIdAccountIds'] = []
        if self.ec_id_account_ids is not None:
            for k1 in self.ec_id_account_ids:
                result['EcIdAccountIds'].append(k1.to_map() if k1 else None)

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.nbid is not None:
            result['Nbid'] = self.nbid

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.period is not None:
            result['Period'] = self.period.to_map()

        result['TagFilters'] = []
        if self.tag_filters is not None:
            for k1 in self.tag_filters:
                result['TagFilters'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.common_filters = []
        if m.get('CommonFilters') is not None:
            for k1 in m.get('CommonFilters'):
                temp_model = main_models.ListSplitDetailSummaryRequestCommonFilters()
                self.common_filters.append(temp_model.from_map(k1))

        self.cost_categories_filters = []
        if m.get('CostCategoriesFilters') is not None:
            for k1 in m.get('CostCategoriesFilters'):
                temp_model = main_models.ListSplitDetailSummaryRequestCostCategoriesFilters()
                self.cost_categories_filters.append(temp_model.from_map(k1))

        self.ec_id_account_ids = []
        if m.get('EcIdAccountIds') is not None:
            for k1 in m.get('EcIdAccountIds'):
                temp_model = main_models.ListSplitDetailSummaryRequestEcIdAccountIds()
                self.ec_id_account_ids.append(temp_model.from_map(k1))

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('Nbid') is not None:
            self.nbid = m.get('Nbid')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('Period') is not None:
            temp_model = main_models.ListSplitDetailSummaryRequestPeriod()
            self.period = temp_model.from_map(m.get('Period'))

        self.tag_filters = []
        if m.get('TagFilters') is not None:
            for k1 in m.get('TagFilters'):
                temp_model = main_models.ListSplitDetailSummaryRequestTagFilters()
                self.tag_filters.append(temp_model.from_map(k1))

        return self

class ListSplitDetailSummaryRequestTagFilters(DaraModel):
    def __init__(
        self,
        tag_key: str = None,
        tag_values: List[str] = None,
    ):
        # The resource tag key used for filtering.
        # 
        # This parameter is required.
        self.tag_key = tag_key
        # The list of tag values to match. If this parameter is omitted or an empty array is passed, resources are filtered by the TagKey, matching all resources that have this tag key.
        self.tag_values = tag_values

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.tag_key is not None:
            result['TagKey'] = self.tag_key

        if self.tag_values is not None:
            result['TagValues'] = self.tag_values

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('TagKey') is not None:
            self.tag_key = m.get('TagKey')

        if m.get('TagValues') is not None:
            self.tag_values = m.get('TagValues')

        return self

class ListSplitDetailSummaryRequestPeriod(DaraModel):
    def __init__(
        self,
        end_time: str = None,
        granularity: str = None,
        start_time: str = None,
    ):
        # Required for daily aggregation. Specify the end date in the YYYY-MM-DD format. The end date can be the same as the start date, but it must fall within the same billing month and cannot be earlier than the start date. For monthly aggregation, this parameter is optional. If specified, it must be the same as StartTime.
        self.end_time = end_time
        # The aggregation granularity. DAILY aggregates data by billing date. MONTHLY aggregates data by billing month.
        self.granularity = granularity
        # Required. For daily aggregation, specify the start date in the YYYY-MM-DD format. For monthly aggregation, specify the billing month in the YYYY-MM format.
        self.start_time = start_time

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.end_time is not None:
            result['EndTime'] = self.end_time

        if self.granularity is not None:
            result['Granularity'] = self.granularity

        if self.start_time is not None:
            result['StartTime'] = self.start_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EndTime') is not None:
            self.end_time = m.get('EndTime')

        if m.get('Granularity') is not None:
            self.granularity = m.get('Granularity')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        return self

class ListSplitDetailSummaryRequestEcIdAccountIds(DaraModel):
    def __init__(
        self,
        account_ids: List[int] = None,
        ec_id: str = None,
    ):
        # The list of account IDs to access. If this parameter is empty, all accounts under the current entity ID are selected.
        self.account_ids = account_ids
        # The ID of the enterprise entity.
        self.ec_id = ec_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.account_ids is not None:
            result['AccountIds'] = self.account_ids

        if self.ec_id is not None:
            result['EcId'] = self.ec_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccountIds') is not None:
            self.account_ids = m.get('AccountIds')

        if m.get('EcId') is not None:
            self.ec_id = m.get('EcId')

        return self

class ListSplitDetailSummaryRequestCostCategoriesFilters(DaraModel):
    def __init__(
        self,
        cost_categories_key: str = None,
        cost_categories_values: List[str] = None,
    ):
        # The cost category name used for filtering.
        # 
        # This parameter is required.
        self.cost_categories_key = cost_categories_key
        # The list of cost category values to match. If this parameter is omitted or an empty array is passed, records are filtered by the CostCategoriesKey, matching all records that have this cost category.
        self.cost_categories_values = cost_categories_values

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cost_categories_key is not None:
            result['CostCategoriesKey'] = self.cost_categories_key

        if self.cost_categories_values is not None:
            result['CostCategoriesValues'] = self.cost_categories_values

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CostCategoriesKey') is not None:
            self.cost_categories_key = m.get('CostCategoriesKey')

        if m.get('CostCategoriesValues') is not None:
            self.cost_categories_values = m.get('CostCategoriesValues')

        return self

class ListSplitDetailSummaryRequestCommonFilters(DaraModel):
    def __init__(
        self,
        filter_field: str = None,
        operation: str = None,
        values: List[str] = None,
    ):
        # The name of the field used for filtering. For example, ProductCode represents the product code, and FinanceUnitId represents the financial unit ID.
        self.filter_field = filter_field
        # The matching operation. IN matches the given values. NOT excludes the given values. PREFIX matches by literal prefix. If omitted, IN is used. For the operations supported by each field, refer to the description below.
        self.operation = operation
        # The list of string values to match with the FilterField. For example, to query Elastic Compute Service (ECS) by ProductCode, pass `["ecs"]`.
        self.values = values

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.filter_field is not None:
            result['FilterField'] = self.filter_field

        if self.operation is not None:
            result['Operation'] = self.operation

        if self.values is not None:
            result['Values'] = self.values

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('FilterField') is not None:
            self.filter_field = m.get('FilterField')

        if m.get('Operation') is not None:
            self.operation = m.get('Operation')

        if m.get('Values') is not None:
            self.values = m.get('Values')

        return self

