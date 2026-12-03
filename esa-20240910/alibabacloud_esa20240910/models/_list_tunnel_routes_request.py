# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListTunnelRoutesRequest(DaraModel):
    def __init__(
        self,
        page_number: int = None,
        page_size: int = None,
        region: str = None,
        sort_by: str = None,
        sort_order: str = None,
        status: str = None,
        type: str = None,
        vpc_tunnel_id: int = None,
    ):
        # The page number, starting from 1.
        self.page_number = page_number
        # The number of entries per page. Default value: 20. Maximum value: 100.
        self.page_size = page_size
        # The region where the cloud resource resides.
        self.region = region
        # The field by which to sort the results. Valid values: CreateTime (creation time) and UpdateTime (update time). If you leave this parameter empty, the results are sorted by route ID. If the time values are the same, the results are sorted by route ID in the same direction.
        self.sort_by = sort_by
        # The sort order. Valid values: asc (ascending) and desc (descending). Default value: desc. This parameter also applies to queries for a single tunnel and all routes under the account.
        self.sort_order = sort_order
        # The status of the tunnel route.
        self.status = status
        # The type of the cloud resource.
        self.type = type
        # The ID of the VPC tunnel. If you leave this parameter empty, the routes of all tunnels under the current account are queried.
        self.vpc_tunnel_id = vpc_tunnel_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.region is not None:
            result['Region'] = self.region

        if self.sort_by is not None:
            result['SortBy'] = self.sort_by

        if self.sort_order is not None:
            result['SortOrder'] = self.sort_order

        if self.status is not None:
            result['Status'] = self.status

        if self.type is not None:
            result['Type'] = self.type

        if self.vpc_tunnel_id is not None:
            result['VpcTunnelId'] = self.vpc_tunnel_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('Region') is not None:
            self.region = m.get('Region')

        if m.get('SortBy') is not None:
            self.sort_by = m.get('SortBy')

        if m.get('SortOrder') is not None:
            self.sort_order = m.get('SortOrder')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        if m.get('VpcTunnelId') is not None:
            self.vpc_tunnel_id = m.get('VpcTunnelId')

        return self

