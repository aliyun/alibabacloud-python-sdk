# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_esa20240910 import models as main_models
from darabonba.model import DaraModel

class GetVpcTunnelResponseBody(DaraModel):
    def __init__(
        self,
        create_time: str = None,
        description: str = None,
        name: str = None,
        request_id: str = None,
        routes: List[main_models.GetVpcTunnelResponseBodyRoutes] = None,
        status: str = None,
        update_time: str = None,
        vpc_tunnel_id: int = None,
    ):
        # The creation time in UTC.
        self.create_time = create_time
        # The description.
        self.description = description
        # The VPC tunnel name.
        self.name = name
        # The request ID.
        self.request_id = request_id
        # The list of tunnel routes, including the referenced resources for each route.
        self.routes = routes
        # The VPC tunnel status.
        self.status = status
        # The update time in UTC.
        self.update_time = update_time
        # The VPC tunnel ID.
        self.vpc_tunnel_id = vpc_tunnel_id

    def validate(self):
        if self.routes:
            for v1 in self.routes:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.create_time is not None:
            result['CreateTime'] = self.create_time

        if self.description is not None:
            result['Description'] = self.description

        if self.name is not None:
            result['Name'] = self.name

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        result['Routes'] = []
        if self.routes is not None:
            for k1 in self.routes:
                result['Routes'].append(k1.to_map() if k1 else None)

        if self.status is not None:
            result['Status'] = self.status

        if self.update_time is not None:
            result['UpdateTime'] = self.update_time

        if self.vpc_tunnel_id is not None:
            result['VpcTunnelId'] = self.vpc_tunnel_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CreateTime') is not None:
            self.create_time = m.get('CreateTime')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        self.routes = []
        if m.get('Routes') is not None:
            for k1 in m.get('Routes'):
                temp_model = main_models.GetVpcTunnelResponseBodyRoutes()
                self.routes.append(temp_model.from_map(k1))

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('UpdateTime') is not None:
            self.update_time = m.get('UpdateTime')

        if m.get('VpcTunnelId') is not None:
            self.vpc_tunnel_id = m.get('VpcTunnelId')

        return self

class GetVpcTunnelResponseBodyRoutes(DaraModel):
    def __init__(
        self,
        create_time: str = None,
        description: str = None,
        endpoint: str = None,
        references: List[main_models.GetVpcTunnelResponseBodyRoutesReferences] = None,
        region: str = None,
        status: str = None,
        tunnel_route_id: int = None,
        type: str = None,
        update_time: str = None,
        v_switch_ids: List[str] = None,
        vpc_id: str = None,
        vpc_tunnel_id: int = None,
    ):
        # The creation time in UTC.
        self.create_time = create_time
        # The description.
        self.description = description
        # The cloud resource identity. For ECS, ALB, NLB, CLB, and ENI, it is the instance ID. For OSS, it is the bucket name. For IpTarget, it is the destination IP address in the VPC. For VpcDomain, it is the domain name that can be parsed in the VPC. For RDS, it is the RDS internal network connection domain name.
        self.endpoint = endpoint
        # The resources that reference the tunnel route, grouped by site. An empty array is returned if no resources reference the route.
        self.references = references
        # The region where the cloud resource is located.
        self.region = region
        # The tunnel route status.
        self.status = status
        # The tunnel route ID.
        self.tunnel_route_id = tunnel_route_id
        # The cloud resource type.
        self.type = type
        # The update time in UTC.
        self.update_time = update_time
        # The list of vSwitch IDs.
        self.v_switch_ids = v_switch_ids
        # The instance ID of the VPC-connected instance where the cloud resource resides. This field is empty if not specified.
        self.vpc_id = vpc_id
        # The parent VPC tunnel ID.
        self.vpc_tunnel_id = vpc_tunnel_id

    def validate(self):
        if self.references:
            for v1 in self.references:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.create_time is not None:
            result['CreateTime'] = self.create_time

        if self.description is not None:
            result['Description'] = self.description

        if self.endpoint is not None:
            result['Endpoint'] = self.endpoint

        result['References'] = []
        if self.references is not None:
            for k1 in self.references:
                result['References'].append(k1.to_map() if k1 else None)

        if self.region is not None:
            result['Region'] = self.region

        if self.status is not None:
            result['Status'] = self.status

        if self.tunnel_route_id is not None:
            result['TunnelRouteId'] = self.tunnel_route_id

        if self.type is not None:
            result['Type'] = self.type

        if self.update_time is not None:
            result['UpdateTime'] = self.update_time

        if self.v_switch_ids is not None:
            result['VSwitchIds'] = self.v_switch_ids

        if self.vpc_id is not None:
            result['VpcId'] = self.vpc_id

        if self.vpc_tunnel_id is not None:
            result['VpcTunnelId'] = self.vpc_tunnel_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CreateTime') is not None:
            self.create_time = m.get('CreateTime')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('Endpoint') is not None:
            self.endpoint = m.get('Endpoint')

        self.references = []
        if m.get('References') is not None:
            for k1 in m.get('References'):
                temp_model = main_models.GetVpcTunnelResponseBodyRoutesReferences()
                self.references.append(temp_model.from_map(k1))

        if m.get('Region') is not None:
            self.region = m.get('Region')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('TunnelRouteId') is not None:
            self.tunnel_route_id = m.get('TunnelRouteId')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        if m.get('UpdateTime') is not None:
            self.update_time = m.get('UpdateTime')

        if m.get('VSwitchIds') is not None:
            self.v_switch_ids = m.get('VSwitchIds')

        if m.get('VpcId') is not None:
            self.vpc_id = m.get('VpcId')

        if m.get('VpcTunnelId') is not None:
            self.vpc_tunnel_id = m.get('VpcTunnelId')

        return self

class GetVpcTunnelResponseBodyRoutesReferences(DaraModel):
    def __init__(
        self,
        origin_pools: List[main_models.GetVpcTunnelResponseBodyRoutesReferencesOriginPools] = None,
        records: List[main_models.GetVpcTunnelResponseBodyRoutesReferencesRecords] = None,
        site_id: int = None,
        site_name: str = None,
    ):
        # The list of origin pools that reference the tunnel route.
        self.origin_pools = origin_pools
        # The list of DNS records that reference the tunnel route.
        self.records = records
        # The site ID.
        self.site_id = site_id
        # The site name.
        self.site_name = site_name

    def validate(self):
        if self.origin_pools:
            for v1 in self.origin_pools:
                 if v1:
                    v1.validate()
        if self.records:
            for v1 in self.records:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['OriginPools'] = []
        if self.origin_pools is not None:
            for k1 in self.origin_pools:
                result['OriginPools'].append(k1.to_map() if k1 else None)

        result['Records'] = []
        if self.records is not None:
            for k1 in self.records:
                result['Records'].append(k1.to_map() if k1 else None)

        if self.site_id is not None:
            result['SiteId'] = self.site_id

        if self.site_name is not None:
            result['SiteName'] = self.site_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.origin_pools = []
        if m.get('OriginPools') is not None:
            for k1 in m.get('OriginPools'):
                temp_model = main_models.GetVpcTunnelResponseBodyRoutesReferencesOriginPools()
                self.origin_pools.append(temp_model.from_map(k1))

        self.records = []
        if m.get('Records') is not None:
            for k1 in m.get('Records'):
                temp_model = main_models.GetVpcTunnelResponseBodyRoutesReferencesRecords()
                self.records.append(temp_model.from_map(k1))

        if m.get('SiteId') is not None:
            self.site_id = m.get('SiteId')

        if m.get('SiteName') is not None:
            self.site_name = m.get('SiteName')

        return self

class GetVpcTunnelResponseBodyRoutesReferencesRecords(DaraModel):
    def __init__(
        self,
        record_id: int = None,
        record_name: str = None,
    ):
        # The record ID.
        self.record_id = record_id
        # The record name.
        self.record_name = record_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.record_id is not None:
            result['RecordId'] = self.record_id

        if self.record_name is not None:
            result['RecordName'] = self.record_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('RecordId') is not None:
            self.record_id = m.get('RecordId')

        if m.get('RecordName') is not None:
            self.record_name = m.get('RecordName')

        return self

class GetVpcTunnelResponseBodyRoutesReferencesOriginPools(DaraModel):
    def __init__(
        self,
        origin_pool_id: int = None,
        origin_pool_name: str = None,
    ):
        # The origin pool ID.
        self.origin_pool_id = origin_pool_id
        # The origin pool name.
        self.origin_pool_name = origin_pool_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.origin_pool_id is not None:
            result['OriginPoolId'] = self.origin_pool_id

        if self.origin_pool_name is not None:
            result['OriginPoolName'] = self.origin_pool_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('OriginPoolId') is not None:
            self.origin_pool_id = m.get('OriginPoolId')

        if m.get('OriginPoolName') is not None:
            self.origin_pool_name = m.get('OriginPoolName')

        return self

