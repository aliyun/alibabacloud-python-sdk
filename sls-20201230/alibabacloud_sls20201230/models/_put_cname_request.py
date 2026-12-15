# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_sls20201230 import models as main_models
from darabonba.model import DaraModel

class PutCnameRequest(DaraModel):
    def __init__(
        self,
        certificate_configuration: main_models.PutCnameRequestCertificateConfiguration = None,
        domain: str = None,
    ):
        # The HTTPS certificate configuration object. If this parameter is not passed, no certificate is managed for new bindings, and the original certificate configuration is retained for existing domain names.
        self.certificate_configuration = certificate_configuration
        # The custom domain name to be bound or whose certificate configuration is to be updated. Only standard lowercase ASCII domain names are supported. Uppercase letters and trailing dots (`.`) are not supported.
        # 
        # This parameter is required.
        self.domain = domain

    def validate(self):
        if self.certificate_configuration:
            self.certificate_configuration.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.certificate_configuration is not None:
            result['certificateConfiguration'] = self.certificate_configuration.to_map()

        if self.domain is not None:
            result['domain'] = self.domain

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('certificateConfiguration') is not None:
            temp_model = main_models.PutCnameRequestCertificateConfiguration()
            self.certificate_configuration = temp_model.from_map(m.get('certificateConfiguration'))

        if m.get('domain') is not None:
            self.domain = m.get('domain')

        return self

class PutCnameRequestCertificateConfiguration(DaraModel):
    def __init__(
        self,
        cert_identifier: str = None,
        delete_certificate: bool = None,
        private_key: str = None,
        public_key: str = None,
    ):
        # The unique identifier of the certificate in Alibaba Cloud Certificate Management Service. The certificate must belong to the Alibaba Cloud account where the target project resides. This parameter is mutually exclusive with `publicKey` and `privateKey`, and cannot be passed together with `deleteCertificate: true`.
        self.cert_identifier = cert_identifier
        # Specifies whether to clear the managed certificate for the current domain name and disable HTTPS. Default value: `false`. If this parameter is set to `true`, you cannot pass `certIdentifier`, `publicKey`, or `privateKey` at the same time. Valid values:
        # 
        # - `true`: Clears the managed certificate.
        # - `false`: Does not clear the managed certificate.
        self.delete_certificate = delete_certificate
        # The PEM-encoded, password-free private key. The size must not exceed 20 KB. This parameter must be passed in pairs with `publicKey` and is mutually exclusive with `certIdentifier` and `deleteCertificate: true`.
        self.private_key = private_key
        # The PEM-encoded public key certificate, which supports certificate chains. The size must not exceed 20 KB. This parameter must be passed in pairs with `privateKey` and is mutually exclusive with `certIdentifier` and `deleteCertificate: true`.
        self.public_key = public_key

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cert_identifier is not None:
            result['certIdentifier'] = self.cert_identifier

        if self.delete_certificate is not None:
            result['deleteCertificate'] = self.delete_certificate

        if self.private_key is not None:
            result['privateKey'] = self.private_key

        if self.public_key is not None:
            result['publicKey'] = self.public_key

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('certIdentifier') is not None:
            self.cert_identifier = m.get('certIdentifier')

        if m.get('deleteCertificate') is not None:
            self.delete_certificate = m.get('deleteCertificate')

        if m.get('privateKey') is not None:
            self.private_key = m.get('privateKey')

        if m.get('publicKey') is not None:
            self.public_key = m.get('publicKey')

        return self

