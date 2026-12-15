# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_bssopenapi20230930 import models as main_models
from darabonba.model import DaraModel

class ListConsumeDetailSummaryRequest(DaraModel):
    def __init__(
        self,
        common_filters: List[main_models.ListConsumeDetailSummaryRequestCommonFilters] = None,
        dimension_type: str = None,
        ec_id_account_ids: List[main_models.ListConsumeDetailSummaryRequestEcIdAccountIds] = None,
        max_results: int = None,
        nbid: str = None,
        next_token: str = None,
        period: main_models.ListConsumeDetailSummaryRequestPeriod = None,
    ):
        # The list of billing filter conditions. Each item specifies a field, a matching method, and candidate values. Multiple fields can be combined for filtering.
        self.common_filters = common_filters
        # The aggregation dimension. BILLING_ITEM aggregates by billing item, which is the default value. RESOURCE aggregates by resource. PRODUCT aggregates by product. ACCOUNT aggregates by account.
        self.dimension_type = dimension_type
        # The enterprises and their accounts to query. If omitted or an empty list is passed, the current account is queried.
        self.ec_id_account_ids = ec_id_account_ids
        # The maximum number of summary records to return per page. Specify a positive integer.
        self.max_results = max_results
        # The ID of the primary sales site. If omitted, the sales site to which the current user belongs is used.
        self.nbid = nbid
        # The pagination token. Omit this parameter for the first query. For subsequent queries, pass the NextToken returned in the previous response.
        self.next_token = next_token
        # The billing period and time granularity for the query. Specify a date range within the same billing month for daily queries, or a single billing month for monthly queries.
        # 
        # This parameter is required.
        self.period = period

    def validate(self):
        if self.common_filters:
            for v1 in self.common_filters:
                 if v1:
                    v1.validate()
        if self.ec_id_account_ids:
            for v1 in self.ec_id_account_ids:
                 if v1:
                    v1.validate()
        if self.period:
            self.period.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['CommonFilters'] = []
        if self.common_filters is not None:
            for k1 in self.common_filters:
                result['CommonFilters'].append(k1.to_map() if k1 else None)

        if self.dimension_type is not None:
            result['DimensionType'] = self.dimension_type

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

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.common_filters = []
        if m.get('CommonFilters') is not None:
            for k1 in m.get('CommonFilters'):
                temp_model = main_models.ListConsumeDetailSummaryRequestCommonFilters()
                self.common_filters.append(temp_model.from_map(k1))

        if m.get('DimensionType') is not None:
            self.dimension_type = m.get('DimensionType')

        self.ec_id_account_ids = []
        if m.get('EcIdAccountIds') is not None:
            for k1 in m.get('EcIdAccountIds'):
                temp_model = main_models.ListConsumeDetailSummaryRequestEcIdAccountIds()
                self.ec_id_account_ids.append(temp_model.from_map(k1))

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('Nbid') is not None:
            self.nbid = m.get('Nbid')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('Period') is not None:
            temp_model = main_models.ListConsumeDetailSummaryRequestPeriod()
            self.period = temp_model.from_map(m.get('Period'))

        return self

class ListConsumeDetailSummaryRequestPeriod(DaraModel):
    def __init__(
        self,
        end_time: str = None,
        granularity: str = None,
        start_time: str = None,
    ):
        # Required for daily aggregation. Specify the end date in YYYY-MM-DD format. The end date can be the same as the start date, must be within the same billing month, and must not be earlier than the start date. Optional for monthly aggregation. If specified, it must be the same as StartTime.
        self.end_time = end_time
        # Required. DAILY indicates daily aggregation, and MONTHLY indicates monthly aggregation.
        self.granularity = granularity
        # Required. Specify the start date in YYYY-MM-DD format for daily aggregation, or the billing month in YYYY-MM format for monthly aggregation.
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

class ListConsumeDetailSummaryRequestEcIdAccountIds(DaraModel):
    def __init__(
        self,
        account_ids: List[int] = None,
        ec_id: str = None,
    ):
        # The list of account IDs to query under the enterprise. If left empty, all accounts that you have permission to query under the enterprise are selected.
        self.account_ids = account_ids
        # The ID of the enterprise entity to query. Use this parameter together with AccountIds in the same item.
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

class ListConsumeDetailSummaryRequestCommonFilters(DaraModel):
    def __init__(
        self,
        filter_field: str = None,
        operation: str = None,
        values: List[str] = None,
    ):
        # The name of the filter field. For example, use ProductCode to filter cloud products and CommodityCode to filter commodities. For available fields and operations, refer to the supplementary description of request parameters.
        self.filter_field = filter_field
        # The matching method. The operator is case-insensitive. IN indicates including any candidate value, which is the default value. NOT indicates excluding candidate values. PREFIX indicates matching a specified prefix. For the operations supported by each field, refer to the supplementary description of request parameters.
        self.operation = operation
        # The candidate values for the field. The elements are strings. For example, pass the product code when filtering by cloud product.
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

