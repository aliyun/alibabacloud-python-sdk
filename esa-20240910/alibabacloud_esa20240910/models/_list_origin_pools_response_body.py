# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Any

from alibabacloud_esa20240910 import models as main_models
from darabonba.model import DaraModel

class ListOriginPoolsResponseBody(DaraModel):
    def __init__(
        self,
        origin_pools: List[main_models.ListOriginPoolsResponseBodyOriginPools] = None,
        page_number: int = None,
        page_size: int = None,
        request_id: str = None,
        total_count: int = None,
        total_page: int = None,
    ):
        # The list of origin address pools.
        self.origin_pools = origin_pools
        # The current page number.
        self.page_number = page_number
        # The number of entries per page.
        self.page_size = page_size
        # The request ID.
        self.request_id = request_id
        # The total number of entries.
        self.total_count = total_count
        # The total number of pages.
        self.total_page = total_page

    def validate(self):
        if self.origin_pools:
            for v1 in self.origin_pools:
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

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        if self.total_page is not None:
            result['TotalPage'] = self.total_page

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.origin_pools = []
        if m.get('OriginPools') is not None:
            for k1 in m.get('OriginPools'):
                temp_model = main_models.ListOriginPoolsResponseBodyOriginPools()
                self.origin_pools.append(temp_model.from_map(k1))

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        if m.get('TotalPage') is not None:
            self.total_page = m.get('TotalPage')

        return self

class ListOriginPoolsResponseBodyOriginPools(DaraModel):
    def __init__(
        self,
        enabled: bool = None,
        id: int = None,
        name: str = None,
        origins: List[main_models.ListOriginPoolsResponseBodyOriginPoolsOrigins] = None,
        record_name: str = None,
        reference_lbcount: int = None,
        references: main_models.ListOriginPoolsResponseBodyOriginPoolsReferences = None,
        site_id: int = None,
    ):
        # Indicates whether the origin address pool is enabled. Valid values:
        # - true: Enabled.
        # - false: Disabled.
        self.enabled = enabled
        # The ID of the origin address pool.
        self.id = id
        # The name of the origin address pool. The name must be unique within a site.
        self.name = name
        # The information about the origins added to the origin address pool.
        self.origins = origins
        # The domain name allocated to the origin address pool. This domain name can be used as the origin address for records under the site.
        self.record_name = record_name
        # The number of load balancers that reference the origin address pool.
        self.reference_lbcount = reference_lbcount
        # The reference information of the origin address pool. An origin address pool is considered referenced when it is configured in a load balancer or configured as an origin for a record.
        self.references = references
        # The ID of the site to which the origin address pool belongs.
        self.site_id = site_id

    def validate(self):
        if self.origins:
            for v1 in self.origins:
                 if v1:
                    v1.validate()
        if self.references:
            self.references.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.enabled is not None:
            result['Enabled'] = self.enabled

        if self.id is not None:
            result['Id'] = self.id

        if self.name is not None:
            result['Name'] = self.name

        result['Origins'] = []
        if self.origins is not None:
            for k1 in self.origins:
                result['Origins'].append(k1.to_map() if k1 else None)

        if self.record_name is not None:
            result['RecordName'] = self.record_name

        if self.reference_lbcount is not None:
            result['ReferenceLBCount'] = self.reference_lbcount

        if self.references is not None:
            result['References'] = self.references.to_map()

        if self.site_id is not None:
            result['SiteId'] = self.site_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Enabled') is not None:
            self.enabled = m.get('Enabled')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        self.origins = []
        if m.get('Origins') is not None:
            for k1 in m.get('Origins'):
                temp_model = main_models.ListOriginPoolsResponseBodyOriginPoolsOrigins()
                self.origins.append(temp_model.from_map(k1))

        if m.get('RecordName') is not None:
            self.record_name = m.get('RecordName')

        if m.get('ReferenceLBCount') is not None:
            self.reference_lbcount = m.get('ReferenceLBCount')

        if m.get('References') is not None:
            temp_model = main_models.ListOriginPoolsResponseBodyOriginPoolsReferences()
            self.references = temp_model.from_map(m.get('References'))

        if m.get('SiteId') is not None:
            self.site_id = m.get('SiteId')

        return self

class ListOriginPoolsResponseBodyOriginPoolsReferences(DaraModel):
    def __init__(
        self,
        dns_records: List[main_models.ListOriginPoolsResponseBodyOriginPoolsReferencesDnsRecords] = None,
        iparecords: List[main_models.ListOriginPoolsResponseBodyOriginPoolsReferencesIPARecords] = None,
        load_balancers: List[main_models.ListOriginPoolsResponseBodyOriginPoolsReferencesLoadBalancers] = None,
    ):
        # The list of Layer 7 records that use this origin address pool as the origin.
        self.dns_records = dns_records
        # The list of Layer 4 records that use this origin address pool as the origin.
        self.iparecords = iparecords
        # The list of load balancers that use this origin address pool.
        self.load_balancers = load_balancers

    def validate(self):
        if self.dns_records:
            for v1 in self.dns_records:
                 if v1:
                    v1.validate()
        if self.iparecords:
            for v1 in self.iparecords:
                 if v1:
                    v1.validate()
        if self.load_balancers:
            for v1 in self.load_balancers:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['DnsRecords'] = []
        if self.dns_records is not None:
            for k1 in self.dns_records:
                result['DnsRecords'].append(k1.to_map() if k1 else None)

        result['IPARecords'] = []
        if self.iparecords is not None:
            for k1 in self.iparecords:
                result['IPARecords'].append(k1.to_map() if k1 else None)

        result['LoadBalancers'] = []
        if self.load_balancers is not None:
            for k1 in self.load_balancers:
                result['LoadBalancers'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.dns_records = []
        if m.get('DnsRecords') is not None:
            for k1 in m.get('DnsRecords'):
                temp_model = main_models.ListOriginPoolsResponseBodyOriginPoolsReferencesDnsRecords()
                self.dns_records.append(temp_model.from_map(k1))

        self.iparecords = []
        if m.get('IPARecords') is not None:
            for k1 in m.get('IPARecords'):
                temp_model = main_models.ListOriginPoolsResponseBodyOriginPoolsReferencesIPARecords()
                self.iparecords.append(temp_model.from_map(k1))

        self.load_balancers = []
        if m.get('LoadBalancers') is not None:
            for k1 in m.get('LoadBalancers'):
                temp_model = main_models.ListOriginPoolsResponseBodyOriginPoolsReferencesLoadBalancers()
                self.load_balancers.append(temp_model.from_map(k1))

        return self

class ListOriginPoolsResponseBodyOriginPoolsReferencesLoadBalancers(DaraModel):
    def __init__(
        self,
        id: int = None,
        name: str = None,
    ):
        # The ID of the load balancer.
        self.id = id
        # The name of the load balancer.
        self.name = name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.id is not None:
            result['Id'] = self.id

        if self.name is not None:
            result['Name'] = self.name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        return self

class ListOriginPoolsResponseBodyOriginPoolsReferencesIPARecords(DaraModel):
    def __init__(
        self,
        id: int = None,
        name: str = None,
    ):
        # The ID of the record.
        self.id = id
        # The name of the record.
        self.name = name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.id is not None:
            result['Id'] = self.id

        if self.name is not None:
            result['Name'] = self.name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        return self

class ListOriginPoolsResponseBodyOriginPoolsReferencesDnsRecords(DaraModel):
    def __init__(
        self,
        id: int = None,
        name: str = None,
    ):
        # The ID of the record.
        self.id = id
        # The name of the record.
        self.name = name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.id is not None:
            result['Id'] = self.id

        if self.name is not None:
            result['Name'] = self.name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        return self

class ListOriginPoolsResponseBodyOriginPoolsOrigins(DaraModel):
    def __init__(
        self,
        address: str = None,
        auth_conf: main_models.ListOriginPoolsResponseBodyOriginPoolsOriginsAuthConf = None,
        enabled: bool = None,
        header: Any = None,
        id: int = None,
        inner_type: str = None,
        ip_version_policy: str = None,
        name: str = None,
        source_info: main_models.ListOriginPoolsResponseBodyOriginPoolsOriginsSourceInfo = None,
        type: str = None,
        weight: int = None,
    ):
        # The address of the origin server, such as www.example.com. If Type is set to tunnel_route, this parameter indicates the ID of the referenced tunnel route.
        self.address = address
        # The authentication information. If the origin is an OSS or S3 origin that requires authentication, you must provide the authentication configuration.
        self.auth_conf = auth_conf
        # Indicates whether the origin is enabled. Valid values:
        # - true: Enabled.
        # - false: Disabled.
        self.enabled = enabled
        # The request header included in back-to-origin requests. Only the Host header is supported.
        self.header = header
        # The ID of the origin.
        self.id = id
        # The internal type of the origin. This field is read-only and generated by the server. If Type is set to tunnel_route, tunnel_route is returned.
        self.inner_type = inner_type
        # The IP protocol version used for back-to-origin requests. Valid values:
        # - round_robin: The default policy. Randomly polls IPv4 or IPv6 origins.
        # - ipv4_first: Prioritizes IPv4 origins.
        # - ipv6_first: Prioritizes IPv6 origins.
        # - follow: Prioritizes the IP version used by the client.
        self.ip_version_policy = ip_version_policy
        # The name of the origin.
        self.name = name
        # The source information of the origin. This field is read-only. If Type is set to tunnel_route, the server queries and populates this field based on the tunnel route ID in Address. You do not need to specify this field when creating or updating an origin.
        self.source_info = source_info
        # The type of the origin. Valid values:
        # - ip_domain: An origin that uses an IP address or a domain name.
        # - OSS: An OSS origin.
        # - S3: An AWS S3 origin.
        # - tunnel_route: A tunnel route origin. For the actual cloud resource type, see SourceInfo.Type.
        self.type = type
        # The weight. The value must be an integer from 0 to 100.
        self.weight = weight

    def validate(self):
        if self.auth_conf:
            self.auth_conf.validate()
        if self.source_info:
            self.source_info.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.address is not None:
            result['Address'] = self.address

        if self.auth_conf is not None:
            result['AuthConf'] = self.auth_conf.to_map()

        if self.enabled is not None:
            result['Enabled'] = self.enabled

        if self.header is not None:
            result['Header'] = self.header

        if self.id is not None:
            result['Id'] = self.id

        if self.inner_type is not None:
            result['InnerType'] = self.inner_type

        if self.ip_version_policy is not None:
            result['IpVersionPolicy'] = self.ip_version_policy

        if self.name is not None:
            result['Name'] = self.name

        if self.source_info is not None:
            result['SourceInfo'] = self.source_info.to_map()

        if self.type is not None:
            result['Type'] = self.type

        if self.weight is not None:
            result['Weight'] = self.weight

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Address') is not None:
            self.address = m.get('Address')

        if m.get('AuthConf') is not None:
            temp_model = main_models.ListOriginPoolsResponseBodyOriginPoolsOriginsAuthConf()
            self.auth_conf = temp_model.from_map(m.get('AuthConf'))

        if m.get('Enabled') is not None:
            self.enabled = m.get('Enabled')

        if m.get('Header') is not None:
            self.header = m.get('Header')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('InnerType') is not None:
            self.inner_type = m.get('InnerType')

        if m.get('IpVersionPolicy') is not None:
            self.ip_version_policy = m.get('IpVersionPolicy')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('SourceInfo') is not None:
            temp_model = main_models.ListOriginPoolsResponseBodyOriginPoolsOriginsSourceInfo()
            self.source_info = temp_model.from_map(m.get('SourceInfo'))

        if m.get('Type') is not None:
            self.type = m.get('Type')

        if m.get('Weight') is not None:
            self.weight = m.get('Weight')

        return self

class ListOriginPoolsResponseBodyOriginPoolsOriginsSourceInfo(DaraModel):
    def __init__(
        self,
        endpoint: str = None,
        region: str = None,
        tunnel_route_id: int = None,
        type: str = None,
        v_switch_ids: List[str] = None,
        vpc_id: str = None,
        vpc_tunnel_id: int = None,
    ):
        # The identifier of the cloud resource for the tunnel route, such as the instance ID, bucket name, IP address, or domain name.
        self.endpoint = endpoint
        # The region where the cloud resource of the tunnel route is located.
        self.region = region
        # The ID of the referenced tunnel route.
        self.tunnel_route_id = tunnel_route_id
        # The cloud resource type of the tunnel route, such as ECS or NLB. This value is different from the tunnel_route value of the origin Type.
        self.type = type
        # The list of vSwitch IDs specified for the tunnel route. This field is empty if no vSwitch is specified.
        self.v_switch_ids = v_switch_ids
        # The ID of the VPC instance specified for the tunnel route. This parameter is empty if no VPC instance is specified.
        self.vpc_id = vpc_id
        # The ID of the VPC tunnel to which the tunnel route belongs.
        self.vpc_tunnel_id = vpc_tunnel_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.endpoint is not None:
            result['Endpoint'] = self.endpoint

        if self.region is not None:
            result['Region'] = self.region

        if self.tunnel_route_id is not None:
            result['TunnelRouteId'] = self.tunnel_route_id

        if self.type is not None:
            result['Type'] = self.type

        if self.v_switch_ids is not None:
            result['VSwitchIds'] = self.v_switch_ids

        if self.vpc_id is not None:
            result['VpcId'] = self.vpc_id

        if self.vpc_tunnel_id is not None:
            result['VpcTunnelId'] = self.vpc_tunnel_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Endpoint') is not None:
            self.endpoint = m.get('Endpoint')

        if m.get('Region') is not None:
            self.region = m.get('Region')

        if m.get('TunnelRouteId') is not None:
            self.tunnel_route_id = m.get('TunnelRouteId')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        if m.get('VSwitchIds') is not None:
            self.v_switch_ids = m.get('VSwitchIds')

        if m.get('VpcId') is not None:
            self.vpc_id = m.get('VpcId')

        if m.get('VpcTunnelId') is not None:
            self.vpc_tunnel_id = m.get('VpcTunnelId')

        return self

class ListOriginPoolsResponseBodyOriginPoolsOriginsAuthConf(DaraModel):
    def __init__(
        self,
        access_key: str = None,
        auth_type: str = None,
        region: str = None,
        secret_key: str = None,
        version: str = None,
    ):
        # The AccessKey required for private authentication.
        self.access_key = access_key
        # The authentication type. Valid values:
        # - public: Public read/write. Used when the origin is an OSS or S3 origin with public read/write permissions.
        # - private_same_account: Private same-account. Used when the origin is an OSS origin and the authentication type is same-account private authentication.
        # - private_cross_account: Private cross-account. Used when the origin is an OSS origin and the authentication type is cross-account private authentication.
        # - private: Private. Used when the origin is an S3 origin and the authentication type is private.
        self.auth_type = auth_type
        # The region of the origin required when the origin is an AWS S3 origin.
        self.region = region
        # The SecretKey required for private authentication.
        self.secret_key = secret_key
        # The signature version required when the origin is an AWS S3 origin.
        self.version = version

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.access_key is not None:
            result['AccessKey'] = self.access_key

        if self.auth_type is not None:
            result['AuthType'] = self.auth_type

        if self.region is not None:
            result['Region'] = self.region

        if self.secret_key is not None:
            result['SecretKey'] = self.secret_key

        if self.version is not None:
            result['Version'] = self.version

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccessKey') is not None:
            self.access_key = m.get('AccessKey')

        if m.get('AuthType') is not None:
            self.auth_type = m.get('AuthType')

        if m.get('Region') is not None:
            self.region = m.get('Region')

        if m.get('SecretKey') is not None:
            self.secret_key = m.get('SecretKey')

        if m.get('Version') is not None:
            self.version = m.get('Version')

        return self

