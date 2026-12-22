# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ModifyDomainRequest(DaraModel):
    def __init__(
        self,
        access_header_mode: int = None,
        access_headers: str = None,
        access_type: str = None,
        cloud_native_instances: str = None,
        cluster_type: int = None,
        connection_time: int = None,
        domain: str = None,
        http_2port: str = None,
        http_port: str = None,
        http_to_user_ip: int = None,
        https_port: str = None,
        https_redirect: int = None,
        instance_id: str = None,
        ip_follow_status: int = None,
        is_access_product: int = None,
        keepalive: bool = None,
        keepalive_requests: int = None,
        keepalive_timeout: int = None,
        load_balancing: int = None,
        log_headers: str = None,
        read_time: int = None,
        region_id: str = None,
        resource_group_id: str = None,
        retry: bool = None,
        sni_host: str = None,
        sni_status: int = None,
        source_ips: str = None,
        write_time: int = None,
    ):
        # The method that WAF uses to obtain the actual IP address of the client. Valid values:
        # 
        # - **0** (default): WAF reads the first value of the X-Forwarded-For (XFF) header field as the client IP address.
        # - **1**: WAF reads the value of a custom header field that you specify as the client IP address.
        # 
        # > This parameter is required only when **IsAccessProduct** is set to **1**, which indicates that a Layer 7 proxy is configured in front of WAF.
        self.access_header_mode = access_header_mode
        # The list of custom header fields used to obtain the client IP address. Specify the fields in the `["header1","header2",...]` format.
        # 
        # > This parameter is required only when **AccessHeaderMode** is set to **1**, which indicates that WAF reads the value of a custom header field that you specify as the client IP address.
        self.access_headers = access_headers
        # The access mode of the domain name. Valid values:
        # 
        # - **waf-cloud-dns** (default): CNAME record mode.
        # 
        # - **waf-cloud-native**: transparent proxy mode.
        self.access_type = access_type
        # The list of server and port configurations for transparent proxy mode. The value is a string that represents a JSON array. Each element in the JSON array is a struct that contains the following fields:
        # 
        # - **ProtocolPortConfigs**: JSON array | Required | The list of protocol and port configurations. Each element in the JSON array is a struct that contains the following fields:
        #     - **Ports**: Array | Required | The list of ports. Specify the ports in the `[port1,port2,...]` format.
        #     - **Protocol**: String | Required | The protocol type. Valid values: **http** and **https**.
        # - **CloudNativeProductName**: String | Required | The type of the cloud service instance. Valid values: **ECS**, **SLB**, and **ALB**.
        # - **RedirectionTypeName**: String | Required | The type of the traffic redirection port. Valid values: **ECS** (ECS port), **SLB-L4** (Layer 4 SLB port), **SLB-L7** (Layer 7 SLB port), and **ALB** (ALB port).
        # - **InstanceId**: String | Required | The ID of the cloud service instance.
        # - **IPAddressList**: Array | Required | The list of public IP addresses of the cloud service instance. Specify the IP addresses in the `["ip1","ip2",...]` format.
        # 
        # > This parameter is required only when **AccessType** is set to **waf-cloud-native**, which indicates that the domain name is added to WAF in transparent proxy mode.
        self.cloud_native_instances = cloud_native_instances
        # The type of the WAF protection cluster. Valid values:
        # 
        # - **0** (default): physical cluster.
        # - **1**: virtual cluster, which is a WAF exclusive cluster.
        # 
        # > This parameter is required only when **AccessType** is set to **waf-cloud-dns**, which indicates that the domain name is added to WAF in CNAME record mode.
        self.cluster_type = cluster_type
        # The connection timeout period for the WAF exclusive cluster. Unit: seconds.
        # 
        # > This parameter is required only when **AccessType** is set to **waf-cloud-dns**, which indicates that the domain name is added to WAF in CNAME record mode, and **ClusterType** is set to **1**, which indicates that a WAF exclusive cluster is used.
        self.connection_time = connection_time
        # The domain name to be managed.
        # 
        # > You can call the [DescribeDomainNames](https://help.aliyun.com/document_detail/86373.html) operation to query all domain names that are added to WAF for protection.
        # 
        # This parameter is required.
        self.domain = domain
        # The list of HTTP/2 ports. Specify the ports in the `[port1,port2,...]` format.
        # 
        # > This parameter is required only when **AccessType** is set to **waf-cloud-dns**, which indicates that the domain name is added to WAF in CNAME record mode, and **HttpsPort** is not empty, which indicates that the domain name uses the HTTPS protocol.
        self.http_2port = http_2port
        # The list of HTTP ports. Specify the ports in the `[port1,port2,...]` format.
        # 
        # > This parameter is required only when **AccessType** is set to **waf-cloud-dns**, which indicates that the domain name is added to WAF in CNAME record mode. If you specify this parameter, the domain name uses the HTTP protocol. **HttpPort** and **HttpsPort** cannot be left empty at the same time.
        self.http_port = http_port
        # Specifies whether to enable HTTP back-to-origin routing. After this feature is enabled, HTTPS requests are forwarded to the origin server over HTTP. The default back-to-origin port is 80. Valid values:
        # 
        # - **0** (default): disables HTTP back-to-origin routing.
        # - **1**: enables HTTP back-to-origin routing.
        # 
        # > This parameter is required only when **AccessType** is set to **waf-cloud-dns**, which indicates that the domain name is added to WAF in CNAME record mode, and **HttpsPort** is not empty, which indicates that the domain name uses the HTTPS protocol.
        self.http_to_user_ip = http_to_user_ip
        # The list of HTTPS ports. Specify the ports in the `[port1,port2,...]` format.
        # 
        # > This parameter is required only when **AccessType** is set to **waf-cloud-dns**, which indicates that the domain name is added to WAF in CNAME record mode. If you specify this parameter, the domain name uses the HTTPS protocol. **HttpPort** and **HttpsPort** cannot be left empty at the same time.
        self.https_port = https_port
        # Specifies whether to enable forced HTTPS redirection. After this feature is enabled, HTTP requests from clients are forcibly redirected to HTTPS requests. The default redirection port is 443. Valid values:
        # 
        # - **0** (default): disables forced HTTPS redirection.
        # - **1**: enables forced HTTPS redirection.
        # 
        # > This parameter is required only when **AccessType** is set to **waf-cloud-dns**, which indicates that the domain name is added to WAF in CNAME record mode, and **HttpsPort** is not empty, which indicates that the domain name uses the HTTPS protocol.
        self.https_redirect = https_redirect
        # The ID of the WAF instance.
        # 
        # > You can call the [DescribeInstanceInfo](https://help.aliyun.com/document_detail/140857.html) operation to query the ID of the current WAF instance.
        # 
        # This parameter is required.
        self.instance_id = instance_id
        # Specifies whether to enable the IPv4/IPv6 back-to-origin protocol follow feature when the origin server addresses include both IPv4 and IPv6 addresses. After this feature is enabled, WAF forwards requests from IPv4 addresses to IPv4 origin servers and requests from IPv6 addresses to IPv6 origin servers. Valid values:
        # 
        # - **0** (default): disabled.
        # - **1**: enabled.
        # 
        # > This parameter is required only when **AccessType** is set to **waf-cloud-dns**, which indicates that the domain name is added to WAF in CNAME record mode.
        self.ip_follow_status = ip_follow_status
        # Specifies whether a Layer 7 proxy, such as Anti-DDoS Pro or CDN, is configured in front of WAF for the domain name. This indicates whether client traffic is forwarded by another Layer 7 proxy before it reaches WAF. Valid values:
        # 
        # - **0**: no.
        # - **1**: yes.
        # 
        # This parameter is required.
        self.is_access_product = is_access_product
        # Specifies whether to keep persistent connections alive. Valid values:
        # 
        # - **true** (default): keeps persistent connections alive.
        # 
        # - **false**: does not keep persistent connections alive.
        self.keepalive = keepalive
        # The number of requests that can be reused over a persistent connection. Valid values: 60 to 1000. Unit: requests.
        # 
        # > This parameter specifies the number of requests that can be reused over a persistent connection after persistent connections are enabled.
        self.keepalive_requests = keepalive_requests
        # The timeout period for idle persistent connections. Valid values: 1 to 60. Default value: 15. Unit: seconds.
        # 
        # > This parameter specifies the period of time after which an idle persistent connection is released.
        self.keepalive_timeout = keepalive_timeout
        # The load balancing algorithm used for back-to-origin routing. Valid values:
        # 
        # - **0**: IP hash.
        # - **1**: Round-robin.
        # - **2**: Least time.
        # 
        # > This parameter is required only when **AccessType** is set to **waf-cloud-dns**, which indicates that the domain name is added to WAF in CNAME record mode.
        self.load_balancing = load_balancing
        # The traffic marking field and value for the domain name, which are used to mark the traffic processed by WAF.
        # 
        # The value of this parameter is in the `[{"k":"_key_","v":"_value_"}]` format. `_key_` specifies the custom request header field, and `_value_` specifies the value of the field.
        # 
        # By specifying a custom request header field and its value, WAF automatically adds the specified custom field and value to the request header as a traffic mark when the access traffic of the domain name passes through WAF. This facilitates statistics collection by backend services.
        # 
        # > If the custom header field already exists in the request, the system overwrites the value of the custom field in the request with the specified traffic mark value.
        self.log_headers = log_headers
        # The read connection timeout period for the WAF exclusive cluster. Unit: seconds.
        # 
        # > This parameter is required only when **AccessType** is set to **waf-cloud-dns**, which indicates that the domain name is added to WAF in CNAME record mode, and **ClusterType** is set to **1**, which indicates that a WAF exclusive cluster is used.
        self.read_time = read_time
        # The region where the WAF instance resides. Valid values:
        # 
        # - **cn-hangzhou**: the Chinese mainland.
        # 
        # - **ap-southeast-1**: outside the Chinese mainland.
        self.region_id = region_id
        # The ID of the resource group to which the WAF instance belongs in Resource Management.
        # 
        # If you do not specify this parameter, the default resource group is used.
        self.resource_group_id = resource_group_id
        # Specifies whether to retry when WAF fails to forward requests to the origin server. Valid values:
        # 
        # - **true** (default): retries.
        # 
        # - **false**: does not retry.
        self.retry = retry
        # The custom value of the SNI extension field. If you do not specify this parameter, the value of the **Host** field in the request header is used as the value of the SNI extension field by default.
        # 
        # In most cases, you do not need to customize the SNI value unless your business has special configuration requirements and you want WAF to use an SNI value that is different from the actual request host in back-to-origin requests. This parameter specifies the custom SNI value.
        # 
        # > This parameter is required only when **SniStatus** is set to **1**, which indicates that back-to-origin SNI is enabled.
        self.sni_host = sni_host
        # Specifies whether to enable back-to-origin SNI. Back-to-origin SNI means that when WAF forwards client requests to the origin server and performs a TLS handshake with the origin server, WAF specifies the host to be accessed by using the Server Name Indication (SNI) extension field and establishes an HTTPS connection to the host. If your origin server has multiple virtual hosts that correspond to different domain names, you must enable back-to-origin SNI. Valid values:
        # - **0**: disables back-to-origin SNI.
        # - **1**: enables back-to-origin SNI.
        # 
        # By default, back-to-origin SNI is disabled for WAF instances in the Chinese mainland and enabled for WAF instances outside the Chinese mainland.
        # 
        # > This parameter is required only when **AccessType** is set to **waf-cloud-dns**, which indicates that the domain name is added to WAF in CNAME record mode, and **HttpsPort** is not empty, which indicates that the domain name uses the HTTPS protocol.
        self.sni_status = sni_status
        # The IP addresses of the origin server or the back-to-origin domain name for the domain name. You can specify only one of the following items:
        # 
        # - To specify the IP addresses of the origin server, use the `["ip1","ip2",...]` format. You can add up to 20 IP addresses.
        # - To specify the back-to-origin domain name, use the `["domain"]` format. You can specify only one domain name.
        # 
        # > This parameter is required only when **AccessType** is set to **waf-cloud-dns**, which indicates that the domain name is added to WAF in CNAME record mode.
        self.source_ips = source_ips
        # The write connection timeout period for the WAF exclusive cluster. Unit: seconds.
        # 
        # > This parameter is required only when **AccessType** is set to **waf-cloud-dns**, which indicates that the domain name is added to WAF in CNAME record mode, and **ClusterType** is set to **1**, which indicates that a WAF exclusive cluster is used.
        self.write_time = write_time

    def validate(self):
        pass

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

        if self.cloud_native_instances is not None:
            result['CloudNativeInstances'] = self.cloud_native_instances

        if self.cluster_type is not None:
            result['ClusterType'] = self.cluster_type

        if self.connection_time is not None:
            result['ConnectionTime'] = self.connection_time

        if self.domain is not None:
            result['Domain'] = self.domain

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

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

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

        if self.log_headers is not None:
            result['LogHeaders'] = self.log_headers

        if self.read_time is not None:
            result['ReadTime'] = self.read_time

        if self.region_id is not None:
            result['RegionId'] = self.region_id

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

        if m.get('CloudNativeInstances') is not None:
            self.cloud_native_instances = m.get('CloudNativeInstances')

        if m.get('ClusterType') is not None:
            self.cluster_type = m.get('ClusterType')

        if m.get('ConnectionTime') is not None:
            self.connection_time = m.get('ConnectionTime')

        if m.get('Domain') is not None:
            self.domain = m.get('Domain')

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

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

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

        if m.get('LogHeaders') is not None:
            self.log_headers = m.get('LogHeaders')

        if m.get('ReadTime') is not None:
            self.read_time = m.get('ReadTime')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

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

        if m.get('WriteTime') is not None:
            self.write_time = m.get('WriteTime')

        return self

