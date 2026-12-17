# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_pvtz20180101 import models as main_models
from darabonba.model import DaraModel

class DescribeInboundEndpointsResponseBody(DaraModel):
    def __init__(
        self,
        inbound_endpoints: main_models.DescribeInboundEndpointsResponseBodyInboundEndpoints = None,
        page_number: int = None,
        page_size: int = None,
        request_id: str = None,
        total_items: int = None,
        total_pages: int = None,
    ):
        self.inbound_endpoints = inbound_endpoints
        # The current page number.
        self.page_number = page_number
        # The page size.
        self.page_size = page_size
        # The request ID.
        self.request_id = request_id
        # The total number of items.
        self.total_items = total_items
        # The total number of pages.
        self.total_pages = total_pages

    def validate(self):
        if self.inbound_endpoints:
            self.inbound_endpoints.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.inbound_endpoints is not None:
            result['InboundEndpoints'] = self.inbound_endpoints.to_map()

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.total_items is not None:
            result['TotalItems'] = self.total_items

        if self.total_pages is not None:
            result['TotalPages'] = self.total_pages

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('InboundEndpoints') is not None:
            temp_model = main_models.DescribeInboundEndpointsResponseBodyInboundEndpoints()
            self.inbound_endpoints = temp_model.from_map(m.get('InboundEndpoints'))

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('TotalItems') is not None:
            self.total_items = m.get('TotalItems')

        if m.get('TotalPages') is not None:
            self.total_pages = m.get('TotalPages')

        return self

class DescribeInboundEndpointsResponseBodyInboundEndpoints(DaraModel):
    def __init__(
        self,
        inbound_endpoint: List[main_models.DescribeInboundEndpointsResponseBodyInboundEndpointsInboundEndpoint] = None,
    ):
        self.inbound_endpoint = inbound_endpoint

    def validate(self):
        if self.inbound_endpoint:
            for v1 in self.inbound_endpoint:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['InboundEndpoint'] = []
        if self.inbound_endpoint is not None:
            for k1 in self.inbound_endpoint:
                result['InboundEndpoint'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.inbound_endpoint = []
        if m.get('InboundEndpoint') is not None:
            for k1 in m.get('InboundEndpoint'):
                temp_model = main_models.DescribeInboundEndpointsResponseBodyInboundEndpointsInboundEndpoint()
                self.inbound_endpoint.append(temp_model.from_map(k1))

        return self

class DescribeInboundEndpointsResponseBodyInboundEndpointsInboundEndpoint(DaraModel):
    def __init__(
        self,
        create_time: str = None,
        create_timestamp: int = None,
        endpoint_type: str = None,
        id: str = None,
        ip_configs: main_models.DescribeInboundEndpointsResponseBodyInboundEndpointsInboundEndpointIpConfigs = None,
        name: str = None,
        security_group_id: str = None,
        spec_version: str = None,
        status: str = None,
        update_time: str = None,
        update_timestamp: int = None,
        vpc_id: str = None,
        vpc_name: str = None,
        vpc_region_id: str = None,
    ):
        self.create_time = create_time
        self.create_timestamp = create_timestamp
        self.endpoint_type = endpoint_type
        self.id = id
        self.ip_configs = ip_configs
        self.name = name
        self.security_group_id = security_group_id
        self.spec_version = spec_version
        self.status = status
        self.update_time = update_time
        self.update_timestamp = update_timestamp
        self.vpc_id = vpc_id
        self.vpc_name = vpc_name
        self.vpc_region_id = vpc_region_id

    def validate(self):
        if self.ip_configs:
            self.ip_configs.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.create_time is not None:
            result['CreateTime'] = self.create_time

        if self.create_timestamp is not None:
            result['CreateTimestamp'] = self.create_timestamp

        if self.endpoint_type is not None:
            result['EndpointType'] = self.endpoint_type

        if self.id is not None:
            result['Id'] = self.id

        if self.ip_configs is not None:
            result['IpConfigs'] = self.ip_configs.to_map()

        if self.name is not None:
            result['Name'] = self.name

        if self.security_group_id is not None:
            result['SecurityGroupId'] = self.security_group_id

        if self.spec_version is not None:
            result['SpecVersion'] = self.spec_version

        if self.status is not None:
            result['Status'] = self.status

        if self.update_time is not None:
            result['UpdateTime'] = self.update_time

        if self.update_timestamp is not None:
            result['UpdateTimestamp'] = self.update_timestamp

        if self.vpc_id is not None:
            result['VpcId'] = self.vpc_id

        if self.vpc_name is not None:
            result['VpcName'] = self.vpc_name

        if self.vpc_region_id is not None:
            result['VpcRegionId'] = self.vpc_region_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CreateTime') is not None:
            self.create_time = m.get('CreateTime')

        if m.get('CreateTimestamp') is not None:
            self.create_timestamp = m.get('CreateTimestamp')

        if m.get('EndpointType') is not None:
            self.endpoint_type = m.get('EndpointType')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('IpConfigs') is not None:
            temp_model = main_models.DescribeInboundEndpointsResponseBodyInboundEndpointsInboundEndpointIpConfigs()
            self.ip_configs = temp_model.from_map(m.get('IpConfigs'))

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('SecurityGroupId') is not None:
            self.security_group_id = m.get('SecurityGroupId')

        if m.get('SpecVersion') is not None:
            self.spec_version = m.get('SpecVersion')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('UpdateTime') is not None:
            self.update_time = m.get('UpdateTime')

        if m.get('UpdateTimestamp') is not None:
            self.update_timestamp = m.get('UpdateTimestamp')

        if m.get('VpcId') is not None:
            self.vpc_id = m.get('VpcId')

        if m.get('VpcName') is not None:
            self.vpc_name = m.get('VpcName')

        if m.get('VpcRegionId') is not None:
            self.vpc_region_id = m.get('VpcRegionId')

        return self

class DescribeInboundEndpointsResponseBodyInboundEndpointsInboundEndpointIpConfigs(DaraModel):
    def __init__(
        self,
        ip_config: List[main_models.DescribeInboundEndpointsResponseBodyInboundEndpointsInboundEndpointIpConfigsIpConfig] = None,
    ):
        self.ip_config = ip_config

    def validate(self):
        if self.ip_config:
            for v1 in self.ip_config:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['IpConfig'] = []
        if self.ip_config is not None:
            for k1 in self.ip_config:
                result['IpConfig'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.ip_config = []
        if m.get('IpConfig') is not None:
            for k1 in m.get('IpConfig'):
                temp_model = main_models.DescribeInboundEndpointsResponseBodyInboundEndpointsInboundEndpointIpConfigsIpConfig()
                self.ip_config.append(temp_model.from_map(k1))

        return self

class DescribeInboundEndpointsResponseBodyInboundEndpointsInboundEndpointIpConfigsIpConfig(DaraModel):
    def __init__(
        self,
        az_id: str = None,
        cidr_block: str = None,
        ip: str = None,
        v_switch_id: str = None,
    ):
        self.az_id = az_id
        self.cidr_block = cidr_block
        self.ip = ip
        self.v_switch_id = v_switch_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.az_id is not None:
            result['AzId'] = self.az_id

        if self.cidr_block is not None:
            result['CidrBlock'] = self.cidr_block

        if self.ip is not None:
            result['Ip'] = self.ip

        if self.v_switch_id is not None:
            result['VSwitchId'] = self.v_switch_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AzId') is not None:
            self.az_id = m.get('AzId')

        if m.get('CidrBlock') is not None:
            self.cidr_block = m.get('CidrBlock')

        if m.get('Ip') is not None:
            self.ip = m.get('Ip')

        if m.get('VSwitchId') is not None:
            self.v_switch_id = m.get('VSwitchId')

        return self

