# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_apig20240327 import models as main_models
from darabonba.model import DaraModel

class CreateDomainRequest(DaraModel):
    def __init__(
        self,
        ca_cert_identifier: str = None,
        cert_identifier: str = None,
        client_cacert: str = None,
        domain_scope: str = None,
        force_https: bool = None,
        gateway_type: str = None,
        http_2option: str = None,
        m_tlsenabled: bool = None,
        name: str = None,
        protocol: str = None,
        resource_group_id: str = None,
        tls_cipher_suites_config: main_models.TlsCipherSuitesConfig = None,
        tls_max: str = None,
        tls_min: str = None,
        client_token: str = None,
        dry_run: bool = None,
    ):
        # The CA certificate identifier. This parameter is optional for the Dedicated scope with HTTPS. It is not allowed for the Serverless scope and is not verified for the Dedicated scope with HTTP.
        self.ca_cert_identifier = ca_cert_identifier
        # The certificate identifier. This parameter is required for the Dedicated scope with HTTPS and must pass the submittable verification. It is not allowed for the Serverless scope and is not verified for the Dedicated scope with HTTP.
        self.cert_identifier = cert_identifier
        # The client CA certificate. This parameter is conditionally required for the Dedicated scope with HTTPS when MTLSEnabled is set to true. It is not allowed for the Serverless scope and is not verified for the Dedicated scope with HTTP.
        self.client_cacert = client_cacert
        # The scope of the domain name. Valid values: Dedicated (dedicated gateway domain name) and Serverless (serverless gateway domain name). Default value: Dedicated.
        self.domain_scope = domain_scope
        # Settings for the HTTPS protocol type. Specifies whether to enable forced HTTPS redirection. This parameter is required for the Serverless scope and the Dedicated scope with HTTPS. It is not verified for the Dedicated scope with HTTP.
        self.force_https = force_https
        # The gateway type. This parameter is optional. If this parameter is not specified, the default value is API.
        self.gateway_type = gateway_type
        # The HTTP/2 settings. Valid values: GlobalConfig (follows the global configuration), Open (enabled), and Close (disabled). Default value: GlobalConfig. This setting is supported only for HTTPS domain names in the Dedicated scope.
        self.http_2option = http_2option
        # Specifies whether to enable mTLS mutual authentication. This parameter is optional for the Dedicated scope with HTTPS. If this parameter is set to true, ClientCACert is required. This parameter is not allowed for the Serverless scope.
        self.m_tlsenabled = m_tlsenabled
        # The domain name. The name must be 1 to 128 characters in length, such as abc.com.
        # 
        # This parameter is required.
        self.name = name
        # The protocol type used by the domain name. Valid values: HTTP and HTTPS. This parameter is required for the Dedicated scope and is not allowed for the Serverless scope.
        self.protocol = protocol
        # The [resource group ID](https://help.aliyun.com/document_detail/151181.html).
        self.resource_group_id = resource_group_id
        # The TLS cipher suite configuration, which includes the configuration type, cipher suite name, and supported TLS versions. This configuration is supported only for HTTPS domain names in the Dedicated scope.
        self.tls_cipher_suites_config = tls_cipher_suites_config
        # The maximum TLS protocol version. This parameter is optional for the Dedicated scope with HTTPS. If this parameter is not specified, the value is derived from TlsMin and must be greater than or equal to TlsMin. This parameter is not allowed for the Serverless scope.
        self.tls_max = tls_max
        # The minimum TLS protocol version. This parameter is optional for the Dedicated scope with HTTPS. If this parameter is not specified, the default value is TLS 1.0. Valid values include TLS 1.0 to TLS 1.3, compatible with TLSv1.x. This parameter is not allowed for the Serverless scope.
        self.tls_min = tls_min
        # The idempotency token. The caller generates a globally unique value, such as a UUID, which cannot exceed 64 characters in length. Within approximately 24 hours after the first request succeeds, a repeated request with the same ClientToken and identical request parameters directly returns the domainId created by the first request without creating the domain name again. If the same ClientToken is used but the request parameters are different, IdempotentParameterMismatch is returned. If the first request is still being processed, IdempotentProcessing is returned. If this parameter is not specified, idempotency control is disabled, and the behavior is consistent with the existing version.
        self.client_token = client_token
        # Specifies whether to perform only a dry run. If this parameter is set to true, all synchronous verifications consistent with actual creation, including idempotency checks for existing test domain names, are executed, but no domain name is created and no side effects are generated. If this parameter is not specified or is set to false, the behavior is consistent with the existing version.
        self.dry_run = dry_run

    def validate(self):
        if self.tls_cipher_suites_config:
            self.tls_cipher_suites_config.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.ca_cert_identifier is not None:
            result['caCertIdentifier'] = self.ca_cert_identifier

        if self.cert_identifier is not None:
            result['certIdentifier'] = self.cert_identifier

        if self.client_cacert is not None:
            result['clientCACert'] = self.client_cacert

        if self.domain_scope is not None:
            result['domainScope'] = self.domain_scope

        if self.force_https is not None:
            result['forceHttps'] = self.force_https

        if self.gateway_type is not None:
            result['gatewayType'] = self.gateway_type

        if self.http_2option is not None:
            result['http2Option'] = self.http_2option

        if self.m_tlsenabled is not None:
            result['mTLSEnabled'] = self.m_tlsenabled

        if self.name is not None:
            result['name'] = self.name

        if self.protocol is not None:
            result['protocol'] = self.protocol

        if self.resource_group_id is not None:
            result['resourceGroupId'] = self.resource_group_id

        if self.tls_cipher_suites_config is not None:
            result['tlsCipherSuitesConfig'] = self.tls_cipher_suites_config.to_map()

        if self.tls_max is not None:
            result['tlsMax'] = self.tls_max

        if self.tls_min is not None:
            result['tlsMin'] = self.tls_min

        if self.client_token is not None:
            result['clientToken'] = self.client_token

        if self.dry_run is not None:
            result['dryRun'] = self.dry_run

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('caCertIdentifier') is not None:
            self.ca_cert_identifier = m.get('caCertIdentifier')

        if m.get('certIdentifier') is not None:
            self.cert_identifier = m.get('certIdentifier')

        if m.get('clientCACert') is not None:
            self.client_cacert = m.get('clientCACert')

        if m.get('domainScope') is not None:
            self.domain_scope = m.get('domainScope')

        if m.get('forceHttps') is not None:
            self.force_https = m.get('forceHttps')

        if m.get('gatewayType') is not None:
            self.gateway_type = m.get('gatewayType')

        if m.get('http2Option') is not None:
            self.http_2option = m.get('http2Option')

        if m.get('mTLSEnabled') is not None:
            self.m_tlsenabled = m.get('mTLSEnabled')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('protocol') is not None:
            self.protocol = m.get('protocol')

        if m.get('resourceGroupId') is not None:
            self.resource_group_id = m.get('resourceGroupId')

        if m.get('tlsCipherSuitesConfig') is not None:
            temp_model = main_models.TlsCipherSuitesConfig()
            self.tls_cipher_suites_config = temp_model.from_map(m.get('tlsCipherSuitesConfig'))

        if m.get('tlsMax') is not None:
            self.tls_max = m.get('tlsMax')

        if m.get('tlsMin') is not None:
            self.tls_min = m.get('tlsMin')

        if m.get('clientToken') is not None:
            self.client_token = m.get('clientToken')

        if m.get('dryRun') is not None:
            self.dry_run = m.get('dryRun')

        return self

