# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListAppInstancesShrinkRequest(DaraModel):
    def __init__(
        self,
        application_type: str = None,
        biz_id: str = None,
        biz_ids_shrink: str = None,
        domain: str = None,
        end_time_begin: str = None,
        end_time_end: str = None,
        extend: str = None,
        max_results: int = None,
        next_token: str = None,
        order_column: str = None,
        order_type: str = None,
        page_num: int = None,
        page_size: int = None,
        query: str = None,
        query_mode: str = None,
        status_list_shrink: str = None,
    ):
        # The application type. Valid values: PC_WebSite for web applications and Mini_Program for mini programs. If this parameter is not specified or is left empty, no filtering by type is performed. Historical missing, NULL, or empty types are treated as PC_WebSite.
        self.application_type = application_type
        # The business ID.
        self.biz_id = biz_id
        # The list of business IDs for the application instances.
        self.biz_ids_shrink = biz_ids_shrink
        # The attached domain name. Used only in the CONTENT_CREATION pattern. This parameter requires an exact match for the fully attached domain name, and is mutually exclusive with Query. It does not include the protocol, port, or path.
        self.domain = domain
        # The expiration start time.
        self.end_time_begin = end_time_begin
        # The expiration end time.
        self.end_time_end = end_time_end
        # The extended information.
        self.extend = extend
        # The number of results per query. Valid values: 10 to 100. Default value: 20.
        self.max_results = max_results
        # The token used to start the next query. This parameter is empty if no subsequent query is required.
        self.next_token = next_token
        # The sort field.
        self.order_column = order_column
        # The sort order. Valid values: ASC and DESC.
        self.order_type = order_type
        # The page number. Default value: 1.
        self.page_num = page_num
        # The page size. Default value: 10.
        self.page_size = page_size
        # The query parameter. In CONTENT_CREATION mode, this parameter matches the application name or keywords of valid bound domain names, and is mutually exclusive with Domain.
        self.query = query
        # The query mode. CONTENT_CREATION is used for SEO and content creation site selection. BRAND_KNOWLEDGE is used for brand knowledge base site selection and returns the preferred public domain name and its type. Both modes are lightweight queries that only query published sites and do not load aggregated information such as profiles, services, and AI staff.
        self.query_mode = query_mode
        # The status range.
        self.status_list_shrink = status_list_shrink

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.application_type is not None:
            result['ApplicationType'] = self.application_type

        if self.biz_id is not None:
            result['BizId'] = self.biz_id

        if self.biz_ids_shrink is not None:
            result['BizIds'] = self.biz_ids_shrink

        if self.domain is not None:
            result['Domain'] = self.domain

        if self.end_time_begin is not None:
            result['EndTimeBegin'] = self.end_time_begin

        if self.end_time_end is not None:
            result['EndTimeEnd'] = self.end_time_end

        if self.extend is not None:
            result['Extend'] = self.extend

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.order_column is not None:
            result['OrderColumn'] = self.order_column

        if self.order_type is not None:
            result['OrderType'] = self.order_type

        if self.page_num is not None:
            result['PageNum'] = self.page_num

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.query is not None:
            result['Query'] = self.query

        if self.query_mode is not None:
            result['QueryMode'] = self.query_mode

        if self.status_list_shrink is not None:
            result['StatusList'] = self.status_list_shrink

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ApplicationType') is not None:
            self.application_type = m.get('ApplicationType')

        if m.get('BizId') is not None:
            self.biz_id = m.get('BizId')

        if m.get('BizIds') is not None:
            self.biz_ids_shrink = m.get('BizIds')

        if m.get('Domain') is not None:
            self.domain = m.get('Domain')

        if m.get('EndTimeBegin') is not None:
            self.end_time_begin = m.get('EndTimeBegin')

        if m.get('EndTimeEnd') is not None:
            self.end_time_end = m.get('EndTimeEnd')

        if m.get('Extend') is not None:
            self.extend = m.get('Extend')

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('OrderColumn') is not None:
            self.order_column = m.get('OrderColumn')

        if m.get('OrderType') is not None:
            self.order_type = m.get('OrderType')

        if m.get('PageNum') is not None:
            self.page_num = m.get('PageNum')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('Query') is not None:
            self.query = m.get('Query')

        if m.get('QueryMode') is not None:
            self.query_mode = m.get('QueryMode')

        if m.get('StatusList') is not None:
            self.status_list_shrink = m.get('StatusList')

        return self

