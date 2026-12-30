# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeVpcForIntranetSyntheticRequest(DaraModel):
    def __init__(
        self,
        max_results: int = None,
        next_token: str = None,
        page_number: int = None,
        page_size: int = None,
        query_all: bool = None,
        region: str = None,
        vpc_id: str = None,
    ):
        # The maximum number of data records to return in this request.
        self.max_results = max_results
        # The optional string query parameter for pagination. The example value demonstrates the string format only and cannot be used directly for pagination. To query VPCs by page, omit this parameter and use pageNumber and pageSize to specify the page number and page size.
        self.next_token = next_token
        # The page number to query. This parameter takes effect only when queryAll is set to false. Default value: 1.
        self.page_number = page_number
        # The maximum number of VPCs to return per page. This parameter takes effect only when queryAll is set to false. Valid values: 1 to 50. Default value: 10.
        self.page_size = page_size
        # Specifies whether to merge the query results of all pages. Valid values:
        # - true: Merges the results of all pages.
        # - false: Queries results by page.
        # Default value: false.
        self.query_all = query_all
        # The ID of the region where the VPCs to query are located.
        self.region = region
        # The ID of the virtual private cloud (VPC) to query. This parameter is used to filter results by VPC.
        self.vpc_id = vpc_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        if self.page_number is not None:
            result['pageNumber'] = self.page_number

        if self.page_size is not None:
            result['pageSize'] = self.page_size

        if self.query_all is not None:
            result['queryAll'] = self.query_all

        if self.region is not None:
            result['region'] = self.region

        if self.vpc_id is not None:
            result['vpcId'] = self.vpc_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        if m.get('pageNumber') is not None:
            self.page_number = m.get('pageNumber')

        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')

        if m.get('queryAll') is not None:
            self.query_all = m.get('queryAll')

        if m.get('region') is not None:
            self.region = m.get('region')

        if m.get('vpcId') is not None:
            self.vpc_id = m.get('vpcId')

        return self

