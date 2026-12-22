# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_waf_openapi20211001 import models as main_models
from darabonba.model import DaraModel

class CreateDomainRequest(DaraModel):
    def __init__(
        self,
        access_type: str = None,
        domain: str = None,
        dry_run: bool = None,
        instance_id: str = None,
        listen: main_models.CreateDomainRequestListen = None,
        redirect: main_models.CreateDomainRequestRedirect = None,
        region_id: str = None,
        resource_manager_resource_group_id: str = None,
        tag: List[main_models.CreateDomainRequestTag] = None,
    ):
        # The access type of the WAF instance. Valid values:
        # 
        # - **share** (default): CNAME access.
        # 
        # - **hybrid_cloud_cname**: hybrid cloud CNAME access.
        # 
        # > If the value is **share**, or the value is **hybrid_cloud_cname** and public cloud disaster recovery is enabled, you must first invoke the [DescribeVerifyContent](https://help.aliyun.com/document_detail/2985193.html) and [VerifyDomainOwner](https://help.aliyun.com/document_detail/2985192.html) operations to authenticate the domain name ownership. If the website config is added to a region in the Chinese mainland, it must also have an ICP filing.
        # >
        # > If the value is **hybrid_cloud_cname** and public cloud disaster recovery is disabled, you do not need to authenticate the domain name ownership and can directly invoke this operation.
        self.access_type = access_type
        # The domain name.
        # 
        # This parameter is required.
        self.domain = domain
        # Specifies whether to enable the dry run mode. If this parameter is not specified, a regular request is sent. Valid values:
        # - **true**: Sends a dry run request to check whether the request meets the execution conditions without performing the specified operation. If the dry run fails, the corresponding error code is returned. If the dry run succeeds, the error code Waf.Pullin.DryRunOperation is returned.
        # - **false**: Sends a regular request and performs the specified operation after the check succeeds.
        self.dry_run = dry_run
        # The ID of the WAF instance.
        # > You can call the [DescribeInstance](https://help.aliyun.com/document_detail/433756.html) operation to query the ID of the current WAF instance.
        # 
        # This parameter is required.
        self.instance_id = instance_id
        # The listener configuration.
        # 
        # This parameter is required.
        self.listen = listen
        # The forwarding configuration.
        # 
        # This parameter is required.
        self.redirect = redirect
        # The region where the WAF instance resides. Valid values:
        # 
        # - **cn-hangzhou**: the Chinese mainland.
        # 
        # - **ap-southeast-1**: outside the Chinese mainland.
        # 
        # This parameter is required.
        self.region_id = region_id
        # The ID of the Alibaba Cloud resource group.
        self.resource_manager_resource_group_id = resource_manager_resource_group_id
        # The list of tags. You can specify up to 20 tags.
        self.tag = tag

    def validate(self):
        if self.listen:
            self.listen.validate()
        if self.redirect:
            self.redirect.validate()
        if self.tag:
            for v1 in self.tag:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.access_type is not None:
            result['AccessType'] = self.access_type

        if self.domain is not None:
            result['Domain'] = self.domain

        if self.dry_run is not None:
            result['DryRun'] = self.dry_run

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.listen is not None:
            result['Listen'] = self.listen.to_map()

        if self.redirect is not None:
            result['Redirect'] = self.redirect.to_map()

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.resource_manager_resource_group_id is not None:
            result['ResourceManagerResourceGroupId'] = self.resource_manager_resource_group_id

        result['Tag'] = []
        if self.tag is not None:
            for k1 in self.tag:
                result['Tag'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccessType') is not None:
            self.access_type = m.get('AccessType')

        if m.get('Domain') is not None:
            self.domain = m.get('Domain')

        if m.get('DryRun') is not None:
            self.dry_run = m.get('DryRun')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('Listen') is not None:
            temp_model = main_models.CreateDomainRequestListen()
            self.listen = temp_model.from_map(m.get('Listen'))

        if m.get('Redirect') is not None:
            temp_model = main_models.CreateDomainRequestRedirect()
            self.redirect = temp_model.from_map(m.get('Redirect'))

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('ResourceManagerResourceGroupId') is not None:
            self.resource_manager_resource_group_id = m.get('ResourceManagerResourceGroupId')

        self.tag = []
        if m.get('Tag') is not None:
            for k1 in m.get('Tag'):
                temp_model = main_models.CreateDomainRequestTag()
                self.tag.append(temp_model.from_map(k1))

        return self

class CreateDomainRequestTag(DaraModel):
    def __init__(
        self,
        key: str = None,
        value: str = None,
    ):
        # The tag key.
        self.key = key
        # The tag value.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.key is not None:
            result['Key'] = self.key

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Key') is not None:
            self.key = m.get('Key')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class CreateDomainRequestRedirect(DaraModel):
    def __init__(
        self,
        backend_config: List[main_models.CreateDomainRequestRedirectBackendConfig] = None,
        backend_ports: List[main_models.CreateDomainRequestRedirectBackendPorts] = None,
        backends: List[str] = None,
        backup_backends: List[str] = None,
        cname_enabled: bool = None,
        connect_timeout: int = None,
        focus_http_backend: bool = None,
        http_2origin: bool = None,
        http_2origin_max_concurrency: int = None,
        keepalive: bool = None,
        keepalive_requests: int = None,
        keepalive_timeout: int = None,
        loadbalance: str = None,
        max_body_size: int = None,
        proxy_protocol: bool = None,
        read_timeout: int = None,
        request_headers: List[main_models.CreateDomainRequestRedirectRequestHeaders] = None,
        retry: bool = None,
        routing_rules: str = None,
        sni_enabled: bool = None,
        sni_host: str = None,
        wlproxy_client_ip: bool = None,
        web_server_type: bool = None,
        write_timeout: int = None,
        xclient_ip: bool = None,
        xtrue_ip: bool = None,
        xff_proto: bool = None,
    ):
        # The custom back-to-origin configuration.
        self.backend_config = backend_config
        # The custom port configuration.
        self.backend_ports = backend_ports
        # The IP addresses of the origin servers or the back-to-origin domain names for the domain name.
        self.backends = backends
        # The IP addresses of the secondary origin servers or the secondary back-to-origin domain names for the domain name.
        self.backup_backends = backup_backends
        # Specifies whether to enable public cloud disaster recovery. Valid values:
        # 
        # - **true**: enables public cloud disaster recovery.
        # 
        # - **false** (default): disables public cloud disaster recovery.
        self.cname_enabled = cname_enabled
        # The connection timeout period. Unit: seconds.
        # Valid values: 1 to 3600.
        # Default value: 5.
        self.connect_timeout = connect_timeout
        # Specifies whether to enable force back-to-origin over HTTP. This parameter is used only when **HttpsPorts** is not empty, which indicates that the domain name uses the HTTPS protocol. Valid values:
        # 
        # - **true**: enables force back-to-origin over HTTP.
        # 
        # - **false**: disables force back-to-origin over HTTP.
        self.focus_http_backend = focus_http_backend
        # Specifies whether to enable back-to-origin over HTTP/2. Valid values:
        # 
        # - **true**: enables back-to-origin over HTTP/2.
        # 
        # - **false**: disables back-to-origin over HTTP/2.
        self.http_2origin = http_2origin
        # The maximum number of concurrent connections for back-to-origin over HTTP/2. Valid values: 1 to 512. Default value: 128. Unit: connections.
        self.http_2origin_max_concurrency = http_2origin_max_concurrency
        # Specifies whether to keep persistent connections alive. Valid values:
        # 
        # - **true** (default): keeps persistent connections alive.
        # 
        # - **false**: does not keep persistent connections alive.
        self.keepalive = keepalive
        # The number of requests that reuse a persistent connection. Valid values: 60 to 1000. Default value: 1000. Unit: requests.
        # 
        # > The number of requests that can reuse a persistent connection after persistent connections are enabled.
        self.keepalive_requests = keepalive_requests
        # The timeout period for idle persistent connections. Valid values: 1 to 60. Default value: 15. Unit: seconds.
        # 
        # > The duration after which an idle reused persistent connection is released.
        self.keepalive_timeout = keepalive_timeout
        # The load balancing algorithm used for back-to-origin requests. Valid values:
        # 
        # - **iphash**: the IP hash algorithm.
        # 
        # - **roundRobin**: the round-robin algorithm.
        # 
        # - **leastTime**: the least time algorithm. This value is available only when **ProtectionResource** is set to **gslb**, which indicates that intelligent load balancing of a shared cluster is used.
        # 
        # This parameter is required.
        self.loadbalance = loadbalance
        # The maximum request body size. Valid values: 2 to 10. Default value: 2. Unit: GB.
        # > This parameter is supported only by the Ultimate Edition.
        self.max_body_size = max_body_size
        # Specifies whether the feature to preserve the originating IP address of the client is enabled.
        # - **true**: The feature is enabled. After it is enabled, backend services can view the originating IP address of the client.
        # - **false**: The feature is disabled.
        self.proxy_protocol = proxy_protocol
        # The read timeout period. Unit: seconds.
        # Valid values: 1 to 3600.
        # Default value: 120.
        self.read_timeout = read_timeout
        # The traffic marking fields and values for the domain name, which are used to mark the traffic processed by WAF.
        # 
        # By specifying custom request header fields and their corresponding values, WAF automatically adds the specified custom field values to the request headers as traffic marks when the access traffic of the domain name passes through WAF. This facilitates the collection of related information by backend services.
        self.request_headers = request_headers
        # Specifies whether to retry when WAF fails to forward requests to the origin server. Valid values:
        # 
        # - **true** (default): retries.
        # 
        # - **false**: does not retry.
        self.retry = retry
        # The hybrid cloud forwarding rules. The value is a string transformed from a JSON array. Each element in the JSON array is a struct that contains the following fields:
        # - **rs**: Array | The list of back-to-origin IP addresses or back-to-origin CNAMEs.
        # 
        # - **backupRs**: Array | The list of secondary back-to-origin IP addresses or secondary back-to-origin CNAMEs. This field is required. An empty array [] indicates that no secondary addresses are configured.
        # 
        # - **location**: String | The name of the protection node.
        # 
        # - **locationId**: Long | The ID of the protection node.
        self.routing_rules = routing_rules
        # Specifies whether to enable back-to-origin Server Name Indication (SNI). This parameter is used only when **HttpsPorts** is not empty, which indicates that the domain name uses the HTTPS protocol. Valid values:
        # 
        # - **true**: enables back-to-origin SNI.
        # 
        # - **false** (default): disables back-to-origin SNI.
        self.sni_enabled = sni_enabled
        # The value of the custom SNI extension field. If you do not specify this parameter, the value of the **Host** field in the request header is used as the value of the SNI extension field by default.
        # In most cases, you do not need to customize the SNI unless your business has special configuration requirements and you want WAF to use an SNI that is different from the actual request Host in back-to-origin requests, which is the custom SNI specified here.
        # 
        # > This parameter is required only when **SniEnabled** is set to **true**, which indicates that back-to-origin SNI is enabled.
        self.sni_host = sni_host
        # Specifies whether to allow WAF to overwrite the WL-Proxy-Client-IP header. Valid values:
        # 
        # - **true** (default): allows WAF to overwrite the header.
        # 
        # - **false**: does not allow WAF to overwrite the header.
        self.wlproxy_client_ip = wlproxy_client_ip
        # Specifies whether to allow WAF to overwrite the Web-Server-Type header. Valid values:
        # 
        # - **true** (default): allows WAF to overwrite the header.
        # 
        # - **false**: does not allow WAF to overwrite the header.
        self.web_server_type = web_server_type
        # The write timeout period. Unit: seconds.
        # Valid values: 1 to 3600.
        # Default value: 120.
        self.write_timeout = write_timeout
        # Specifies whether to allow WAF to overwrite the X-Client-IP header. Valid values:
        # 
        # - **true** (default): allows WAF to overwrite the header.
        # 
        # - **false**: does not allow WAF to overwrite the header.
        self.xclient_ip = xclient_ip
        # Specifies whether to allow WAF to overwrite the X-True-IP header. Valid values:
        # 
        # - **true** (default): allows WAF to overwrite the header.
        # 
        # - **false**: does not allow WAF to overwrite the header.
        self.xtrue_ip = xtrue_ip
        # Specifies whether to pass the WAF protocol by using the X-Forwarded-Proto header. Valid values:
        # 
        # - **true** (default): passes the WAF protocol.
        # 
        # - **false**: does not pass the WAF protocol.
        self.xff_proto = xff_proto

    def validate(self):
        if self.backend_config:
            for v1 in self.backend_config:
                 if v1:
                    v1.validate()
        if self.backend_ports:
            for v1 in self.backend_ports:
                 if v1:
                    v1.validate()
        if self.request_headers:
            for v1 in self.request_headers:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['BackendConfig'] = []
        if self.backend_config is not None:
            for k1 in self.backend_config:
                result['BackendConfig'].append(k1.to_map() if k1 else None)

        result['BackendPorts'] = []
        if self.backend_ports is not None:
            for k1 in self.backend_ports:
                result['BackendPorts'].append(k1.to_map() if k1 else None)

        if self.backends is not None:
            result['Backends'] = self.backends

        if self.backup_backends is not None:
            result['BackupBackends'] = self.backup_backends

        if self.cname_enabled is not None:
            result['CnameEnabled'] = self.cname_enabled

        if self.connect_timeout is not None:
            result['ConnectTimeout'] = self.connect_timeout

        if self.focus_http_backend is not None:
            result['FocusHttpBackend'] = self.focus_http_backend

        if self.http_2origin is not None:
            result['Http2Origin'] = self.http_2origin

        if self.http_2origin_max_concurrency is not None:
            result['Http2OriginMaxConcurrency'] = self.http_2origin_max_concurrency

        if self.keepalive is not None:
            result['Keepalive'] = self.keepalive

        if self.keepalive_requests is not None:
            result['KeepaliveRequests'] = self.keepalive_requests

        if self.keepalive_timeout is not None:
            result['KeepaliveTimeout'] = self.keepalive_timeout

        if self.loadbalance is not None:
            result['Loadbalance'] = self.loadbalance

        if self.max_body_size is not None:
            result['MaxBodySize'] = self.max_body_size

        if self.proxy_protocol is not None:
            result['ProxyProtocol'] = self.proxy_protocol

        if self.read_timeout is not None:
            result['ReadTimeout'] = self.read_timeout

        result['RequestHeaders'] = []
        if self.request_headers is not None:
            for k1 in self.request_headers:
                result['RequestHeaders'].append(k1.to_map() if k1 else None)

        if self.retry is not None:
            result['Retry'] = self.retry

        if self.routing_rules is not None:
            result['RoutingRules'] = self.routing_rules

        if self.sni_enabled is not None:
            result['SniEnabled'] = self.sni_enabled

        if self.sni_host is not None:
            result['SniHost'] = self.sni_host

        if self.wlproxy_client_ip is not None:
            result['WLProxyClientIp'] = self.wlproxy_client_ip

        if self.web_server_type is not None:
            result['WebServerType'] = self.web_server_type

        if self.write_timeout is not None:
            result['WriteTimeout'] = self.write_timeout

        if self.xclient_ip is not None:
            result['XClientIp'] = self.xclient_ip

        if self.xtrue_ip is not None:
            result['XTrueIp'] = self.xtrue_ip

        if self.xff_proto is not None:
            result['XffProto'] = self.xff_proto

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.backend_config = []
        if m.get('BackendConfig') is not None:
            for k1 in m.get('BackendConfig'):
                temp_model = main_models.CreateDomainRequestRedirectBackendConfig()
                self.backend_config.append(temp_model.from_map(k1))

        self.backend_ports = []
        if m.get('BackendPorts') is not None:
            for k1 in m.get('BackendPorts'):
                temp_model = main_models.CreateDomainRequestRedirectBackendPorts()
                self.backend_ports.append(temp_model.from_map(k1))

        if m.get('Backends') is not None:
            self.backends = m.get('Backends')

        if m.get('BackupBackends') is not None:
            self.backup_backends = m.get('BackupBackends')

        if m.get('CnameEnabled') is not None:
            self.cname_enabled = m.get('CnameEnabled')

        if m.get('ConnectTimeout') is not None:
            self.connect_timeout = m.get('ConnectTimeout')

        if m.get('FocusHttpBackend') is not None:
            self.focus_http_backend = m.get('FocusHttpBackend')

        if m.get('Http2Origin') is not None:
            self.http_2origin = m.get('Http2Origin')

        if m.get('Http2OriginMaxConcurrency') is not None:
            self.http_2origin_max_concurrency = m.get('Http2OriginMaxConcurrency')

        if m.get('Keepalive') is not None:
            self.keepalive = m.get('Keepalive')

        if m.get('KeepaliveRequests') is not None:
            self.keepalive_requests = m.get('KeepaliveRequests')

        if m.get('KeepaliveTimeout') is not None:
            self.keepalive_timeout = m.get('KeepaliveTimeout')

        if m.get('Loadbalance') is not None:
            self.loadbalance = m.get('Loadbalance')

        if m.get('MaxBodySize') is not None:
            self.max_body_size = m.get('MaxBodySize')

        if m.get('ProxyProtocol') is not None:
            self.proxy_protocol = m.get('ProxyProtocol')

        if m.get('ReadTimeout') is not None:
            self.read_timeout = m.get('ReadTimeout')

        self.request_headers = []
        if m.get('RequestHeaders') is not None:
            for k1 in m.get('RequestHeaders'):
                temp_model = main_models.CreateDomainRequestRedirectRequestHeaders()
                self.request_headers.append(temp_model.from_map(k1))

        if m.get('Retry') is not None:
            self.retry = m.get('Retry')

        if m.get('RoutingRules') is not None:
            self.routing_rules = m.get('RoutingRules')

        if m.get('SniEnabled') is not None:
            self.sni_enabled = m.get('SniEnabled')

        if m.get('SniHost') is not None:
            self.sni_host = m.get('SniHost')

        if m.get('WLProxyClientIp') is not None:
            self.wlproxy_client_ip = m.get('WLProxyClientIp')

        if m.get('WebServerType') is not None:
            self.web_server_type = m.get('WebServerType')

        if m.get('WriteTimeout') is not None:
            self.write_timeout = m.get('WriteTimeout')

        if m.get('XClientIp') is not None:
            self.xclient_ip = m.get('XClientIp')

        if m.get('XTrueIp') is not None:
            self.xtrue_ip = m.get('XTrueIp')

        if m.get('XffProto') is not None:
            self.xff_proto = m.get('XffProto')

        return self

class CreateDomainRequestRedirectRequestHeaders(DaraModel):
    def __init__(
        self,
        key: str = None,
        value: str = None,
    ):
        # The specified custom request header field.
        self.key = key
        # The value set for the custom request header field.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.key is not None:
            result['Key'] = self.key

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Key') is not None:
            self.key = m.get('Key')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class CreateDomainRequestRedirectBackendPorts(DaraModel):
    def __init__(
        self,
        backend_port: int = None,
        listen_port: int = None,
        protocol: str = None,
    ):
        # The back-to-origin port.
        self.backend_port = backend_port
        # The listening port.
        self.listen_port = listen_port
        # The protocol of the listening port. Valid values:
        # 
        # - **http**: The protocol of the listening port is HTTP.
        # 
        # - **https**: The protocol of the listening port is HTTPS.
        self.protocol = protocol

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.backend_port is not None:
            result['BackendPort'] = self.backend_port

        if self.listen_port is not None:
            result['ListenPort'] = self.listen_port

        if self.protocol is not None:
            result['Protocol'] = self.protocol

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BackendPort') is not None:
            self.backend_port = m.get('BackendPort')

        if m.get('ListenPort') is not None:
            self.listen_port = m.get('ListenPort')

        if m.get('Protocol') is not None:
            self.protocol = m.get('Protocol')

        return self

class CreateDomainRequestRedirectBackendConfig(DaraModel):
    def __init__(
        self,
        backend: str = None,
        weight: int = None,
    ):
        # The origin server.
        self.backend = backend
        # The weight.
        self.weight = weight

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.backend is not None:
            result['Backend'] = self.backend

        if self.weight is not None:
            result['Weight'] = self.weight

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Backend') is not None:
            self.backend = m.get('Backend')

        if m.get('Weight') is not None:
            self.weight = m.get('Weight')

        return self

class CreateDomainRequestListen(DaraModel):
    def __init__(
        self,
        cert_id: str = None,
        cipher_suite: int = None,
        custom_ciphers: List[str] = None,
        enable_tlsv_3: bool = None,
        exclusive_ip: bool = None,
        focus_https: bool = None,
        hsts_include_sub_domain: bool = None,
        hsts_max_age: int = None,
        hsts_preload: bool = None,
        http_2enabled: bool = None,
        http_ports: List[int] = None,
        https_ports: List[int] = None,
        ipv_6enabled: bool = None,
        protection_resource: str = None,
        sm2access_only: bool = None,
        sm2cert_id: str = None,
        sm2enabled: bool = None,
        tlsversion: str = None,
        xff_header_mode: int = None,
        xff_headers: List[str] = None,
    ):
        # The ID of the certificate to be added. This parameter is used only when **HttpsPorts** is not empty, which indicates that the domain name uses the HTTPS protocol.
        self.cert_id = cert_id
        # The type of cipher suite to be added. This parameter is used only when **HttpsPorts** is not empty, which indicates that the domain name uses the HTTPS protocol. Valid values:
        # 
        # - **1**: adds all cipher suites.
        # 
        # - **2**: adds strong cipher suites. This value is available only when **TLSVersion** is set to **tlsv1.2**.
        # 
        # - **99**: adds custom cipher suites. This value is available only when **TLSVersion** is not set to **tlsv1.3**.
        self.cipher_suite = cipher_suite
        # The custom cipher suites to be added.
        self.custom_ciphers = custom_ciphers
        # Specifies whether to support TLS 1.3. Valid values:
        # 
        # - **true**: supports TLS 1.3.
        # 
        # - **false**: does not support TLS 1.3.
        # 
        # > This parameter is used only when HttpsPorts is not empty, which indicates that the domain name uses the HTTPS protocol. When TLSVersion is set to tlsv1.3, this value must be set to true.
        self.enable_tlsv_3 = enable_tlsv_3
        # Specifies whether to enable an exclusive IP address. This parameter is used only when **IPv6Enabled** is set to **false**, which indicates that IPv6 is disabled, and **ProtectionResource** is set to **share**, which indicates that a shared cluster is used. Valid values:
        # 
        # - **true**: enables an exclusive IP address.
        # 
        # - **false** (default): disables an exclusive IP address.
        self.exclusive_ip = exclusive_ip
        # Specifies whether to enable force redirect to HTTPS. This parameter is used only when HttpsPorts is not empty, which indicates that the domain name uses the HTTPS protocol, and HttpPorts is empty, which indicates that the domain name does not use the HTTP protocol. Valid values:
        # 
        # - **true**: enables force redirect to HTTPS.
        # 
        # - **false**: disables force redirect to HTTPS.
        self.focus_https = focus_https
        # Specifies whether HTTP Strict Transport Security (HSTS) includes subdomains. Valid values:
        # 
        # - **true**: enabled.
        # 
        # - **false**: disabled.
        self.hsts_include_sub_domain = hsts_include_sub_domain
        # The expiration time of HSTS, in seconds.
        self.hsts_max_age = hsts_max_age
        # Specifies whether to enable HSTS preload. Default value: disabled. Valid values:
        # - true: enabled.
        # - false: disabled.
        self.hsts_preload = hsts_preload
        # Specifies whether to enable HTTP/2. This parameter is used only when **HttpsPorts** is not empty, which indicates that the domain name uses the HTTPS protocol. Valid values:
        # 
        # - **true**: enables HTTP/2.
        # 
        # - **false** (default): disables HTTP/2.
        self.http_2enabled = http_2enabled
        # The HTTP listening ports.
        self.http_ports = http_ports
        # The HTTPS listening ports.
        self.https_ports = https_ports
        # Specifies whether to enable IPv6. Valid values:
        # 
        # - **true**: enables IPv6.
        # 
        # - **false** (default): disables IPv6.
        self.ipv_6enabled = ipv_6enabled
        # The type of protection resource to use. Valid values:
        # 
        # - **share** (default): uses a shared cluster.
        # 
        # - **gslb**: uses intelligent load balancing of a shared cluster.
        self.protection_resource = protection_resource
        # Specifies whether to allow access only from SM2 clients. This parameter is used only when SM2Enabled is set to true. Valid values:
        # 
        # - true: allows access only from SM2 clients.
        # 
        # - false: allows access from both SM2 and non-SM2 clients.
        self.sm2access_only = sm2access_only
        # The ID of the SM2 certificate to be added. This parameter is used only when SM2Enabled is set to true.
        self.sm2cert_id = sm2cert_id
        # Specifies whether to enable the SM2 certificate.
        self.sm2enabled = sm2enabled
        # The TLS version to be added. This parameter is used only when **HttpsPorts** is not empty, which indicates that the domain name uses the HTTPS protocol. Valid values:
        # - **tlsv1**: supports TLS 1.0 and later versions. This value provides the highest compatibility but lower security.
        # - **tlsv1.1**: supports TLS 1.1 and later versions. This value provides good compatibility and security.
        # - **tlsv1.2**: supports TLS 1.2 and later versions. This value provides good compatibility and the highest security.
        # - **tlsv1.3**: supports only TLS 1.3. This value provides the highest security but lower compatibility.
        self.tlsversion = tlsversion
        # The method that WAF uses to obtain the actual IP address of the client. Valid values:
        # 
        # - **0** (default): The client access traffic is not forwarded by other Layer 7 proxies before it reaches WAF.
        # 
        # - **1**: WAF reads the first value of the X-Forwarded-For (XFF) field in the request header as the client IP address.
        # 
        # - **2**: WAF reads the value of a custom field that you specified in the request header as the client IP address.
        # 
        # - **3**: WAF reads the Client IP address in the Proxy Protocol header as the client IP address.
        self.xff_header_mode = xff_header_mode
        # The list of custom fields used to obtain the client IP address.
        self.xff_headers = xff_headers

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cert_id is not None:
            result['CertId'] = self.cert_id

        if self.cipher_suite is not None:
            result['CipherSuite'] = self.cipher_suite

        if self.custom_ciphers is not None:
            result['CustomCiphers'] = self.custom_ciphers

        if self.enable_tlsv_3 is not None:
            result['EnableTLSv3'] = self.enable_tlsv_3

        if self.exclusive_ip is not None:
            result['ExclusiveIp'] = self.exclusive_ip

        if self.focus_https is not None:
            result['FocusHttps'] = self.focus_https

        if self.hsts_include_sub_domain is not None:
            result['HstsIncludeSubDomain'] = self.hsts_include_sub_domain

        if self.hsts_max_age is not None:
            result['HstsMaxAge'] = self.hsts_max_age

        if self.hsts_preload is not None:
            result['HstsPreload'] = self.hsts_preload

        if self.http_2enabled is not None:
            result['Http2Enabled'] = self.http_2enabled

        if self.http_ports is not None:
            result['HttpPorts'] = self.http_ports

        if self.https_ports is not None:
            result['HttpsPorts'] = self.https_ports

        if self.ipv_6enabled is not None:
            result['IPv6Enabled'] = self.ipv_6enabled

        if self.protection_resource is not None:
            result['ProtectionResource'] = self.protection_resource

        if self.sm2access_only is not None:
            result['SM2AccessOnly'] = self.sm2access_only

        if self.sm2cert_id is not None:
            result['SM2CertId'] = self.sm2cert_id

        if self.sm2enabled is not None:
            result['SM2Enabled'] = self.sm2enabled

        if self.tlsversion is not None:
            result['TLSVersion'] = self.tlsversion

        if self.xff_header_mode is not None:
            result['XffHeaderMode'] = self.xff_header_mode

        if self.xff_headers is not None:
            result['XffHeaders'] = self.xff_headers

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CertId') is not None:
            self.cert_id = m.get('CertId')

        if m.get('CipherSuite') is not None:
            self.cipher_suite = m.get('CipherSuite')

        if m.get('CustomCiphers') is not None:
            self.custom_ciphers = m.get('CustomCiphers')

        if m.get('EnableTLSv3') is not None:
            self.enable_tlsv_3 = m.get('EnableTLSv3')

        if m.get('ExclusiveIp') is not None:
            self.exclusive_ip = m.get('ExclusiveIp')

        if m.get('FocusHttps') is not None:
            self.focus_https = m.get('FocusHttps')

        if m.get('HstsIncludeSubDomain') is not None:
            self.hsts_include_sub_domain = m.get('HstsIncludeSubDomain')

        if m.get('HstsMaxAge') is not None:
            self.hsts_max_age = m.get('HstsMaxAge')

        if m.get('HstsPreload') is not None:
            self.hsts_preload = m.get('HstsPreload')

        if m.get('Http2Enabled') is not None:
            self.http_2enabled = m.get('Http2Enabled')

        if m.get('HttpPorts') is not None:
            self.http_ports = m.get('HttpPorts')

        if m.get('HttpsPorts') is not None:
            self.https_ports = m.get('HttpsPorts')

        if m.get('IPv6Enabled') is not None:
            self.ipv_6enabled = m.get('IPv6Enabled')

        if m.get('ProtectionResource') is not None:
            self.protection_resource = m.get('ProtectionResource')

        if m.get('SM2AccessOnly') is not None:
            self.sm2access_only = m.get('SM2AccessOnly')

        if m.get('SM2CertId') is not None:
            self.sm2cert_id = m.get('SM2CertId')

        if m.get('SM2Enabled') is not None:
            self.sm2enabled = m.get('SM2Enabled')

        if m.get('TLSVersion') is not None:
            self.tlsversion = m.get('TLSVersion')

        if m.get('XffHeaderMode') is not None:
            self.xff_header_mode = m.get('XffHeaderMode')

        if m.get('XffHeaders') is not None:
            self.xff_headers = m.get('XffHeaders')

        return self

