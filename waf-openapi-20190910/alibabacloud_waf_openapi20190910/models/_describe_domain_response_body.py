# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_waf_openapi20190910 import models as main_models
from darabonba.model import DaraModel

class DescribeDomainResponseBody(DaraModel):
    def __init__(
        self,
        domain: main_models.DescribeDomainResponseBodyDomain = None,
        request_id: str = None,
    ):
        # The configuration information of the domain name.
        self.domain = domain
        # The ID of the request.
        self.request_id = request_id

    def validate(self):
        if self.domain:
            self.domain.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.domain is not None:
            result['Domain'] = self.domain.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Domain') is not None:
            temp_model = main_models.DescribeDomainResponseBodyDomain()
            self.domain = temp_model.from_map(m.get('Domain'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class DescribeDomainResponseBodyDomain(DaraModel):
    def __init__(
        self,
        access_header_mode: int = None,
        access_headers: List[str] = None,
        access_type: str = None,
        cloud_native_instances: List[main_models.DescribeDomainResponseBodyDomainCloudNativeInstances] = None,
        cluster_type: int = None,
        cname: str = None,
        connection_time: int = None,
        http_2port: List[int] = None,
        http_port: List[int] = None,
        http_to_user_ip: int = None,
        https_port: List[int] = None,
        https_redirect: int = None,
        ip_follow_status: int = None,
        is_access_product: int = None,
        keepalive: bool = None,
        keepalive_requests: int = None,
        keepalive_timeout: int = None,
        load_balancing: int = None,
        log_headers: List[main_models.DescribeDomainResponseBodyDomainLogHeaders] = None,
        read_time: int = None,
        resource_group_id: str = None,
        retry: bool = None,
        sni_host: str = None,
        sni_status: int = None,
        source_ips: List[str] = None,
        version: int = None,
        write_time: int = None,
    ):
        # The method that WAF uses to obtain the actual IP address of the client. Valid values:
        # 
        # - **0**: WAF reads the first value of the X-Forwarded-For (XFF) field in the request header as the client IP address.
        # - **1**: WAF reads the value of a custom field that you specified in the request header as the client IP address.
        # 
        # > This parameter is returned only when **IsAccessProduct** is set to **1** (which indicates that another Layer 7 proxy service is configured in front of WAF).
        self.access_header_mode = access_header_mode
        # The list of custom fields used to obtain the client IP address.
        # 
        # > This parameter is returned only when **AccessHeaderMode** is set to **1** (which indicates that WAF reads the value of a custom field that you specified in the request header as the client IP address).
        self.access_headers = access_headers
        # The Website Config method. Valid values:
        # - **waf-cloud-dns**: CNAME record.
        # - **waf-cloud-native**: transparent proxy mode.
        self.access_type = access_type
        # The list of configurations for transparent proxy mode.
        # 
        # > This parameter is returned only when **AccessType** is set to **waf-cloud-native** (which indicates that the domain name is added to WAF in transparent proxy mode).
        self.cloud_native_instances = cloud_native_instances
        # The type of the cluster that corresponds to the WAF instance. Valid values:
        # 
        # - **0**: physical cluster.
        # - **1**: virtual cluster, which is a WAF exclusive cluster.
        # 
        # > This parameter is returned only when **AccessType** is set to **waf-cloud-dns** (which indicates that the domain name is added to WAF by using the CNAME record).
        self.cluster_type = cluster_type
        # The CNAME address assigned by WAF to the domain name.
        # 
        # > This parameter is returned only when **AccessType** is set to **waf-cloud-dns** (which indicates that the domain name is added to WAF by using the CNAME record).
        self.cname = cname
        # The connection timeout period of the WAF cluster. Unit: seconds.
        # 
        # > This parameter is returned only when **AccessType** is set to **waf-cloud-dns** (which indicates that the domain name is added to WAF by using the CNAME record).
        self.connection_time = connection_time
        # The list of HTTP/2 ports.
        # 
        # > This parameter is returned only when **AccessType** is set to **waf-cloud-dns** (which indicates that the domain name is added to WAF by using the CNAME record) and **HttpsPort** is not empty (which indicates that the domain name uses the HTTPS protocol).
        self.http_2port = http_2port
        # The list of HTTP ports.
        # 
        # > This parameter is returned only when **AccessType** is set to **waf-cloud-dns** (which indicates that the domain name is added to WAF by using the CNAME record).
        self.http_port = http_port
        # Specifies whether the HTTP back-to-origin feature is enabled. Valid values:
        # 
        # - **0**: disabled.
        # - **1**: enabled.
        # 
        # > This parameter is returned only when **AccessType** is set to **waf-cloud-dns** (which indicates that the domain name is added to WAF by using the CNAME record) and **HttpsPort** is not empty (which indicates that the domain name uses the HTTPS protocol).
        self.http_to_user_ip = http_to_user_ip
        # The list of HTTPS ports.
        # 
        # > This parameter is returned only when **AccessType** is set to **waf-cloud-dns** (which indicates that the domain name is added to WAF by using the CNAME record).
        self.https_port = https_port
        # Specifies whether HTTPS force redirect is enabled. Valid values:
        # 
        # - **0**: disabled.
        # - **1**: enabled.
        # 
        # > This parameter is returned only when **AccessType** is set to **waf-cloud-dns** (which indicates that the domain name is added to WAF by using the CNAME record) and **HttpsPort** is not empty (which indicates that the domain name uses the HTTPS protocol).
        self.https_redirect = https_redirect
        # Specifies whether protocol follow for IPv4 back-to-origin and origin fetch over IPv6 is enabled. Valid values:
        # - **0**: disabled.
        # - **1**: enabled.
        # 
        # > This parameter is returned only when **AccessType** is set to **waf-cloud-dns** (which indicates that the domain name is added to WAF by using the CNAME record).
        self.ip_follow_status = ip_follow_status
        # Specifies whether another Layer 7 proxy, such as Anti-DDoS Pro or CDN, is configured in front of WAF for the domain name. This indicates whether client access traffic is forwarded by another Layer 7 proxy before it reaches WAF. Valid values:
        # 
        # - **0**: no.
        # - **1**: yes.
        self.is_access_product = is_access_product
        # Specifies whether to maintain persistent connections. Valid values:
        # 
        # - **true**: yes.
        # 
        # - **false**: no.
        self.keepalive = keepalive
        # The number of requests that reuse a persistent connection. Valid values: 60 to 1000. Unit: requests.
        # 
        # > This parameter specifies the number of requests that can reuse a persistent connection after persistent connections are enabled.
        self.keepalive_requests = keepalive_requests
        # The timeout period for idle persistent connections. Valid values: 1 to 60. Default value: 15. Unit: seconds.
        # 
        # > This parameter specifies the idle time after which a reused persistent connection is released.
        self.keepalive_timeout = keepalive_timeout
        # The load balancing algorithm used for back-to-origin routing. Valid values:
        # 
        # - **0**: IP hash algorithm.
        # - **1**: round-robin algorithm.
        # - **2**: least time algorithm.
        # 
        # > This parameter is returned only when **AccessType** is set to **waf-cloud-dns** (which indicates that the domain name is added to WAF by using the CNAME record).
        self.load_balancing = load_balancing
        # The traffic marking field and value of the domain name, which are used to mark the traffic processed by WAF.
        # 
        # > This parameter is returned only when the traffic marking feature is enabled for the domain name.
        self.log_headers = log_headers
        # The read connection timeout period of the WAF cluster. Unit: seconds.
        # 
        # > This parameter is returned only when **AccessType** is set to **waf-cloud-dns** (which indicates that the domain name is added to WAF by using the CNAME record).
        self.read_time = read_time
        # The ID of the resource group to which the WAF instance belongs.
        self.resource_group_id = resource_group_id
        # Specifies whether to retry when WAF fails to forward requests to the origin server. Valid values:
        # 
        # - **true**: yes.
        # 
        # - **false**: no.
        self.retry = retry
        # The custom value of the SNI extension field. An empty value indicates that no custom SNI value is specified, and the value of the **Host** field in the request header is used as the value of the SNI extension field by default.
        # 
        # > This parameter is returned only when **SniStatus** is set to **1** (which indicates that back-to-origin SNI is enabled).
        self.sni_host = sni_host
        # Specifies whether back-to-origin SNI is enabled. Back-to-origin SNI indicates that when WAF forwards client requests to the origin server and performs a TLS handshake with the origin server, WAF specifies the host to be accessed by using the Server Name Indication (SNI) extension field and establishes an HTTPS connection to the host. Valid values:
        # 
        # - **0**: disabled.
        # - **1**: enabled.
        # 
        # > This parameter is returned only when **AccessType** is set to **waf-cloud-dns** (which indicates that the domain name is added to WAF by using the CNAME record) and **HttpsPort** is not empty (which indicates that the domain name uses the HTTPS protocol).
        self.sni_status = sni_status
        # The address of the origin server.
        # 
        # > This parameter is returned only when **AccessType** is set to **waf-cloud-dns** (which indicates that the domain name is added to WAF by using the CNAME record).
        self.source_ips = source_ips
        # The version of the current domain name configuration.
        self.version = version
        # The write connection timeout period of the WAF cluster. Unit: seconds.
        # 
        # > This parameter is returned only when **AccessType** is set to **waf-cloud-dns** (which indicates that the domain name is added to WAF by using the CNAME record).
        self.write_time = write_time

    def validate(self):
        if self.cloud_native_instances:
            for v1 in self.cloud_native_instances:
                 if v1:
                    v1.validate()
        if self.log_headers:
            for v1 in self.log_headers:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.access_header_mode is not None:
            result['AccessHeaderMode'] = self.access_header_mode

        if self.access_headers is not None:
            result['AccessHeaders'] = self.access_headers

        if self.access_type is not None:
            result['AccessType'] = self.access_type

        result['CloudNativeInstances'] = []
        if self.cloud_native_instances is not None:
            for k1 in self.cloud_native_instances:
                result['CloudNativeInstances'].append(k1.to_map() if k1 else None)

        if self.cluster_type is not None:
            result['ClusterType'] = self.cluster_type

        if self.cname is not None:
            result['Cname'] = self.cname

        if self.connection_time is not None:
            result['ConnectionTime'] = self.connection_time

        if self.http_2port is not None:
            result['Http2Port'] = self.http_2port

        if self.http_port is not None:
            result['HttpPort'] = self.http_port

        if self.http_to_user_ip is not None:
            result['HttpToUserIp'] = self.http_to_user_ip

        if self.https_port is not None:
            result['HttpsPort'] = self.https_port

        if self.https_redirect is not None:
            result['HttpsRedirect'] = self.https_redirect

        if self.ip_follow_status is not None:
            result['IpFollowStatus'] = self.ip_follow_status

        if self.is_access_product is not None:
            result['IsAccessProduct'] = self.is_access_product

        if self.keepalive is not None:
            result['Keepalive'] = self.keepalive

        if self.keepalive_requests is not None:
            result['KeepaliveRequests'] = self.keepalive_requests

        if self.keepalive_timeout is not None:
            result['KeepaliveTimeout'] = self.keepalive_timeout

        if self.load_balancing is not None:
            result['LoadBalancing'] = self.load_balancing

        result['LogHeaders'] = []
        if self.log_headers is not None:
            for k1 in self.log_headers:
                result['LogHeaders'].append(k1.to_map() if k1 else None)

        if self.read_time is not None:
            result['ReadTime'] = self.read_time

        if self.resource_group_id is not None:
            result['ResourceGroupId'] = self.resource_group_id

        if self.retry is not None:
            result['Retry'] = self.retry

        if self.sni_host is not None:
            result['SniHost'] = self.sni_host

        if self.sni_status is not None:
            result['SniStatus'] = self.sni_status

        if self.source_ips is not None:
            result['SourceIps'] = self.source_ips

        if self.version is not None:
            result['Version'] = self.version

        if self.write_time is not None:
            result['WriteTime'] = self.write_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccessHeaderMode') is not None:
            self.access_header_mode = m.get('AccessHeaderMode')

        if m.get('AccessHeaders') is not None:
            self.access_headers = m.get('AccessHeaders')

        if m.get('AccessType') is not None:
            self.access_type = m.get('AccessType')

        self.cloud_native_instances = []
        if m.get('CloudNativeInstances') is not None:
            for k1 in m.get('CloudNativeInstances'):
                temp_model = main_models.DescribeDomainResponseBodyDomainCloudNativeInstances()
                self.cloud_native_instances.append(temp_model.from_map(k1))

        if m.get('ClusterType') is not None:
            self.cluster_type = m.get('ClusterType')

        if m.get('Cname') is not None:
            self.cname = m.get('Cname')

        if m.get('ConnectionTime') is not None:
            self.connection_time = m.get('ConnectionTime')

        if m.get('Http2Port') is not None:
            self.http_2port = m.get('Http2Port')

        if m.get('HttpPort') is not None:
            self.http_port = m.get('HttpPort')

        if m.get('HttpToUserIp') is not None:
            self.http_to_user_ip = m.get('HttpToUserIp')

        if m.get('HttpsPort') is not None:
            self.https_port = m.get('HttpsPort')

        if m.get('HttpsRedirect') is not None:
            self.https_redirect = m.get('HttpsRedirect')

        if m.get('IpFollowStatus') is not None:
            self.ip_follow_status = m.get('IpFollowStatus')

        if m.get('IsAccessProduct') is not None:
            self.is_access_product = m.get('IsAccessProduct')

        if m.get('Keepalive') is not None:
            self.keepalive = m.get('Keepalive')

        if m.get('KeepaliveRequests') is not None:
            self.keepalive_requests = m.get('KeepaliveRequests')

        if m.get('KeepaliveTimeout') is not None:
            self.keepalive_timeout = m.get('KeepaliveTimeout')

        if m.get('LoadBalancing') is not None:
            self.load_balancing = m.get('LoadBalancing')

        self.log_headers = []
        if m.get('LogHeaders') is not None:
            for k1 in m.get('LogHeaders'):
                temp_model = main_models.DescribeDomainResponseBodyDomainLogHeaders()
                self.log_headers.append(temp_model.from_map(k1))

        if m.get('ReadTime') is not None:
            self.read_time = m.get('ReadTime')

        if m.get('ResourceGroupId') is not None:
            self.resource_group_id = m.get('ResourceGroupId')

        if m.get('Retry') is not None:
            self.retry = m.get('Retry')

        if m.get('SniHost') is not None:
            self.sni_host = m.get('SniHost')

        if m.get('SniStatus') is not None:
            self.sni_status = m.get('SniStatus')

        if m.get('SourceIps') is not None:
            self.source_ips = m.get('SourceIps')

        if m.get('Version') is not None:
            self.version = m.get('Version')

        if m.get('WriteTime') is not None:
            self.write_time = m.get('WriteTime')

        return self

class DescribeDomainResponseBodyDomainLogHeaders(DaraModel):
    def __init__(
        self,
        k: str = None,
        v: str = None,
    ):
        # The name of the traffic marking field.
        self.k = k
        # The value of the traffic marking field.
        self.v = v

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.k is not None:
            result['k'] = self.k

        if self.v is not None:
            result['v'] = self.v

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('k') is not None:
            self.k = m.get('k')

        if m.get('v') is not None:
            self.v = m.get('v')

        return self

class DescribeDomainResponseBodyDomainCloudNativeInstances(DaraModel):
    def __init__(
        self,
        cloud_native_product_name: str = None,
        ipaddress_list: List[str] = None,
        instance_id: str = None,
        protocol_port_configs: List[main_models.DescribeDomainResponseBodyDomainCloudNativeInstancesProtocolPortConfigs] = None,
        redirection_type_name: str = None,
    ):
        # The type of the cloud service instance. Valid values:
        # 
        # - **SLB**: Classic Load Balancing (CLB) instance.
        # - **ECS**: cloud server ECS instance.
        # - **ALB**: Application Load Balancing (ALB) instance.
        self.cloud_native_product_name = cloud_native_product_name
        # The list of public IP addresses of the cloud service instance.
        self.ipaddress_list = ipaddress_list
        # The ID of the cloud service instance.
        self.instance_id = instance_id
        # The list of protocol and port configurations.
        self.protocol_port_configs = protocol_port_configs
        # The type of the traffic redirection port. Valid values:
        # 
        # - **SLB-L4**: traffic is redirected from a Layer 4 listening port of a Classic Load Balancing (CLB) instance to WAF for protection.
        # - **SLB-L7**: traffic is redirected from a Layer 7 listening port of a CLB instance to WAF for protection.
        # - **ECS**: traffic is redirected from a listening port of a cloud server ECS instance to WAF for protection.
        # - **ALB**: traffic is redirected from an HTTP or HTTPS listening port of an Application Load Balancing (ALB) instance to WAF for protection.
        self.redirection_type_name = redirection_type_name

    def validate(self):
        if self.protocol_port_configs:
            for v1 in self.protocol_port_configs:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cloud_native_product_name is not None:
            result['CloudNativeProductName'] = self.cloud_native_product_name

        if self.ipaddress_list is not None:
            result['IPAddressList'] = self.ipaddress_list

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        result['ProtocolPortConfigs'] = []
        if self.protocol_port_configs is not None:
            for k1 in self.protocol_port_configs:
                result['ProtocolPortConfigs'].append(k1.to_map() if k1 else None)

        if self.redirection_type_name is not None:
            result['RedirectionTypeName'] = self.redirection_type_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CloudNativeProductName') is not None:
            self.cloud_native_product_name = m.get('CloudNativeProductName')

        if m.get('IPAddressList') is not None:
            self.ipaddress_list = m.get('IPAddressList')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        self.protocol_port_configs = []
        if m.get('ProtocolPortConfigs') is not None:
            for k1 in m.get('ProtocolPortConfigs'):
                temp_model = main_models.DescribeDomainResponseBodyDomainCloudNativeInstancesProtocolPortConfigs()
                self.protocol_port_configs.append(temp_model.from_map(k1))

        if m.get('RedirectionTypeName') is not None:
            self.redirection_type_name = m.get('RedirectionTypeName')

        return self

class DescribeDomainResponseBodyDomainCloudNativeInstancesProtocolPortConfigs(DaraModel):
    def __init__(
        self,
        ports: List[int] = None,
        protocol: str = None,
    ):
        # The list of ports.
        self.ports = ports
        # The protocol type. Valid values:
        # - **http**: HTTP.
        # - **https**: HTTPS.
        self.protocol = protocol

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.ports is not None:
            result['Ports'] = self.ports

        if self.protocol is not None:
            result['Protocol'] = self.protocol

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Ports') is not None:
            self.ports = m.get('Ports')

        if m.get('Protocol') is not None:
            self.protocol = m.get('Protocol')

        return self

