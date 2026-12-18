# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_eventbridge20200401 import models as main_models
from darabonba.model import DaraModel

class SinkHttpsParameters(DaraModel):
    def __init__(
        self,
        body: main_models.SinkHttpsParametersBody = None,
        method: str = None,
        network_type: str = None,
        security_group_id: str = None,
        tls_ca_cert_id: main_models.SinkHttpsParametersTlsCaCertId = None,
        tls_client_cert_id: main_models.SinkHttpsParametersTlsClientCertId = None,
        tls_enabled: main_models.SinkHttpsParametersTlsEnabled = None,
        tls_protocols: main_models.SinkHttpsParametersTlsProtocols = None,
        tls_role_name: main_models.SinkHttpsParametersTlsRoleName = None,
        tls_verify_hostname: main_models.SinkHttpsParametersTlsVerifyHostname = None,
        token: str = None,
        url: main_models.SinkHttpsParametersURL = None,
        v_switch_ids: str = None,
        vpc_id: str = None,
    ):
        # HTTP Body
        self.body = body
        # The HTTP method.
        self.method = method
        # The network type. Valid values: PrivateNetwork and PublicNetwork.
        self.network_type = network_type
        # The security group.
        self.security_group_id = security_group_id
        # The ID of the CA trust certificate. This parameter is required when TLS is enabled. The ID refers to the CA certificate uploaded in Certificate Management Service (CAS). It is used to verify the validity of the HTTPS server certificate and prevent man-in-the-middle attacks.
        self.tls_ca_cert_id = tls_ca_cert_id
        # The ID of the client certificate. This parameter is required for mutual TLS (mTLS) authentication. The ID refers to the client certificate uploaded in CAS. After this parameter is configured, mTLS authentication is enabled, and the HTTPS server verifies the identity of the client.
        self.tls_client_cert_id = tls_client_cert_id
        # Specifies whether to enable custom TLS configuration. Valid values:
        # - true: Enabled.
        # - false: Disabled.
        # If enabled, you can configure one-way or mutual TLS (mTLS) authentication by using TlsCaCertId and TlsClientCertId.
        self.tls_enabled = tls_enabled
        # The allowed TLS TLS versions. Separate multiple versions with commas (,). If this parameter is not specified, the default TLS versions of the server are used.
        self.tls_protocols = tls_protocols
        # The name of the RAM role. This role provides authorization for the event bus EventBridge to read the certificate content in CAS. You must create the role in the Resource Access Management (RAM) console and update the Settings to set the trusted service to the event bus.
        self.tls_role_name = tls_role_name
        # Specifies whether to verify the hostname in the server certificate. Valid values:
        # - true: Verified.
        # - false: Not verified.
        # Default value: true.
        self.tls_verify_hostname = tls_verify_hostname
        # HTTP Token
        self.token = token
        # The HTTP/HTTPS URL.
        self.url = url
        # The vSwitch IDs.
        self.v_switch_ids = v_switch_ids
        # vpc ID
        self.vpc_id = vpc_id

    def validate(self):
        if self.body:
            self.body.validate()
        if self.tls_ca_cert_id:
            self.tls_ca_cert_id.validate()
        if self.tls_client_cert_id:
            self.tls_client_cert_id.validate()
        if self.tls_enabled:
            self.tls_enabled.validate()
        if self.tls_protocols:
            self.tls_protocols.validate()
        if self.tls_role_name:
            self.tls_role_name.validate()
        if self.tls_verify_hostname:
            self.tls_verify_hostname.validate()
        if self.url:
            self.url.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.body is not None:
            result['Body'] = self.body.to_map()

        if self.method is not None:
            result['Method'] = self.method

        if self.network_type is not None:
            result['NetworkType'] = self.network_type

        if self.security_group_id is not None:
            result['SecurityGroupId'] = self.security_group_id

        if self.tls_ca_cert_id is not None:
            result['TlsCaCertId'] = self.tls_ca_cert_id.to_map()

        if self.tls_client_cert_id is not None:
            result['TlsClientCertId'] = self.tls_client_cert_id.to_map()

        if self.tls_enabled is not None:
            result['TlsEnabled'] = self.tls_enabled.to_map()

        if self.tls_protocols is not None:
            result['TlsProtocols'] = self.tls_protocols.to_map()

        if self.tls_role_name is not None:
            result['TlsRoleName'] = self.tls_role_name.to_map()

        if self.tls_verify_hostname is not None:
            result['TlsVerifyHostname'] = self.tls_verify_hostname.to_map()

        if self.token is not None:
            result['Token'] = self.token

        if self.url is not None:
            result['URL'] = self.url.to_map()

        if self.v_switch_ids is not None:
            result['VSwitchIds'] = self.v_switch_ids

        if self.vpc_id is not None:
            result['VpcId'] = self.vpc_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Body') is not None:
            temp_model = main_models.SinkHttpsParametersBody()
            self.body = temp_model.from_map(m.get('Body'))

        if m.get('Method') is not None:
            self.method = m.get('Method')

        if m.get('NetworkType') is not None:
            self.network_type = m.get('NetworkType')

        if m.get('SecurityGroupId') is not None:
            self.security_group_id = m.get('SecurityGroupId')

        if m.get('TlsCaCertId') is not None:
            temp_model = main_models.SinkHttpsParametersTlsCaCertId()
            self.tls_ca_cert_id = temp_model.from_map(m.get('TlsCaCertId'))

        if m.get('TlsClientCertId') is not None:
            temp_model = main_models.SinkHttpsParametersTlsClientCertId()
            self.tls_client_cert_id = temp_model.from_map(m.get('TlsClientCertId'))

        if m.get('TlsEnabled') is not None:
            temp_model = main_models.SinkHttpsParametersTlsEnabled()
            self.tls_enabled = temp_model.from_map(m.get('TlsEnabled'))

        if m.get('TlsProtocols') is not None:
            temp_model = main_models.SinkHttpsParametersTlsProtocols()
            self.tls_protocols = temp_model.from_map(m.get('TlsProtocols'))

        if m.get('TlsRoleName') is not None:
            temp_model = main_models.SinkHttpsParametersTlsRoleName()
            self.tls_role_name = temp_model.from_map(m.get('TlsRoleName'))

        if m.get('TlsVerifyHostname') is not None:
            temp_model = main_models.SinkHttpsParametersTlsVerifyHostname()
            self.tls_verify_hostname = temp_model.from_map(m.get('TlsVerifyHostname'))

        if m.get('Token') is not None:
            self.token = m.get('Token')

        if m.get('URL') is not None:
            temp_model = main_models.SinkHttpsParametersURL()
            self.url = temp_model.from_map(m.get('URL'))

        if m.get('VSwitchIds') is not None:
            self.v_switch_ids = m.get('VSwitchIds')

        if m.get('VpcId') is not None:
            self.vpc_id = m.get('VpcId')

        return self

class SinkHttpsParametersURL(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # Form
        self.form = form
        # Template
        self.template = template
        # Value
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class SinkHttpsParametersTlsVerifyHostname(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The method used to generate the parameter value. Valid values:
        # - CONSTANT: Constant.
        # - JSONPATH: Extracted from the event content.
        # - TEMPLATE: Template.
        # Default value: CONSTANT.
        self.form = form
        # The template content. This parameter is required when Form is set to TEMPLATE.
        self.template = template
        # The parameter value. Specify whether to verify the hostname in the server certificate. Valid values: true and false.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class SinkHttpsParametersTlsRoleName(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The method used to generate the parameter value. Valid values:
        # - CONSTANT: Constant.
        # - JSONPATH: Extracted from the event content.
        # - TEMPLATE: Template.
        # Default value: CONSTANT.
        self.form = form
        # The template content. This parameter is required when Form is set to TEMPLATE.
        self.template = template
        # The parameter value. Specify the name of the RAM role.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class SinkHttpsParametersTlsProtocols(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The method used to generate the parameter value. Valid values:
        # - CONSTANT: Constant.
        # - JSONPATH: Extracted from the event content.
        # - TEMPLATE: Template.
        # Default value: CONSTANT.
        self.form = form
        # The template content. This parameter is required when Form is set to TEMPLATE.
        self.template = template
        # The parameter value. Specify the allowed TLS protocol versions. Separate multiple versions with commas (,).
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class SinkHttpsParametersTlsEnabled(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The method used to generate the parameter value. Valid values:
        # - CONSTANT: Constant.
        # - JSONPATH: Extracted from the event content.
        # - TEMPLATE: Template.
        # Default value: CONSTANT.
        self.form = form
        # The template content. This parameter is required when Form is set to TEMPLATE.
        self.template = template
        # The parameter value. Specify whether to enable TLS. Valid values: true and false.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class SinkHttpsParametersTlsClientCertId(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The method used to generate the parameter value. Valid values:
        # - CONSTANT: Constant.
        # - JSONPATH: Extracted from the event content.
        # - TEMPLATE: Template.
        # Default value: CONSTANT.
        self.form = form
        # The template content. This parameter is required when Form is set to TEMPLATE.
        self.template = template
        # The parameter value. Specify the ID of the client certificate in CAS.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class SinkHttpsParametersTlsCaCertId(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The method used to generate the parameter value. Valid values:
        # - CONSTANT: Constant.
        # - JSONPATH: Extracted from the event content.
        # - TEMPLATE: Template.
        # Default value: CONSTANT.
        self.form = form
        # The template content. This parameter is required when Form is set to TEMPLATE.
        self.template = template
        # The parameter value. Specify the ID of the CA certificate in CAS.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class SinkHttpsParametersBody(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # Form
        self.form = form
        # Template
        self.template = template
        # Value
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

