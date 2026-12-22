# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_waf_openapi20211001 import models as main_models
from darabonba.model import DaraModel

class CreateCloudResourceRequest(DaraModel):
    def __init__(
        self,
        dry_run: bool = None,
        instance_id: str = None,
        listen: main_models.CreateCloudResourceRequestListen = None,
        owner_user_id: str = None,
        redirect: main_models.CreateCloudResourceRequestRedirect = None,
        region_id: str = None,
        resource_manager_resource_group_id: str = None,
        tag: List[main_models.CreateCloudResourceRequestTag] = None,
    ):
        # Specifies whether to enable the dry run mode. If this parameter is not specified, a normal request is initiated. Valid values:
        # - **true**: Initiates a dry run request to check whether the request meets the execution conditions without performing the specified operation. If the dry run fails, the corresponding error code is returned. If the dry run succeeds, the error code Waf.Pullin.DryRunOperation is returned.
        # - **false**: Initiates a normal request. The specified operation is performed if the check succeeds.
        self.dry_run = dry_run
        # The ID of the WAF instance.
        # 
        # > You can call the [DescribeInstance](https://help.aliyun.com/document_detail/433756.html) operation to query the ID of the WAF instance.
        # 
        # This parameter is required.
        self.instance_id = instance_id
        # The listener configuration.
        # 
        # This parameter is required.
        self.listen = listen
        # The UID of the current resource ownership.
        self.owner_user_id = owner_user_id
        # The forwarding configuration.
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
        # The list of tags. You can add up to 20 tags.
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
        if self.dry_run is not None:
            result['DryRun'] = self.dry_run

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.listen is not None:
            result['Listen'] = self.listen.to_map()

        if self.owner_user_id is not None:
            result['OwnerUserId'] = self.owner_user_id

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
        if m.get('DryRun') is not None:
            self.dry_run = m.get('DryRun')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('Listen') is not None:
            temp_model = main_models.CreateCloudResourceRequestListen()
            self.listen = temp_model.from_map(m.get('Listen'))

        if m.get('OwnerUserId') is not None:
            self.owner_user_id = m.get('OwnerUserId')

        if m.get('Redirect') is not None:
            temp_model = main_models.CreateCloudResourceRequestRedirect()
            self.redirect = temp_model.from_map(m.get('Redirect'))

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('ResourceManagerResourceGroupId') is not None:
            self.resource_manager_resource_group_id = m.get('ResourceManagerResourceGroupId')

        self.tag = []
        if m.get('Tag') is not None:
            for k1 in m.get('Tag'):
                temp_model = main_models.CreateCloudResourceRequestTag()
                self.tag.append(temp_model.from_map(k1))

        return self

class CreateCloudResourceRequestTag(DaraModel):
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

class CreateCloudResourceRequestRedirect(DaraModel):
    def __init__(
        self,
        keepalive: bool = None,
        keepalive_requests: int = None,
        keepalive_timeout: int = None,
        max_body_size: int = None,
        read_timeout: int = None,
        request_headers: List[main_models.CreateCloudResourceRequestRedirectRequestHeaders] = None,
        write_timeout: int = None,
        xff_header_mode: int = None,
        xff_headers: List[str] = None,
        xff_proto: bool = None,
    ):
        # Specifies whether to maintain persistent connections. Valid values:
        # 
        # - **true** (default): maintains persistent connections.
        # 
        # - **false**: does not maintain persistent connections.
        self.keepalive = keepalive
        # The number of requests that reuse a persistent connection. Valid values: 60 to 1000.
        # 
        # > The number of requests that can be processed over a single persistent connection after persistent connections are enabled.
        self.keepalive_requests = keepalive_requests
        # The timeout period for idle persistent connections. Valid values: 10 to 3600. Default value: 3600. Unit: seconds.
        # 
        # > The period of time after which an idle persistent connection is released.
        self.keepalive_timeout = keepalive_timeout
        # The maximum size of the request body. Valid values: 2 to 10. Default value: 2. Unit: GB.
        # > This parameter is supported only by the Ultimate Edition.
        self.max_body_size = max_body_size
        # The read timeout period. Unit: seconds.
        # Valid values: 1 to 3600.
        self.read_timeout = read_timeout
        # The value format of this parameter is [**{"k":"_key_","v":"_value_"}**]. **_key_** specifies the custom request header field, and **_value_** specifies the value set for the field.
        # 
        # > If the custom header field already exists in the request, the system overwrites the value of the custom field in the request with the specified traffic mark value.
        self.request_headers = request_headers
        # The write timeout period. Unit: seconds.
        # Valid values: 1 to 3600.
        self.write_timeout = write_timeout
        # The method that WAF uses to obtain the actual IP address of the client. Valid values:
        # 
        # - **0**: The client access traffic is not forwarded by other Layer 7 proxies before it reaches WAF.
        # 
        # - **1**: WAF reads the first value of the X-Forwarded-For (XFF) field in the request header as the client IP address.
        # 
        # - **2**: WAF reads the value of the custom field that you specified in the request header as the client IP address.
        # 
        # - **3**: WAF reads the Client IP address in the Proxy Protocol header as the client IP address.
        self.xff_header_mode = xff_header_mode
        # The list of custom fields used to obtain the client IP address. The format is [**"header1","header2",...**].
        # 
        # > This parameter is required only when **XffHeaderMode** is set to 2, which indicates that WAF reads the value of the custom field that you specified in the request header as the client IP address.
        self.xff_headers = xff_headers
        # Specifies whether to pass the WAF protocol in the X-Forwarded-Proto header. Valid values:
        # 
        # - **true** (default): passes the WAF protocol.
        # 
        # - **false**: does not pass the WAF protocol.
        self.xff_proto = xff_proto

    def validate(self):
        if self.request_headers:
            for v1 in self.request_headers:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.keepalive is not None:
            result['Keepalive'] = self.keepalive

        if self.keepalive_requests is not None:
            result['KeepaliveRequests'] = self.keepalive_requests

        if self.keepalive_timeout is not None:
            result['KeepaliveTimeout'] = self.keepalive_timeout

        if self.max_body_size is not None:
            result['MaxBodySize'] = self.max_body_size

        if self.read_timeout is not None:
            result['ReadTimeout'] = self.read_timeout

        result['RequestHeaders'] = []
        if self.request_headers is not None:
            for k1 in self.request_headers:
                result['RequestHeaders'].append(k1.to_map() if k1 else None)

        if self.write_timeout is not None:
            result['WriteTimeout'] = self.write_timeout

        if self.xff_header_mode is not None:
            result['XffHeaderMode'] = self.xff_header_mode

        if self.xff_headers is not None:
            result['XffHeaders'] = self.xff_headers

        if self.xff_proto is not None:
            result['XffProto'] = self.xff_proto

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Keepalive') is not None:
            self.keepalive = m.get('Keepalive')

        if m.get('KeepaliveRequests') is not None:
            self.keepalive_requests = m.get('KeepaliveRequests')

        if m.get('KeepaliveTimeout') is not None:
            self.keepalive_timeout = m.get('KeepaliveTimeout')

        if m.get('MaxBodySize') is not None:
            self.max_body_size = m.get('MaxBodySize')

        if m.get('ReadTimeout') is not None:
            self.read_timeout = m.get('ReadTimeout')

        self.request_headers = []
        if m.get('RequestHeaders') is not None:
            for k1 in m.get('RequestHeaders'):
                temp_model = main_models.CreateCloudResourceRequestRedirectRequestHeaders()
                self.request_headers.append(temp_model.from_map(k1))

        if m.get('WriteTimeout') is not None:
            self.write_timeout = m.get('WriteTimeout')

        if m.get('XffHeaderMode') is not None:
            self.xff_header_mode = m.get('XffHeaderMode')

        if m.get('XffHeaders') is not None:
            self.xff_headers = m.get('XffHeaders')

        if m.get('XffProto') is not None:
            self.xff_proto = m.get('XffProto')

        return self

class CreateCloudResourceRequestRedirectRequestHeaders(DaraModel):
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

class CreateCloudResourceRequestListen(DaraModel):
    def __init__(
        self,
        certificates: List[main_models.CreateCloudResourceRequestListenCertificates] = None,
        cipher_suite: int = None,
        custom_ciphers: List[str] = None,
        domain: str = None,
        enable_tlsv_3: bool = None,
        http_2enabled: bool = None,
        port: int = None,
        protocol: str = None,
        resource_instance_id: str = None,
        resource_product: str = None,
        resource_region_id: str = None,
        tlsversion: str = None,
    ):
        # The list of certificate IDs.
        self.certificates = certificates
        # The type of cipher suite to add. This parameter is used only when **HttpsPorts** is not empty, which indicates that the domain name uses HTTPS. Valid values:
        # 
        # - **1**: adds all cipher suites.
        # 
        # - **2**: adds strong cipher suites. This value is available only when **TLSVersion** is set to **tlsv1.2**.
        # 
        # - **99**: adds custom cipher suites. This value is available only when **TLSVersion** is not set to tlsv1.3.
        self.cipher_suite = cipher_suite
        # The specific custom cipher suites to add. This parameter is used only when **CipherSuite** is set to **99**.
        self.custom_ciphers = custom_ciphers
        # The domain name that is onboarded to WAF.
        # > This parameter is required only when the cloud service type is ddos. For other service types, leave this parameter empty.
        # > For the applicable scope of domain names, see the Anti-DDoS onboarding document listed in the operation description.
        self.domain = domain
        # Specifies whether to support TLS 1.3. Valid values:
        # 
        # - **true**: supports TLS 1.3.
        # 
        # - **false**: does not support TLS 1.3.
        # 
        # > This parameter is used only when HttpsPorts is not empty, which indicates that the domain name uses HTTPS. When TLSVersion is set to tlsv1.3, this parameter must be set to true.
        self.enable_tlsv_3 = enable_tlsv_3
        # Specifies whether to enable HTTP/2. This parameter is used only when **HttpsPorts** is not empty, which indicates that the domain name uses HTTPS. Valid values:
        # 
        # - **true**: enables HTTP/2.
        # 
        # - **false** (default): disables HTTP/2.
        self.http_2enabled = http_2enabled
        # The port of the cloud service that is onboarded to WAF.
        self.port = port
        # The protocol type.
        self.protocol = protocol
        # The ID of the cloud service instance.
        # 
        # > The instance must meet the applicable scope for onboarding the corresponding cloud service, such as instance specifications and region. For more information, see the onboarding document for the corresponding service listed in the operation description.
        # >
        # > This parameter is required when **ResourceProduct** is set to **ecs**, **clb4**, **clb7**, or **nlb**.
        self.resource_instance_id = resource_instance_id
        # The type of the cloud service.
        # 
        # This parameter is required.
        self.resource_product = resource_product
        # Instance ID of the region where the cloud service resides.
        # 
        # 
        # 
        # > This parameter is required when instance ID of the instance to be onboarded is not synchronized to WAF.
        # > You can call the [SyncProductInstance](https://help.aliyun.com/document_detail/2743902.html) operation to synchronize ECS, CLB, and NLB assets, and call the [DescribeProductInstances](https://help.aliyun.com/document_detail/2743168.html) operation to query the synchronized cloud service assets and their region IDs.
        self.resource_region_id = resource_region_id
        # The TLS version to add. This parameter is used only when **HttpsPorts** is not empty, which indicates that the domain name uses HTTPS. Valid values:
        # - **tlsv1**: supports TLS 1.0 and later versions. This value provides the highest compatibility but lower security.
        # - **tlsv1.1**: supports TLS 1.1 and later versions. This value provides good compatibility and security.
        # - **tlsv1.2**: supports TLS 1.2 and later versions. This value provides good compatibility and the highest security.
        # - **tlsv1.3**: supports only TLS 1.3. This value provides the highest security but lower compatibility.
        self.tlsversion = tlsversion

    def validate(self):
        if self.certificates:
            for v1 in self.certificates:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Certificates'] = []
        if self.certificates is not None:
            for k1 in self.certificates:
                result['Certificates'].append(k1.to_map() if k1 else None)

        if self.cipher_suite is not None:
            result['CipherSuite'] = self.cipher_suite

        if self.custom_ciphers is not None:
            result['CustomCiphers'] = self.custom_ciphers

        if self.domain is not None:
            result['Domain'] = self.domain

        if self.enable_tlsv_3 is not None:
            result['EnableTLSv3'] = self.enable_tlsv_3

        if self.http_2enabled is not None:
            result['Http2Enabled'] = self.http_2enabled

        if self.port is not None:
            result['Port'] = self.port

        if self.protocol is not None:
            result['Protocol'] = self.protocol

        if self.resource_instance_id is not None:
            result['ResourceInstanceId'] = self.resource_instance_id

        if self.resource_product is not None:
            result['ResourceProduct'] = self.resource_product

        if self.resource_region_id is not None:
            result['ResourceRegionId'] = self.resource_region_id

        if self.tlsversion is not None:
            result['TLSVersion'] = self.tlsversion

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.certificates = []
        if m.get('Certificates') is not None:
            for k1 in m.get('Certificates'):
                temp_model = main_models.CreateCloudResourceRequestListenCertificates()
                self.certificates.append(temp_model.from_map(k1))

        if m.get('CipherSuite') is not None:
            self.cipher_suite = m.get('CipherSuite')

        if m.get('CustomCiphers') is not None:
            self.custom_ciphers = m.get('CustomCiphers')

        if m.get('Domain') is not None:
            self.domain = m.get('Domain')

        if m.get('EnableTLSv3') is not None:
            self.enable_tlsv_3 = m.get('EnableTLSv3')

        if m.get('Http2Enabled') is not None:
            self.http_2enabled = m.get('Http2Enabled')

        if m.get('Port') is not None:
            self.port = m.get('Port')

        if m.get('Protocol') is not None:
            self.protocol = m.get('Protocol')

        if m.get('ResourceInstanceId') is not None:
            self.resource_instance_id = m.get('ResourceInstanceId')

        if m.get('ResourceProduct') is not None:
            self.resource_product = m.get('ResourceProduct')

        if m.get('ResourceRegionId') is not None:
            self.resource_region_id = m.get('ResourceRegionId')

        if m.get('TLSVersion') is not None:
            self.tlsversion = m.get('TLSVersion')

        return self



class CreateCloudResourceRequestListenCertificates(DaraModel):
    def __init__(
        self,
        applied_type: str = None,
        certificate_id: str = None,
    ):
        # The certificate type for HTTPS. Valid values:
        # 
        # - **default**: the default certificate.
        # 
        # - **extension**: the extension certificate.
        self.applied_type = applied_type
        # The ID of the certificate to add.
        # 
        # > You can call the [DescribeResourceInstanceCerts](https://help.aliyun.com/document_detail/2718120.html) operation to query the IDs of all SSL certificates associated with the cloud service instance.
        self.certificate_id = certificate_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.applied_type is not None:
            result['AppliedType'] = self.applied_type

        if self.certificate_id is not None:
            result['CertificateId'] = self.certificate_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AppliedType') is not None:
            self.applied_type = m.get('AppliedType')

        if m.get('CertificateId') is not None:
            self.certificate_id = m.get('CertificateId')

        return self

