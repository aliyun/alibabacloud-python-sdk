# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Any

from alibabacloud_esa20240910 import models as main_models
from darabonba.model import DaraModel

class GetOriginPoolResponseBody(DaraModel):
    def __init__(
        self,
        enabled: bool = None,
        id: int = None,
        name: str = None,
        origins: List[main_models.GetOriginPoolResponseBodyOrigins] = None,
        record_name: str = None,
        reference_lbcount: int = None,
        references: main_models.GetOriginPoolResponseBodyReferences = None,
        request_id: str = None,
        site_id: int = None,
    ):
        # Indicates whether the origin address pool is enabled. Valid values:
        # 
        # - true: Enabled.
        # - false: Disabled.
        self.enabled = enabled
        # The origin address pool ID.
        self.id = id
        # The name of the origin address pool. The name must be unique within a site.
        self.name = name
        # The information about the origin servers added to the origin address pool.
        self.origins = origins
        # The domain name allocated to the origin IPAM pool, which can be used as the addresses of the origin server for records under the site.
        self.record_name = record_name
        # The number of load balancing that reference this origin IPAM pool.
        self.reference_lbcount = reference_lbcount
        # The reference information of the origin IPAM pool. An origin IPAM pool is considered referenced when it is configured in load balancing or configured as an origin server in a record.
        self.references = references
        # The request ID.
        self.request_id = request_id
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

        if self.request_id is not None:
            result['RequestId'] = self.request_id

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
                temp_model = main_models.GetOriginPoolResponseBodyOrigins()
                self.origins.append(temp_model.from_map(k1))

        if m.get('RecordName') is not None:
            self.record_name = m.get('RecordName')

        if m.get('ReferenceLBCount') is not None:
            self.reference_lbcount = m.get('ReferenceLBCount')

        if m.get('References') is not None:
            temp_model = main_models.GetOriginPoolResponseBodyReferences()
            self.references = temp_model.from_map(m.get('References'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('SiteId') is not None:
            self.site_id = m.get('SiteId')

        return self

class GetOriginPoolResponseBodyReferences(DaraModel):
    def __init__(
        self,
        dns_records: List[main_models.GetOriginPoolResponseBodyReferencesDnsRecords] = None,
        iparecords: List[main_models.GetOriginPoolResponseBodyReferencesIPARecords] = None,
        load_balancers: List[main_models.GetOriginPoolResponseBodyReferencesLoadBalancers] = None,
    ):
        # The list of Layer 7 records that use this origin address pool as the origin server.
        self.dns_records = dns_records
        # The list of Layer 4 records that use this origin address pool as the origin server.
        self.iparecords = iparecords
        # The list of load balancing that use this origin IPAM pool.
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
                temp_model = main_models.GetOriginPoolResponseBodyReferencesDnsRecords()
                self.dns_records.append(temp_model.from_map(k1))

        self.iparecords = []
        if m.get('IPARecords') is not None:
            for k1 in m.get('IPARecords'):
                temp_model = main_models.GetOriginPoolResponseBodyReferencesIPARecords()
                self.iparecords.append(temp_model.from_map(k1))

        self.load_balancers = []
        if m.get('LoadBalancers') is not None:
            for k1 in m.get('LoadBalancers'):
                temp_model = main_models.GetOriginPoolResponseBodyReferencesLoadBalancers()
                self.load_balancers.append(temp_model.from_map(k1))

        return self

class GetOriginPoolResponseBodyReferencesLoadBalancers(DaraModel):
    def __init__(
        self,
        id: int = None,
        name: str = None,
    ):
        # The load balancing ID.
        self.id = id
        # The load balancing name.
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

class GetOriginPoolResponseBodyReferencesIPARecords(DaraModel):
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

class GetOriginPoolResponseBodyReferencesDnsRecords(DaraModel):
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

class GetOriginPoolResponseBodyOrigins(DaraModel):
    def __init__(
        self,
        address: str = None,
        auth_conf: main_models.GetOriginPoolResponseBodyOriginsAuthConf = None,
        enabled: bool = None,
        header: Any = None,
        id: int = None,
        inner_type: str = None,
        ip_version_policy: str = None,
        name: str = None,
        source_info: main_models.GetOriginPoolResponseBodyOriginsSourceInfo = None,
        type: str = None,
        weight: int = None,
    ):
        # The addresses of the origin server, such as www.example.com. If Type is set to tunnel_route, this parameter indicates the ID of the referenced tunnel routing.
        self.address = address
        # The authentication information. If the origin server is OSS or S3 and requires authentication, you must pass the authentication configuration information.
        self.auth_conf = auth_conf
        # Indicates whether the origin server is enabled. Valid values:
        # 
        # - true: Enabled.
        # - false: Disabled.
        self.enabled = enabled
        # The request header included in back-to-origin requests. Only Host is supported.
        self.header = header
        # The ID of the origin server.
        self.id = id
        # The internal type of the origin server. This parameter is read-only and generated by the server. If Type is set to tunnel_route, tunnel_route is returned.
        self.inner_type = inner_type
        # The IP protocol version used for back-to-origin requests. Valid values:
        # - round_robin: Default policy. Randomly polls IPv4 or IPv6 origin servers.
        # - ipv4_first: Prioritizes IPv4 origin servers.
        # - ipv6_first: Prioritizes IPv6 origin servers.
        # - follow: Prioritizes the IP version used by the client.
        self.ip_version_policy = ip_version_policy
        # The name of the origin server.
        self.name = name
        # The source information of the origin server. This parameter is read-only. If Type is set to tunnel_route, the server queries and populates this parameter based on the tunnel route ID in Address. You do not need to specify this parameter when creating or updating an origin server.
        self.source_info = source_info
        # The type of the origin server. Valid values:
        # 
        # - ip_domain: IP address or domain name origin server.
        # - OSS: OSS address origin server.
        # - S3: AWS S3 origin server.
        # - tunnel_route: Tunnel route origin server. For the actual cloud resource type, see SourceInfo.Type.
        self.type = type
        # The weight. Valid values: integers from 0 to 100.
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
            temp_model = main_models.GetOriginPoolResponseBodyOriginsAuthConf()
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
            temp_model = main_models.GetOriginPoolResponseBodyOriginsSourceInfo()
            self.source_info = temp_model.from_map(m.get('SourceInfo'))

        if m.get('Type') is not None:
            self.type = m.get('Type')

        if m.get('Weight') is not None:
            self.weight = m.get('Weight')

        return self

class GetOriginPoolResponseBodyOriginsSourceInfo(DaraModel):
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
        # The identifier of the cloud resource of the tunnel route, such as the instance ID, bucket name, IP address, or domain name.
        self.endpoint = endpoint
        # The region where the cloud resource of the tunnel route is located.
        self.region = region
        # The ID of the referenced tunnel route.
        self.tunnel_route_id = tunnel_route_id
        # The cloud resource type of the tunnel route, such as ECS or NLB. This is different from the tunnel_route value of the origin server Type.
        self.type = type
        # The list of vSwitch IDs specified for the tunnel route. This parameter is empty if not specified.
        self.v_switch_ids = v_switch_ids
        # The instance ID of the VPC-connected instance specified for the tunnel routing. This parameter is empty if not specified.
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

class GetOriginPoolResponseBodyOriginsAuthConf(DaraModel):
    def __init__(
        self,
        access_key: str = None,
        auth_type: str = None,
        region: str = None,
        secret_key: str = None,
        version: str = None,
    ):
        # The AccessKey required when AuthType is set to private_cross_account or private.
        self.access_key = access_key
        # The authentication type. Valid values:
        # 
        # - public: Public read/write. Used when the origin server is OSS or S3 and has public read/write permissions.
        # - private_same_account: Private same-account. Used when the origin server is OSS and the authentication type is same-account private authentication.
        # - private_cross_account: Private cross-account. Used when the origin server is OSS and the authentication type is cross-account private authentication.
        # - private: Private. Used when the origin server is S3 and the authentication type is private.
        self.auth_type = auth_type
        # The region of the origin server required when the origin server is AWS S3.
        self.region = region
        # The SecretKey required when AuthType is set to private_cross_account or private.
        self.secret_key = secret_key
        # The signature version required when the origin server is AWS S3.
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

