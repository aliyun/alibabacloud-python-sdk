# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_alb20200616 import models as main_models
from darabonba.model import DaraModel

class CreateListenerRequest(DaraModel):
    def __init__(
        self,
        ca_certificates: List[main_models.CreateListenerRequestCaCertificates] = None,
        ca_enabled: bool = None,
        certificates: List[main_models.CreateListenerRequestCertificates] = None,
        client_token: str = None,
        default_actions: List[main_models.CreateListenerRequestDefaultActions] = None,
        dry_run: bool = None,
        gzip_enabled: bool = None,
        http_2enabled: bool = None,
        idle_timeout: int = None,
        listener_description: str = None,
        listener_port: int = None,
        listener_protocol: str = None,
        load_balancer_id: str = None,
        quic_config: main_models.CreateListenerRequestQuicConfig = None,
        request_timeout: int = None,
        security_policy_id: str = None,
        tag: List[main_models.CreateListenerRequestTag] = None,
        xforwarded_for_config: main_models.CreateListenerRequestXForwardedForConfig = None,
    ):
        # The list of CA certificates configured for the listener. You can add only one CA certificate.
        self.ca_certificates = ca_certificates
        # Specifies whether to enable mutual authentication. Valid values:
        # 
        # - **true**: yes.
        # - **false** (default): no.
        self.ca_enabled = ca_enabled
        # The certificate list.
        self.certificates = certificates
        # The client token that is used to ensure the idempotence of the request.
        # 
        # You can generate the parameter value from your client to ensure that the value is unique across different requests. The ClientToken parameter supports only ASCII characters.
        # 
        # > If you do not specify this parameter, the system automatically uses the **RequestId** of the API request as the **ClientToken**. The **RequestId** of each API request is unique.
        self.client_token = client_token
        # The list of rule actions.
        # 
        # This parameter is required.
        self.default_actions = default_actions
        # Specifies whether to perform a dry run. Valid values:
        # 
        # - **true**: performs a dry run and does not create the listener. The system checks whether the required parameters are specified, the request format is valid, and the service limits are met. If the request fails the dry run, the system returns an error. If the request passes the dry run, the system returns the `DryRunOperation` error code.
        # 
        # - **false** (default): performs a dry run and sends the request. If the request passes the dry run, the system returns an HTTP 2xx status code and creates the listener.
        self.dry_run = dry_run
        # Specifies whether to enable `Gzip` compression to compress specific file types. Valid values:
        # 
        # - **true** (default): yes.
        # - **false**: no.
        self.gzip_enabled = gzip_enabled
        # Specifies whether to enable `HTTP/2`. Valid values:
        # 
        # - **true** (default): yes.
        # - **false**: no.
        # 
        # > This parameter is supported only by HTTPS listeners.
        self.http_2enabled = http_2enabled
        # The idle connection timeout period. Unit: seconds.
        # 
        # Valid values: **1** to **600**.
        # 
        # Default value: **15**.
        # 
        # If there is no access request within the timeout period, load balancing temporarily breaks the current connection and establishes a new connection when the next request arrives.
        # 
        # > You can apply to increase the quota to extend the maximum idle connection timeout period to 3,600 seconds.
        self.idle_timeout = idle_timeout
        # The custom name of the listener.
        # 
        # The name must be 2 to 256 characters in length, and can contain letters, digits, Chinese characters, hyphens (-), forward slashes (/), periods (.), and underscores (_).
        self.listener_description = listener_description
        # The frontend port used by the load balancing instance.
        # 
        # Valid values: **1** to **65535**.
        # 
        # This parameter is required.
        self.listener_port = listener_port
        # The listener protocol.
        # 
        # Valid values: **HTTP**, **HTTPS**, and **QUIC**.
        # 
        # This parameter is required.
        self.listener_protocol = listener_protocol
        # The instance ID of the application load balancing instance.
        # 
        # This parameter is required.
        self.load_balancer_id = load_balancer_id
        # The configuration of the associated QUIC listener.
        self.quic_config = quic_config
        # The request timeout period. Unit: seconds.
        # 
        # Valid values: **1** to **600**.
        # 
        # Default value: **60**.
        # 
        # If there is no response from the backend server within the timeout period, load balancing stops waiting and returns an `HTTP 504` error code to the client.
        # 
        # > You can apply to increase the quota to extend the maximum request timeout period to 3,600 seconds.
        self.request_timeout = request_timeout
        # The ID of the security policy. System security policies and custom security policies are supported.
        # 
        # Default value: **tls_cipher_policy_1_0** (system security policy).
        # 
        # > This parameter is supported only by HTTPS listeners.
        self.security_policy_id = security_policy_id
        # The tags.
        self.tag = tag
        # The X-Forwarded-For configuration.
        self.xforwarded_for_config = xforwarded_for_config

    def validate(self):
        if self.ca_certificates:
            for v1 in self.ca_certificates:
                 if v1:
                    v1.validate()
        if self.certificates:
            for v1 in self.certificates:
                 if v1:
                    v1.validate()
        if self.default_actions:
            for v1 in self.default_actions:
                 if v1:
                    v1.validate()
        if self.quic_config:
            self.quic_config.validate()
        if self.tag:
            for v1 in self.tag:
                 if v1:
                    v1.validate()
        if self.xforwarded_for_config:
            self.xforwarded_for_config.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['CaCertificates'] = []
        if self.ca_certificates is not None:
            for k1 in self.ca_certificates:
                result['CaCertificates'].append(k1.to_map() if k1 else None)

        if self.ca_enabled is not None:
            result['CaEnabled'] = self.ca_enabled

        result['Certificates'] = []
        if self.certificates is not None:
            for k1 in self.certificates:
                result['Certificates'].append(k1.to_map() if k1 else None)

        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        result['DefaultActions'] = []
        if self.default_actions is not None:
            for k1 in self.default_actions:
                result['DefaultActions'].append(k1.to_map() if k1 else None)

        if self.dry_run is not None:
            result['DryRun'] = self.dry_run

        if self.gzip_enabled is not None:
            result['GzipEnabled'] = self.gzip_enabled

        if self.http_2enabled is not None:
            result['Http2Enabled'] = self.http_2enabled

        if self.idle_timeout is not None:
            result['IdleTimeout'] = self.idle_timeout

        if self.listener_description is not None:
            result['ListenerDescription'] = self.listener_description

        if self.listener_port is not None:
            result['ListenerPort'] = self.listener_port

        if self.listener_protocol is not None:
            result['ListenerProtocol'] = self.listener_protocol

        if self.load_balancer_id is not None:
            result['LoadBalancerId'] = self.load_balancer_id

        if self.quic_config is not None:
            result['QuicConfig'] = self.quic_config.to_map()

        if self.request_timeout is not None:
            result['RequestTimeout'] = self.request_timeout

        if self.security_policy_id is not None:
            result['SecurityPolicyId'] = self.security_policy_id

        result['Tag'] = []
        if self.tag is not None:
            for k1 in self.tag:
                result['Tag'].append(k1.to_map() if k1 else None)

        if self.xforwarded_for_config is not None:
            result['XForwardedForConfig'] = self.xforwarded_for_config.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.ca_certificates = []
        if m.get('CaCertificates') is not None:
            for k1 in m.get('CaCertificates'):
                temp_model = main_models.CreateListenerRequestCaCertificates()
                self.ca_certificates.append(temp_model.from_map(k1))

        if m.get('CaEnabled') is not None:
            self.ca_enabled = m.get('CaEnabled')

        self.certificates = []
        if m.get('Certificates') is not None:
            for k1 in m.get('Certificates'):
                temp_model = main_models.CreateListenerRequestCertificates()
                self.certificates.append(temp_model.from_map(k1))

        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        self.default_actions = []
        if m.get('DefaultActions') is not None:
            for k1 in m.get('DefaultActions'):
                temp_model = main_models.CreateListenerRequestDefaultActions()
                self.default_actions.append(temp_model.from_map(k1))

        if m.get('DryRun') is not None:
            self.dry_run = m.get('DryRun')

        if m.get('GzipEnabled') is not None:
            self.gzip_enabled = m.get('GzipEnabled')

        if m.get('Http2Enabled') is not None:
            self.http_2enabled = m.get('Http2Enabled')

        if m.get('IdleTimeout') is not None:
            self.idle_timeout = m.get('IdleTimeout')

        if m.get('ListenerDescription') is not None:
            self.listener_description = m.get('ListenerDescription')

        if m.get('ListenerPort') is not None:
            self.listener_port = m.get('ListenerPort')

        if m.get('ListenerProtocol') is not None:
            self.listener_protocol = m.get('ListenerProtocol')

        if m.get('LoadBalancerId') is not None:
            self.load_balancer_id = m.get('LoadBalancerId')

        if m.get('QuicConfig') is not None:
            temp_model = main_models.CreateListenerRequestQuicConfig()
            self.quic_config = temp_model.from_map(m.get('QuicConfig'))

        if m.get('RequestTimeout') is not None:
            self.request_timeout = m.get('RequestTimeout')

        if m.get('SecurityPolicyId') is not None:
            self.security_policy_id = m.get('SecurityPolicyId')

        self.tag = []
        if m.get('Tag') is not None:
            for k1 in m.get('Tag'):
                temp_model = main_models.CreateListenerRequestTag()
                self.tag.append(temp_model.from_map(k1))

        if m.get('XForwardedForConfig') is not None:
            temp_model = main_models.CreateListenerRequestXForwardedForConfig()
            self.xforwarded_for_config = temp_model.from_map(m.get('XForwardedForConfig'))

        return self

class CreateListenerRequestXForwardedForConfig(DaraModel):
    def __init__(
        self,
        xforwarded_for_client_cert_client_verify_alias: str = None,
        xforwarded_for_client_cert_client_verify_enabled: bool = None,
        xforwarded_for_client_cert_fingerprint_alias: str = None,
        xforwarded_for_client_cert_fingerprint_enabled: bool = None,
        xforwarded_for_client_cert_issuer_dnalias: str = None,
        xforwarded_for_client_cert_issuer_dnenabled: bool = None,
        xforwarded_for_client_cert_subject_dnalias: str = None,
        xforwarded_for_client_cert_subject_dnenabled: bool = None,
        xforwarded_for_client_source_ips_enabled: bool = None,
        xforwarded_for_client_source_ips_trusted: str = None,
        xforwarded_for_client_src_port_enabled: bool = None,
        xforwarded_for_enabled: bool = None,
        xforwarded_for_host_enabled: bool = None,
        xforwarded_for_processing_mode: str = None,
        xforwarded_for_proto_enabled: bool = None,
        xforwarded_for_slbid_enabled: bool = None,
        xforwarded_for_slbport_enabled: bool = None,
    ):
        # The custom header name. This parameter takes effect only when **XForwardedForClientCertClientVerifyEnabled** is set to **true**.
        # 
        # The name must be 1 to 40 characters in length, and can contain lowercase letters, hyphens (-), underscores (_), and digits.
        # 
        # > This parameter is supported only by HTTPS listeners.
        self.xforwarded_for_client_cert_client_verify_alias = xforwarded_for_client_cert_client_verify_alias
        # Specifies whether to use the `X-Forwarded-Clientcert-clientverify` header to obtain the verification result of the client certificate that is used to access the load balancing instance. Valid values:
        # 
        # - **true**: yes.
        # - **false** (default): no.
        # 
        # > This parameter is supported only by HTTPS listeners.
        self.xforwarded_for_client_cert_client_verify_enabled = xforwarded_for_client_cert_client_verify_enabled
        # The custom header name. This parameter takes effect only when **XForwardedForClientCertFingerprintEnabled** is set to **true**.
        # 
        # The name must be 1 to 40 characters in length, and can contain lowercase letters, hyphens (-), underscores (_), and digits.
        # 
        # > This parameter is supported only by HTTPS listeners.
        self.xforwarded_for_client_cert_fingerprint_alias = xforwarded_for_client_cert_fingerprint_alias
        # Specifies whether to use the `X-Forwarded-Clientcert-fingerprint` header to obtain the fingerprint of the client certificate that is used to access the load balancing instance. Valid values:
        # 
        # - **true**: yes.
        # - **false** (default): no.
        # 
        # > This parameter is supported only by HTTPS listeners.
        self.xforwarded_for_client_cert_fingerprint_enabled = xforwarded_for_client_cert_fingerprint_enabled
        # The custom header name. This parameter takes effect only when **XForwardedForClientCertIssuerDNEnabled** is set to **true**.
        # 
        # The name must be 1 to 40 characters in length, and can contain lowercase letters, hyphens (-), underscores (_), and digits.
        # 
        # > This parameter is supported only by HTTPS listeners.
        self.xforwarded_for_client_cert_issuer_dnalias = xforwarded_for_client_cert_issuer_dnalias
        # Specifies whether to use the `X-Forwarded-Clientcert-issuerdn` header to obtain the issuer information of the client certificate that is used to access the load balancing instance. Valid values:
        # 
        # - **true**: yes.
        # - **false** (default): no.
        # 
        # > This parameter is supported only by HTTPS listeners.
        self.xforwarded_for_client_cert_issuer_dnenabled = xforwarded_for_client_cert_issuer_dnenabled
        # The custom header name. This parameter takes effect only when **XForwardedForClientCertSubjectDNEnabled** is set to **true**.
        # 
        # The name must be 1 to 40 characters in length, and can contain lowercase letters, hyphens (-), underscores (_), and digits.
        # 
        # > This parameter is supported only by HTTPS listeners.
        self.xforwarded_for_client_cert_subject_dnalias = xforwarded_for_client_cert_subject_dnalias
        # Specifies whether to use the `X-Forwarded-Clientcert-subjectdn` header to obtain the subject information of the client certificate that is used to access the load balancing instance. Valid values:
        # 
        # - **true**: yes.
        # - **false** (default): no.
        # 
        # > This parameter is supported only by HTTPS listeners.
        self.xforwarded_for_client_cert_subject_dnenabled = xforwarded_for_client_cert_subject_dnenabled
        # Specifies whether to allow ALB to obtain the real IP address of the client from the X-Forwarded-For header. Valid values:
        # 
        # - **true**: yes.
        # - **false** (default): no.
        # 
        # > This parameter is supported by HTTP and HTTPS listeners.
        self.xforwarded_for_client_source_ips_enabled = xforwarded_for_client_source_ips_enabled
        # The trusted proxy IP addresses.
        # 
        # Application Load Balancing (ALB) traverses the `X-Forwarded-For` header from back to front and selects the first IP address that is not in the trusted IP address list as the real IP address of the client. This IP address is used for source IP address-based throttling.
        self.xforwarded_for_client_source_ips_trusted = xforwarded_for_client_source_ips_trusted
        # Specifies whether to use the `X-Forwarded-Client-srcport` header to obtain the port of the client that accesses the load balancing instance. Valid values:
        # 
        # - **true**: yes.
        # - **false** (default): no.
        # 
        # > This parameter is supported by HTTP and HTTPS listeners.
        self.xforwarded_for_client_src_port_enabled = xforwarded_for_client_src_port_enabled
        # Specifies whether to use the `X-Forwarded-For` header to obtain the real IP address of the client. Valid values:
        # 
        # - **true** (default): yes.
        # - **false**: no.
        # 
        # > 1. If you set this parameter to **true**, the default value of **XForwardedForProcessingMode** is **append**. You can change the value to **remove**.
        # > 2. If you set this parameter to **false**, ALB retains the `X-Forwarded-For` header before forwarding the request to the backend server and does not perform additional processing.
        # > 3. This parameter is supported by HTTP and HTTPS listeners.
        self.xforwarded_for_enabled = xforwarded_for_enabled
        # Specifies whether to use the `X-Forwarded-Host` header to obtain the domain name of the client that accesses the load balancing instance. Valid values:
        # 
        # - **true**: yes.
        # - **false** (default): no.
        # 
        # > This parameter is supported by HTTP, HTTPS, and QUIC listeners.
        self.xforwarded_for_host_enabled = xforwarded_for_host_enabled
        # The processing mode of the `X-Forwarded-For` header. This parameter takes effect only when **XForwardedForEnabled** is set to **true**. Valid values:
        # 
        # - **append** (default): appends the IP address.
        # - **remove**: removes the header.
        # 
        # > 1. If you set this parameter to **append**, ALB adds the IP address of the last hop to the `X-Forwarded-For` header before forwarding the request to the backend server.
        # > 2. If you set this parameter to **remove**, ALB removes the `X-Forwarded-For` header before forwarding the request to the backend server, regardless of whether the request contains the `X-Forwarded-For` header.
        # > 3. This parameter is supported by HTTP and HTTPS listeners.
        self.xforwarded_for_processing_mode = xforwarded_for_processing_mode
        # Specifies whether to use the `X-Forwarded-Proto` header to obtain the listener protocol of the load balancing instance. Valid values:
        # 
        # - **true**: yes.
        # - **false** (default): no.
        # 
        # > This parameter is supported by HTTP, HTTPS, and QUIC listeners.
        self.xforwarded_for_proto_enabled = xforwarded_for_proto_enabled
        # Specifies whether to use the `SLB-ID` header to obtain the instance ID of the load balancing instance. Valid values:
        # 
        # - **true**: yes.
        # - **false** (default): no.
        # 
        # > This parameter is supported by HTTP, HTTPS, and QUIC listeners.
        self.xforwarded_for_slbid_enabled = xforwarded_for_slbid_enabled
        # Specifies whether to use the `X-Forwarded-Port` header to obtain the listener port of the load balancing instance. Valid values:
        # 
        # - **true**: yes.
        # - **false** (default): no.
        # 
        # > This parameter is supported by HTTP, HTTPS, and QUIC listeners.
        self.xforwarded_for_slbport_enabled = xforwarded_for_slbport_enabled

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.xforwarded_for_client_cert_client_verify_alias is not None:
            result['XForwardedForClientCertClientVerifyAlias'] = self.xforwarded_for_client_cert_client_verify_alias

        if self.xforwarded_for_client_cert_client_verify_enabled is not None:
            result['XForwardedForClientCertClientVerifyEnabled'] = self.xforwarded_for_client_cert_client_verify_enabled

        if self.xforwarded_for_client_cert_fingerprint_alias is not None:
            result['XForwardedForClientCertFingerprintAlias'] = self.xforwarded_for_client_cert_fingerprint_alias

        if self.xforwarded_for_client_cert_fingerprint_enabled is not None:
            result['XForwardedForClientCertFingerprintEnabled'] = self.xforwarded_for_client_cert_fingerprint_enabled

        if self.xforwarded_for_client_cert_issuer_dnalias is not None:
            result['XForwardedForClientCertIssuerDNAlias'] = self.xforwarded_for_client_cert_issuer_dnalias

        if self.xforwarded_for_client_cert_issuer_dnenabled is not None:
            result['XForwardedForClientCertIssuerDNEnabled'] = self.xforwarded_for_client_cert_issuer_dnenabled

        if self.xforwarded_for_client_cert_subject_dnalias is not None:
            result['XForwardedForClientCertSubjectDNAlias'] = self.xforwarded_for_client_cert_subject_dnalias

        if self.xforwarded_for_client_cert_subject_dnenabled is not None:
            result['XForwardedForClientCertSubjectDNEnabled'] = self.xforwarded_for_client_cert_subject_dnenabled

        if self.xforwarded_for_client_source_ips_enabled is not None:
            result['XForwardedForClientSourceIpsEnabled'] = self.xforwarded_for_client_source_ips_enabled

        if self.xforwarded_for_client_source_ips_trusted is not None:
            result['XForwardedForClientSourceIpsTrusted'] = self.xforwarded_for_client_source_ips_trusted

        if self.xforwarded_for_client_src_port_enabled is not None:
            result['XForwardedForClientSrcPortEnabled'] = self.xforwarded_for_client_src_port_enabled

        if self.xforwarded_for_enabled is not None:
            result['XForwardedForEnabled'] = self.xforwarded_for_enabled

        if self.xforwarded_for_host_enabled is not None:
            result['XForwardedForHostEnabled'] = self.xforwarded_for_host_enabled

        if self.xforwarded_for_processing_mode is not None:
            result['XForwardedForProcessingMode'] = self.xforwarded_for_processing_mode

        if self.xforwarded_for_proto_enabled is not None:
            result['XForwardedForProtoEnabled'] = self.xforwarded_for_proto_enabled

        if self.xforwarded_for_slbid_enabled is not None:
            result['XForwardedForSLBIdEnabled'] = self.xforwarded_for_slbid_enabled

        if self.xforwarded_for_slbport_enabled is not None:
            result['XForwardedForSLBPortEnabled'] = self.xforwarded_for_slbport_enabled

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('XForwardedForClientCertClientVerifyAlias') is not None:
            self.xforwarded_for_client_cert_client_verify_alias = m.get('XForwardedForClientCertClientVerifyAlias')

        if m.get('XForwardedForClientCertClientVerifyEnabled') is not None:
            self.xforwarded_for_client_cert_client_verify_enabled = m.get('XForwardedForClientCertClientVerifyEnabled')

        if m.get('XForwardedForClientCertFingerprintAlias') is not None:
            self.xforwarded_for_client_cert_fingerprint_alias = m.get('XForwardedForClientCertFingerprintAlias')

        if m.get('XForwardedForClientCertFingerprintEnabled') is not None:
            self.xforwarded_for_client_cert_fingerprint_enabled = m.get('XForwardedForClientCertFingerprintEnabled')

        if m.get('XForwardedForClientCertIssuerDNAlias') is not None:
            self.xforwarded_for_client_cert_issuer_dnalias = m.get('XForwardedForClientCertIssuerDNAlias')

        if m.get('XForwardedForClientCertIssuerDNEnabled') is not None:
            self.xforwarded_for_client_cert_issuer_dnenabled = m.get('XForwardedForClientCertIssuerDNEnabled')

        if m.get('XForwardedForClientCertSubjectDNAlias') is not None:
            self.xforwarded_for_client_cert_subject_dnalias = m.get('XForwardedForClientCertSubjectDNAlias')

        if m.get('XForwardedForClientCertSubjectDNEnabled') is not None:
            self.xforwarded_for_client_cert_subject_dnenabled = m.get('XForwardedForClientCertSubjectDNEnabled')

        if m.get('XForwardedForClientSourceIpsEnabled') is not None:
            self.xforwarded_for_client_source_ips_enabled = m.get('XForwardedForClientSourceIpsEnabled')

        if m.get('XForwardedForClientSourceIpsTrusted') is not None:
            self.xforwarded_for_client_source_ips_trusted = m.get('XForwardedForClientSourceIpsTrusted')

        if m.get('XForwardedForClientSrcPortEnabled') is not None:
            self.xforwarded_for_client_src_port_enabled = m.get('XForwardedForClientSrcPortEnabled')

        if m.get('XForwardedForEnabled') is not None:
            self.xforwarded_for_enabled = m.get('XForwardedForEnabled')

        if m.get('XForwardedForHostEnabled') is not None:
            self.xforwarded_for_host_enabled = m.get('XForwardedForHostEnabled')

        if m.get('XForwardedForProcessingMode') is not None:
            self.xforwarded_for_processing_mode = m.get('XForwardedForProcessingMode')

        if m.get('XForwardedForProtoEnabled') is not None:
            self.xforwarded_for_proto_enabled = m.get('XForwardedForProtoEnabled')

        if m.get('XForwardedForSLBIdEnabled') is not None:
            self.xforwarded_for_slbid_enabled = m.get('XForwardedForSLBIdEnabled')

        if m.get('XForwardedForSLBPortEnabled') is not None:
            self.xforwarded_for_slbport_enabled = m.get('XForwardedForSLBPortEnabled')

        return self

class CreateListenerRequestTag(DaraModel):
    def __init__(
        self,
        key: str = None,
        value: str = None,
    ):
        # The tag key. The key can be up to 128 characters in length. It cannot start with aliyun or acs:, and cannot contain http:// or https://.
        self.key = key
        # The tag value. The value can be up to 128 characters in length. It cannot start with aliyun or acs:, and cannot contain http:// or https://.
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

class CreateListenerRequestQuicConfig(DaraModel):
    def __init__(
        self,
        quic_listener_id: str = None,
        quic_upgrade_enabled: bool = None,
    ):
        # The ID of the QUIC listener to be associated. This parameter is valid for HTTPS listeners and is required when **QuicUpgradeEnabled** is set to **true**.
        # 
        # > The original listener and the associated QUIC listener must belong to the same ALB instance, and the QUIC listener must not have been associated before.
        self.quic_listener_id = quic_listener_id
        # Specifies whether to enable QUIC upgrade. Valid values:
        # 
        # - **true**: yes.
        # - **false** (default): no.
        # 
        # > This parameter is supported only by HTTPS listeners.
        self.quic_upgrade_enabled = quic_upgrade_enabled

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.quic_listener_id is not None:
            result['QuicListenerId'] = self.quic_listener_id

        if self.quic_upgrade_enabled is not None:
            result['QuicUpgradeEnabled'] = self.quic_upgrade_enabled

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('QuicListenerId') is not None:
            self.quic_listener_id = m.get('QuicListenerId')

        if m.get('QuicUpgradeEnabled') is not None:
            self.quic_upgrade_enabled = m.get('QuicUpgradeEnabled')

        return self

class CreateListenerRequestDefaultActions(DaraModel):
    def __init__(
        self,
        forward_group_config: main_models.CreateListenerRequestDefaultActionsForwardGroupConfig = None,
        type: str = None,
    ):
        # The configuration for the forward action. You can add up to 20 forward action configurations.
        # 
        # This parameter is required.
        self.forward_group_config = forward_group_config
        # The action type. You can add only one action type. Valid values: **ForwardGroup**: forwards requests to multiple server groups.
        # 
        # This parameter is required.
        self.type = type

    def validate(self):
        if self.forward_group_config:
            self.forward_group_config.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.forward_group_config is not None:
            result['ForwardGroupConfig'] = self.forward_group_config.to_map()

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ForwardGroupConfig') is not None:
            temp_model = main_models.CreateListenerRequestDefaultActionsForwardGroupConfig()
            self.forward_group_config = temp_model.from_map(m.get('ForwardGroupConfig'))

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

class CreateListenerRequestDefaultActionsForwardGroupConfig(DaraModel):
    def __init__(
        self,
        server_group_tuples: List[main_models.CreateListenerRequestDefaultActionsForwardGroupConfigServerGroupTuples] = None,
    ):
        # The destination server group tuples for forwarding.
        # 
        # This parameter is required.
        self.server_group_tuples = server_group_tuples

    def validate(self):
        if self.server_group_tuples:
            for v1 in self.server_group_tuples:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['ServerGroupTuples'] = []
        if self.server_group_tuples is not None:
            for k1 in self.server_group_tuples:
                result['ServerGroupTuples'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.server_group_tuples = []
        if m.get('ServerGroupTuples') is not None:
            for k1 in m.get('ServerGroupTuples'):
                temp_model = main_models.CreateListenerRequestDefaultActionsForwardGroupConfigServerGroupTuples()
                self.server_group_tuples.append(temp_model.from_map(k1))

        return self

class CreateListenerRequestDefaultActionsForwardGroupConfigServerGroupTuples(DaraModel):
    def __init__(
        self,
        server_group_id: str = None,
    ):
        # The ID of the destination server group to which requests are forwarded.
        # 
        # This parameter is required.
        self.server_group_id = server_group_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.server_group_id is not None:
            result['ServerGroupId'] = self.server_group_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ServerGroupId') is not None:
            self.server_group_id = m.get('ServerGroupId')

        return self

class CreateListenerRequestCertificates(DaraModel):
    def __init__(
        self,
        certificate_id: str = None,
    ):
        # The ID of the default certificate. You can add only one default server certificate.
        # 
        # > - This parameter is required when the **ListenerProtocol** parameter is set to **HTTPS** or **QUIC**.
        # > - To add more server certificates, call the [AssociateAdditionalCertificatesWithListener](https://help.aliyun.com/document_detail/2254830.html) operation to configure additional certificates after the listener is created.
        self.certificate_id = certificate_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.certificate_id is not None:
            result['CertificateId'] = self.certificate_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CertificateId') is not None:
            self.certificate_id = m.get('CertificateId')

        return self

class CreateListenerRequestCaCertificates(DaraModel):
    def __init__(
        self,
        certificate_id: str = None,
    ):
        # The ID of the CA certificate.
        # 
        # > This parameter is required when the **CaEnabled** parameter is set to **true**.
        self.certificate_id = certificate_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.certificate_id is not None:
            result['CertificateId'] = self.certificate_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CertificateId') is not None:
            self.certificate_id = m.get('CertificateId')

        return self

