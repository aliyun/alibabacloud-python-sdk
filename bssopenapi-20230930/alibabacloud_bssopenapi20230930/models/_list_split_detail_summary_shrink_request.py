# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListSplitDetailSummaryShrinkRequest(DaraModel):
    def __init__(
        self,
        common_filters_shrink: str = None,
        cost_categories_filters_shrink: str = None,
        ec_id_account_ids_shrink: str = None,
        max_results: int = None,
        nbid: str = None,
        next_token: str = None,
        period_shrink: str = None,
        tag_filters_shrink: str = None,
    ):
        # The list of common filter conditions. Each item specifies the filter field, matching operation, and values through FilterField, Operation, and Values. For supported combinations, refer to the supplementary description of request parameters below.
        self.common_filters_shrink = common_filters_shrink
        # Filters results by cost category. Each condition specifies a cost category name and the category values to match.
        self.cost_categories_filters_shrink = cost_categories_filters_shrink
        # The list of enterprises and accounts. If this parameter is empty, the current account is queried.
        self.ec_id_account_ids_shrink = ec_id_account_ids_shrink
        # The maximum number of split bill summary records returned per page.
        self.max_results = max_results
        # The ID of the primary sales site. If this parameter is empty, the ID of the sales site to which the current user belongs is used by default.
        self.nbid = nbid
        # The pagination cursor. Omit this parameter for the first query. To query the next page, pass the NextToken returned from the previous page as is, and keep the billing cycle and filter conditions consistent.
        self.next_token = next_token
        # The billing cycle and time granularity for the query. For daily queries, specify a date range within the same billing month. For monthly queries, specify a single billing month.
        # 
        # This parameter is required.
        self.period_shrink = period_shrink
        # Filters results by custom tags on cloud resources. Each condition specifies a tag key and the values to match.
        self.tag_filters_shrink = tag_filters_shrink

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.common_filters_shrink is not None:
            result['CommonFilters'] = self.common_filters_shrink

        if self.cost_categories_filters_shrink is not None:
            result['CostCategoriesFilters'] = self.cost_categories_filters_shrink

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

        if self.tag_filters_shrink is not None:
            result['TagFilters'] = self.tag_filters_shrink

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CommonFilters') is not None:
            self.common_filters_shrink = m.get('CommonFilters')

        if m.get('CostCategoriesFilters') is not None:
            self.cost_categories_filters_shrink = m.get('CostCategoriesFilters')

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

        if m.get('TagFilters') is not None:
            self.tag_filters_shrink = m.get('TagFilters')

        return self

