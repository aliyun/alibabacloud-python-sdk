# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_ehpcinstant20230701 import models as main_models
from darabonba.model import DaraModel

class ListVpcConnectionsResponseBody(DaraModel):
    def __init__(
        self,
        page_number: int = None,
        page_size: int = None,
        request_id: str = None,
        total_count: int = None,
        vpc_connections: List[main_models.ListVpcConnectionsResponseBodyVpcConnections] = None,
    ):
        # The current page number.
        self.page_number = page_number
        # The page size.
        self.page_size = page_size
        # Id of the request
        self.request_id = request_id
        # The total number of entries that meet the request conditions. This parameter is optional and is not returned by default.
        self.total_count = total_count
        # The array of network connections.
        self.vpc_connections = vpc_connections

    def validate(self):
        if self.vpc_connections:
            for v1 in self.vpc_connections:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        result['VpcConnections'] = []
        if self.vpc_connections is not None:
            for k1 in self.vpc_connections:
                result['VpcConnections'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        self.vpc_connections = []
        if m.get('VpcConnections') is not None:
            for k1 in m.get('VpcConnections'):
                temp_model = main_models.ListVpcConnectionsResponseBodyVpcConnections()
                self.vpc_connections.append(temp_model.from_map(k1))

        return self

class ListVpcConnectionsResponseBodyVpcConnections(DaraModel):
    def __init__(
        self,
        create_time: str = None,
        description: str = None,
        managed_vpc: main_models.ListVpcConnectionsResponseBodyVpcConnectionsManagedVpc = None,
        name: str = None,
        status: str = None,
        update_time: str = None,
        user_vpc: main_models.ListVpcConnectionsResponseBodyVpcConnectionsUserVpc = None,
        vpc_connection_id: str = None,
    ):
        # The creation time of the network connection.
        self.create_time = create_time
        # The description of the network connection.
        self.description = description
        # The VPC information on the managed side.
        self.managed_vpc = managed_vpc
        # The name of the network connection.
        self.name = name
        # The status of the network connection.
        self.status = status
        # The update time of the network connection.
        self.update_time = update_time
        # The VPC information on the user side.
        self.user_vpc = user_vpc
        # The ID of the network connection.
        self.vpc_connection_id = vpc_connection_id

    def validate(self):
        if self.managed_vpc:
            self.managed_vpc.validate()
        if self.user_vpc:
            self.user_vpc.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.create_time is not None:
            result['CreateTime'] = self.create_time

        if self.description is not None:
            result['Description'] = self.description

        if self.managed_vpc is not None:
            result['ManagedVpc'] = self.managed_vpc.to_map()

        if self.name is not None:
            result['Name'] = self.name

        if self.status is not None:
            result['Status'] = self.status

        if self.update_time is not None:
            result['UpdateTime'] = self.update_time

        if self.user_vpc is not None:
            result['UserVpc'] = self.user_vpc.to_map()

        if self.vpc_connection_id is not None:
            result['VpcConnectionId'] = self.vpc_connection_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CreateTime') is not None:
            self.create_time = m.get('CreateTime')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('ManagedVpc') is not None:
            temp_model = main_models.ListVpcConnectionsResponseBodyVpcConnectionsManagedVpc()
            self.managed_vpc = temp_model.from_map(m.get('ManagedVpc'))

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('UpdateTime') is not None:
            self.update_time = m.get('UpdateTime')

        if m.get('UserVpc') is not None:
            temp_model = main_models.ListVpcConnectionsResponseBodyVpcConnectionsUserVpc()
            self.user_vpc = temp_model.from_map(m.get('UserVpc'))

        if m.get('VpcConnectionId') is not None:
            self.vpc_connection_id = m.get('VpcConnectionId')

        return self

class ListVpcConnectionsResponseBodyVpcConnectionsUserVpc(DaraModel):
    def __init__(
        self,
        vpc_cidr: str = None,
        vpc_id: str = None,
    ):
        # The CIDR block of the user VPC.
        self.vpc_cidr = vpc_cidr
        # The ID of the user VPC.
        self.vpc_id = vpc_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.vpc_cidr is not None:
            result['VpcCidr'] = self.vpc_cidr

        if self.vpc_id is not None:
            result['VpcId'] = self.vpc_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('VpcCidr') is not None:
            self.vpc_cidr = m.get('VpcCidr')

        if m.get('VpcId') is not None:
            self.vpc_id = m.get('VpcId')

        return self

class ListVpcConnectionsResponseBodyVpcConnectionsManagedVpc(DaraModel):
    def __init__(
        self,
        vpc_cidr: str = None,
        vpc_id: str = None,
    ):
        # The CIDR block of the managed VPC.
        self.vpc_cidr = vpc_cidr
        # The ID of the managed VPC.
        self.vpc_id = vpc_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.vpc_cidr is not None:
            result['VpcCidr'] = self.vpc_cidr

        if self.vpc_id is not None:
            result['VpcId'] = self.vpc_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('VpcCidr') is not None:
            self.vpc_cidr = m.get('VpcCidr')

        if m.get('VpcId') is not None:
            self.vpc_id = m.get('VpcId')

        return self

