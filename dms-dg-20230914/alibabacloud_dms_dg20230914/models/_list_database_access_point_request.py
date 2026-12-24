# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListDatabaseAccessPointRequest(DaraModel):
    def __init__(
        self,
        db_instance_id: str = None,
        gateway_id: str = None,
        host: str = None,
        page_number: str = None,
        page_size: str = None,
        port: int = None,
        region_id: str = None,
        search_key: str = None,
        vpc_id: str = None,
    ):
        # The database instance ID.
        self.db_instance_id = db_instance_id
        # The gateway ID.
        self.gateway_id = gateway_id
        # The address used to access the database through the host where the gateway resides.
        self.host = host
        # The page number.
        self.page_number = page_number
        # The number of entries per page.
        self.page_size = page_size
        # The port used to access the database through the host where the gateway resides.
        self.port = port
        # The region ID.
        self.region_id = region_id
        # The search keyword.
        self.search_key = search_key
        # The ID of the VPC where the database access point is located.
        self.vpc_id = vpc_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.db_instance_id is not None:
            result['DbInstanceId'] = self.db_instance_id

        if self.gateway_id is not None:
            result['GatewayId'] = self.gateway_id

        if self.host is not None:
            result['Host'] = self.host

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.port is not None:
            result['Port'] = self.port

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.search_key is not None:
            result['SearchKey'] = self.search_key

        if self.vpc_id is not None:
            result['VpcId'] = self.vpc_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DbInstanceId') is not None:
            self.db_instance_id = m.get('DbInstanceId')

        if m.get('GatewayId') is not None:
            self.gateway_id = m.get('GatewayId')

        if m.get('Host') is not None:
            self.host = m.get('Host')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('Port') is not None:
            self.port = m.get('Port')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('SearchKey') is not None:
            self.search_key = m.get('SearchKey')

        if m.get('VpcId') is not None:
            self.vpc_id = m.get('VpcId')

        return self

