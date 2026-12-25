# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_sgw20180511 import models as main_models
from darabonba.model import DaraModel

class DescribeGatewaysResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        gateways: main_models.DescribeGatewaysResponseBodyGateways = None,
        message: str = None,
        page_number: int = None,
        page_size: int = None,
        request_id: str = None,
        success: bool = None,
        total_count: int = None,
    ):
        # The HTTP status code. A status code of 200 indicates that the request was successful.
        self.code = code
        self.gateways = gateways
        # The description of the request result.
        self.message = message
        # The page number of the gateway list.
        self.page_number = page_number
        # The number of entries returned per page.
        self.page_size = page_size
        # The request ID.
        self.request_id = request_id
        # Indicates whether the request was successful.
        self.success = success
        # The total number of gateways in the specified gateway cluster.
        self.total_count = total_count

    def validate(self):
        if self.gateways:
            self.gateways.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        if self.gateways is not None:
            result['Gateways'] = self.gateways.to_map()

        if self.message is not None:
            result['Message'] = self.message

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Gateways') is not None:
            temp_model = main_models.DescribeGatewaysResponseBodyGateways()
            self.gateways = temp_model.from_map(m.get('Gateways'))

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class DescribeGatewaysResponseBodyGateways(DaraModel):
    def __init__(
        self,
        gateway: List[main_models.DescribeGatewaysResponseBodyGatewaysGateway] = None,
    ):
        self.gateway = gateway

    def validate(self):
        if self.gateway:
            for v1 in self.gateway:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Gateway'] = []
        if self.gateway is not None:
            for k1 in self.gateway:
                result['Gateway'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.gateway = []
        if m.get('Gateway') is not None:
            for k1 in m.get('Gateway'):
                temp_model = main_models.DescribeGatewaysResponseBodyGatewaysGateway()
                self.gateway.append(temp_model.from_map(k1))

        return self

class DescribeGatewaysResponseBodyGatewaysGateway(DaraModel):
    def __init__(
        self,
        activated_time: int = None,
        buy_url: str = None,
        capacity: int = None,
        category: str = None,
        common_buy_instance_id: str = None,
        created_time: int = None,
        data_load_interval: int = None,
        data_load_type: str = None,
        description: str = None,
        ecs_instance_id: str = None,
        elastic_gateway: bool = None,
        elastic_nodes: main_models.DescribeGatewaysResponseBodyGatewaysGatewayElasticNodes = None,
        expire_status: int = None,
        expired_time: int = None,
        gateway_class: str = None,
        gateway_id: str = None,
        gateway_region_id: str = None,
        gateway_type: str = None,
        gateway_version: str = None,
        high_availability: bool = None,
        inner_ip: str = None,
        inner_ipv_6ip: str = None,
        ip: str = None,
        is_post_paid: bool = None,
        is_release_after_expiration: bool = None,
        last_error_key: str = None,
        location: str = None,
        max_throughput: int = None,
        name: str = None,
        public_network_bandwidth: int = None,
        renew_url: str = None,
        secondary_vswitch_id: str = None,
        status: str = None,
        storage_bundle_id: str = None,
        task_id: str = None,
        type: str = None,
        untrusted_env_instance_type: str = None,
        v_switch_id: str = None,
        vpc_id: str = None,
    ):
        self.activated_time = activated_time
        self.buy_url = buy_url
        self.capacity = capacity
        self.category = category
        self.common_buy_instance_id = common_buy_instance_id
        self.created_time = created_time
        self.data_load_interval = data_load_interval
        self.data_load_type = data_load_type
        self.description = description
        self.ecs_instance_id = ecs_instance_id
        self.elastic_gateway = elastic_gateway
        self.elastic_nodes = elastic_nodes
        self.expire_status = expire_status
        self.expired_time = expired_time
        self.gateway_class = gateway_class
        self.gateway_id = gateway_id
        self.gateway_region_id = gateway_region_id
        self.gateway_type = gateway_type
        self.gateway_version = gateway_version
        self.high_availability = high_availability
        self.inner_ip = inner_ip
        self.inner_ipv_6ip = inner_ipv_6ip
        self.ip = ip
        self.is_post_paid = is_post_paid
        self.is_release_after_expiration = is_release_after_expiration
        self.last_error_key = last_error_key
        self.location = location
        self.max_throughput = max_throughput
        self.name = name
        self.public_network_bandwidth = public_network_bandwidth
        self.renew_url = renew_url
        self.secondary_vswitch_id = secondary_vswitch_id
        self.status = status
        self.storage_bundle_id = storage_bundle_id
        self.task_id = task_id
        self.type = type
        self.untrusted_env_instance_type = untrusted_env_instance_type
        self.v_switch_id = v_switch_id
        self.vpc_id = vpc_id

    def validate(self):
        if self.elastic_nodes:
            self.elastic_nodes.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.activated_time is not None:
            result['ActivatedTime'] = self.activated_time

        if self.buy_url is not None:
            result['BuyURL'] = self.buy_url

        if self.capacity is not None:
            result['Capacity'] = self.capacity

        if self.category is not None:
            result['Category'] = self.category

        if self.common_buy_instance_id is not None:
            result['CommonBuyInstanceId'] = self.common_buy_instance_id

        if self.created_time is not None:
            result['CreatedTime'] = self.created_time

        if self.data_load_interval is not None:
            result['DataLoadInterval'] = self.data_load_interval

        if self.data_load_type is not None:
            result['DataLoadType'] = self.data_load_type

        if self.description is not None:
            result['Description'] = self.description

        if self.ecs_instance_id is not None:
            result['EcsInstanceId'] = self.ecs_instance_id

        if self.elastic_gateway is not None:
            result['ElasticGateway'] = self.elastic_gateway

        if self.elastic_nodes is not None:
            result['ElasticNodes'] = self.elastic_nodes.to_map()

        if self.expire_status is not None:
            result['ExpireStatus'] = self.expire_status

        if self.expired_time is not None:
            result['ExpiredTime'] = self.expired_time

        if self.gateway_class is not None:
            result['GatewayClass'] = self.gateway_class

        if self.gateway_id is not None:
            result['GatewayId'] = self.gateway_id

        if self.gateway_region_id is not None:
            result['GatewayRegionId'] = self.gateway_region_id

        if self.gateway_type is not None:
            result['GatewayType'] = self.gateway_type

        if self.gateway_version is not None:
            result['GatewayVersion'] = self.gateway_version

        if self.high_availability is not None:
            result['HighAvailability'] = self.high_availability

        if self.inner_ip is not None:
            result['InnerIp'] = self.inner_ip

        if self.inner_ipv_6ip is not None:
            result['InnerIpv6Ip'] = self.inner_ipv_6ip

        if self.ip is not None:
            result['Ip'] = self.ip

        if self.is_post_paid is not None:
            result['IsPostPaid'] = self.is_post_paid

        if self.is_release_after_expiration is not None:
            result['IsReleaseAfterExpiration'] = self.is_release_after_expiration

        if self.last_error_key is not None:
            result['LastErrorKey'] = self.last_error_key

        if self.location is not None:
            result['Location'] = self.location

        if self.max_throughput is not None:
            result['MaxThroughput'] = self.max_throughput

        if self.name is not None:
            result['Name'] = self.name

        if self.public_network_bandwidth is not None:
            result['PublicNetworkBandwidth'] = self.public_network_bandwidth

        if self.renew_url is not None:
            result['RenewURL'] = self.renew_url

        if self.secondary_vswitch_id is not None:
            result['SecondaryVSwitchId'] = self.secondary_vswitch_id

        if self.status is not None:
            result['Status'] = self.status

        if self.storage_bundle_id is not None:
            result['StorageBundleId'] = self.storage_bundle_id

        if self.task_id is not None:
            result['TaskId'] = self.task_id

        if self.type is not None:
            result['Type'] = self.type

        if self.untrusted_env_instance_type is not None:
            result['UntrustedEnvInstanceType'] = self.untrusted_env_instance_type

        if self.v_switch_id is not None:
            result['VSwitchId'] = self.v_switch_id

        if self.vpc_id is not None:
            result['VpcId'] = self.vpc_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ActivatedTime') is not None:
            self.activated_time = m.get('ActivatedTime')

        if m.get('BuyURL') is not None:
            self.buy_url = m.get('BuyURL')

        if m.get('Capacity') is not None:
            self.capacity = m.get('Capacity')

        if m.get('Category') is not None:
            self.category = m.get('Category')

        if m.get('CommonBuyInstanceId') is not None:
            self.common_buy_instance_id = m.get('CommonBuyInstanceId')

        if m.get('CreatedTime') is not None:
            self.created_time = m.get('CreatedTime')

        if m.get('DataLoadInterval') is not None:
            self.data_load_interval = m.get('DataLoadInterval')

        if m.get('DataLoadType') is not None:
            self.data_load_type = m.get('DataLoadType')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('EcsInstanceId') is not None:
            self.ecs_instance_id = m.get('EcsInstanceId')

        if m.get('ElasticGateway') is not None:
            self.elastic_gateway = m.get('ElasticGateway')

        if m.get('ElasticNodes') is not None:
            temp_model = main_models.DescribeGatewaysResponseBodyGatewaysGatewayElasticNodes()
            self.elastic_nodes = temp_model.from_map(m.get('ElasticNodes'))

        if m.get('ExpireStatus') is not None:
            self.expire_status = m.get('ExpireStatus')

        if m.get('ExpiredTime') is not None:
            self.expired_time = m.get('ExpiredTime')

        if m.get('GatewayClass') is not None:
            self.gateway_class = m.get('GatewayClass')

        if m.get('GatewayId') is not None:
            self.gateway_id = m.get('GatewayId')

        if m.get('GatewayRegionId') is not None:
            self.gateway_region_id = m.get('GatewayRegionId')

        if m.get('GatewayType') is not None:
            self.gateway_type = m.get('GatewayType')

        if m.get('GatewayVersion') is not None:
            self.gateway_version = m.get('GatewayVersion')

        if m.get('HighAvailability') is not None:
            self.high_availability = m.get('HighAvailability')

        if m.get('InnerIp') is not None:
            self.inner_ip = m.get('InnerIp')

        if m.get('InnerIpv6Ip') is not None:
            self.inner_ipv_6ip = m.get('InnerIpv6Ip')

        if m.get('Ip') is not None:
            self.ip = m.get('Ip')

        if m.get('IsPostPaid') is not None:
            self.is_post_paid = m.get('IsPostPaid')

        if m.get('IsReleaseAfterExpiration') is not None:
            self.is_release_after_expiration = m.get('IsReleaseAfterExpiration')

        if m.get('LastErrorKey') is not None:
            self.last_error_key = m.get('LastErrorKey')

        if m.get('Location') is not None:
            self.location = m.get('Location')

        if m.get('MaxThroughput') is not None:
            self.max_throughput = m.get('MaxThroughput')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('PublicNetworkBandwidth') is not None:
            self.public_network_bandwidth = m.get('PublicNetworkBandwidth')

        if m.get('RenewURL') is not None:
            self.renew_url = m.get('RenewURL')

        if m.get('SecondaryVSwitchId') is not None:
            self.secondary_vswitch_id = m.get('SecondaryVSwitchId')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('StorageBundleId') is not None:
            self.storage_bundle_id = m.get('StorageBundleId')

        if m.get('TaskId') is not None:
            self.task_id = m.get('TaskId')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        if m.get('UntrustedEnvInstanceType') is not None:
            self.untrusted_env_instance_type = m.get('UntrustedEnvInstanceType')

        if m.get('VSwitchId') is not None:
            self.v_switch_id = m.get('VSwitchId')

        if m.get('VpcId') is not None:
            self.vpc_id = m.get('VpcId')

        return self

class DescribeGatewaysResponseBodyGatewaysGatewayElasticNodes(DaraModel):
    def __init__(
        self,
        elastic_node: List[str] = None,
    ):
        self.elastic_node = elastic_node

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.elastic_node is not None:
            result['ElasticNode'] = self.elastic_node

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ElasticNode') is not None:
            self.elastic_node = m.get('ElasticNode')

        return self

