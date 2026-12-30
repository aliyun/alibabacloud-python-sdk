# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_epg20260715 import models as main_models
from darabonba.model import DaraModel

class UpdateEgressProxyGatewayAttributeRequest(DaraModel):
    def __init__(
        self,
        add_listener_properties: List[main_models.UpdateEgressProxyGatewayAttributeRequestAddListenerProperties] = None,
        client_token: str = None,
        default_egress_proxy_ip_pool_id: str = None,
        description: str = None,
        dry_run: bool = None,
        egress_proxy_gateway_id: str = None,
        egress_proxy_gateway_name: str = None,
        remove_listener_properties: List[main_models.UpdateEgressProxyGatewayAttributeRequestRemoveListenerProperties] = None,
        tls_intercept_properties: main_models.UpdateEgressProxyGatewayAttributeRequestTlsInterceptProperties = None,
    ):
        # The listeners to add.
        # 
        # Listeners in the same gateway instance cannot use the same port.
        self.add_listener_properties = add_listener_properties
        # The client token that is used to ensure the idempotence of the request.
        # 
        # You can use the client to generate the value, but you must ensure that it is unique among different requests. The client token can contain only ASCII characters.
        # 
        # > Note If you do not specify this parameter, the system automatically uses the RequestId of the API request as the client token. The RequestId of each API request is unique.
        self.client_token = client_token
        # The ID of the default egress IP pool.
        self.default_egress_proxy_ip_pool_id = default_egress_proxy_ip_pool_id
        # The description of the egress proxy gateway instance.
        # 
        # The description must be 2 to 256 characters in length and can contain Chinese characters, letters, digits, commas (,), periods (.), semicolons (;), forward slashes (/), at signs (@), underscores (_), and hyphens (-).
        self.description = description
        # Specifies whether to perform a dry run. Valid values:
        # 
        # - **true**: performs a dry run without updating the gateway information. The system checks whether required parameters are specified, the request format is valid, and service limits are met. If the request fails the dry run, an error message is returned. If the request passes the dry run, the DryRunOperation error code is returned.
        # 
        # - **false** (default): performs a dry run and sends the actual request. If the request passes the dry run, an HTTP 2xx status code is returned and the operation is performed.
        self.dry_run = dry_run
        # The ID of the egress proxy gateway instance.
        # 
        # This parameter is required.
        self.egress_proxy_gateway_id = egress_proxy_gateway_id
        # The name of the egress proxy gateway instance.
        # 
        # The name must be 2 to 128 characters in length. It must start with a letter or a Chinese character and can contain Chinese characters, letters, digits, periods (.), underscores (_), and hyphens (-).
        self.egress_proxy_gateway_name = egress_proxy_gateway_name
        # The listeners to remove.
        self.remove_listener_properties = remove_listener_properties
        # The TLS interception configuration of the egress proxy gateway instance.
        self.tls_intercept_properties = tls_intercept_properties

    def validate(self):
        if self.add_listener_properties:
            for v1 in self.add_listener_properties:
                 if v1:
                    v1.validate()
        if self.remove_listener_properties:
            for v1 in self.remove_listener_properties:
                 if v1:
                    v1.validate()
        if self.tls_intercept_properties:
            self.tls_intercept_properties.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['AddListenerProperties'] = []
        if self.add_listener_properties is not None:
            for k1 in self.add_listener_properties:
                result['AddListenerProperties'].append(k1.to_map() if k1 else None)

        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.default_egress_proxy_ip_pool_id is not None:
            result['DefaultEgressProxyIpPoolId'] = self.default_egress_proxy_ip_pool_id

        if self.description is not None:
            result['Description'] = self.description

        if self.dry_run is not None:
            result['DryRun'] = self.dry_run

        if self.egress_proxy_gateway_id is not None:
            result['EgressProxyGatewayId'] = self.egress_proxy_gateway_id

        if self.egress_proxy_gateway_name is not None:
            result['EgressProxyGatewayName'] = self.egress_proxy_gateway_name

        result['RemoveListenerProperties'] = []
        if self.remove_listener_properties is not None:
            for k1 in self.remove_listener_properties:
                result['RemoveListenerProperties'].append(k1.to_map() if k1 else None)

        if self.tls_intercept_properties is not None:
            result['TlsInterceptProperties'] = self.tls_intercept_properties.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.add_listener_properties = []
        if m.get('AddListenerProperties') is not None:
            for k1 in m.get('AddListenerProperties'):
                temp_model = main_models.UpdateEgressProxyGatewayAttributeRequestAddListenerProperties()
                self.add_listener_properties.append(temp_model.from_map(k1))

        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('DefaultEgressProxyIpPoolId') is not None:
            self.default_egress_proxy_ip_pool_id = m.get('DefaultEgressProxyIpPoolId')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('DryRun') is not None:
            self.dry_run = m.get('DryRun')

        if m.get('EgressProxyGatewayId') is not None:
            self.egress_proxy_gateway_id = m.get('EgressProxyGatewayId')

        if m.get('EgressProxyGatewayName') is not None:
            self.egress_proxy_gateway_name = m.get('EgressProxyGatewayName')

        self.remove_listener_properties = []
        if m.get('RemoveListenerProperties') is not None:
            for k1 in m.get('RemoveListenerProperties'):
                temp_model = main_models.UpdateEgressProxyGatewayAttributeRequestRemoveListenerProperties()
                self.remove_listener_properties.append(temp_model.from_map(k1))

        if m.get('TlsInterceptProperties') is not None:
            temp_model = main_models.UpdateEgressProxyGatewayAttributeRequestTlsInterceptProperties()
            self.tls_intercept_properties = temp_model.from_map(m.get('TlsInterceptProperties'))

        return self

class UpdateEgressProxyGatewayAttributeRequestTlsInterceptProperties(DaraModel):
    def __init__(
        self,
        private_ca_certificate_id: str = None,
        tls_intercept_mode: str = None,
    ):
        # The ID of the private CA certificate.
        # 
        # - This parameter is required when **TlsInterceptMode** is set to **enable**.
        # - Do not specify this parameter when **TlsInterceptMode** is set to **disable**.
        self.private_ca_certificate_id = private_ca_certificate_id
        # Specifies whether to enable TLS interception. Valid values:
        # 
        # - **enable**: enables TLS interception.
        # 
        # - **disable**: disables TLS interception.
        # 
        # This parameter is required.
        self.tls_intercept_mode = tls_intercept_mode

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.private_ca_certificate_id is not None:
            result['PrivateCaCertificateId'] = self.private_ca_certificate_id

        if self.tls_intercept_mode is not None:
            result['TlsInterceptMode'] = self.tls_intercept_mode

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('PrivateCaCertificateId') is not None:
            self.private_ca_certificate_id = m.get('PrivateCaCertificateId')

        if m.get('TlsInterceptMode') is not None:
            self.tls_intercept_mode = m.get('TlsInterceptMode')

        return self

class UpdateEgressProxyGatewayAttributeRequestRemoveListenerProperties(DaraModel):
    def __init__(
        self,
        port: int = None,
        protocol: str = None,
    ):
        # The listener port number.
        # 
        # Valid values: **1** to **65535**.
        # 
        # This parameter is required.
        self.port = port
        # The protocol type of the listener. Valid values:
        # 
        # - **HTTP**: HTTP.
        # 
        # - **HTTPS**: HTTPS.
        # 
        # This parameter is required.
        self.protocol = protocol

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.port is not None:
            result['Port'] = self.port

        if self.protocol is not None:
            result['Protocol'] = self.protocol

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Port') is not None:
            self.port = m.get('Port')

        if m.get('Protocol') is not None:
            self.protocol = m.get('Protocol')

        return self

class UpdateEgressProxyGatewayAttributeRequestAddListenerProperties(DaraModel):
    def __init__(
        self,
        port: int = None,
        protocol: str = None,
    ):
        # The listener port number.
        # 
        # Valid values: **1** to **65535**.
        # 
        # This parameter is required.
        self.port = port
        # The protocol type of the listener. Valid values:
        # 
        # - **HTTP**: HTTP.
        # 
        # - **HTTPS**: HTTPS.
        # 
        # This parameter is required.
        self.protocol = protocol

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.port is not None:
            result['Port'] = self.port

        if self.protocol is not None:
            result['Protocol'] = self.protocol

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Port') is not None:
            self.port = m.get('Port')

        if m.get('Protocol') is not None:
            self.protocol = m.get('Protocol')

        return self

