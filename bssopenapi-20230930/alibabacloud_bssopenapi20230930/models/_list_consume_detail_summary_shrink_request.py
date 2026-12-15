# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListConsumeDetailSummaryShrinkRequest(DaraModel):
    def __init__(
        self,
        common_filters_shrink: str = None,
        dimension_type: str = None,
        ec_id_account_ids_shrink: str = None,
        max_results: int = None,
        nbid: str = None,
        next_token: str = None,
        period_shrink: str = None,
    ):
        # The list of billing filter conditions. Each item specifies a field, a matching method, and candidate values. Multiple fields can be combined for filtering.
        self.common_filters_shrink = common_filters_shrink
        # The aggregation dimension. BILLING_ITEM aggregates by billing item, which is the default value. RESOURCE aggregates by resource. PRODUCT aggregates by product. ACCOUNT aggregates by account.
        self.dimension_type = dimension_type
        # The enterprises and their accounts to query. If omitted or an empty list is passed, the current account is queried.
        self.ec_id_account_ids_shrink = ec_id_account_ids_shrink
        # The maximum number of summary records to return per page. Specify a positive integer.
        self.max_results = max_results
        # The ID of the primary sales site. If omitted, the sales site to which the current user belongs is used.
        self.nbid = nbid
        # The pagination token. Omit this parameter for the first query. For subsequent queries, pass the NextToken returned in the previous response.
        self.next_token = next_token
        # The billing period and time granularity for the query. Specify a date range within the same billing month for daily queries, or a single billing month for monthly queries.
        # 
        # This parameter is required.
        self.period_shrink = period_shrink

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.common_filters_shrink is not None:
            result['CommonFilters'] = self.common_filters_shrink

        if self.dimension_type is not None:
            result['DimensionType'] = self.dimension_type

        if self.ec_id_account_ids_shrink is not None:
            result['EcIdAccountIds'] = self.ec_id_account_ids_shrink

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.nbid is not None:
            result['Nbid'] = self.nbid

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.period_shrink is not None:
            result['Period'] = self.period_shrink

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CommonFilters') is not None:
            self.common_filters_shrink = m.get('CommonFilters')

        if m.get('DimensionType') is not None:
            self.dimension_type = m.get('DimensionType')

        if m.get('EcIdAccountIds') is not None:
            self.ec_id_account_ids_shrink = m.get('EcIdAccountIds')

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('Nbid') is not None:
            self.nbid = m.get('Nbid')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('Period') is not None:
            self.period_shrink = m.get('Period')

        return self

