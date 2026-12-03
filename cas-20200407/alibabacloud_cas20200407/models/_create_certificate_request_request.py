# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_cas20200407 import models as main_models
from darabonba.model import DaraModel

class CreateCertificateRequestRequest(DaraModel):
    def __init__(
        self,
        domain: str = None,
        email: str = None,
        phone: str = None,
        product_code: str = None,
        tags: List[main_models.CreateCertificateRequestRequestTags] = None,
        username: str = None,
        validate_type: str = None,
    ):
        # The domain name to bind to the certificate. You can specify only one domain name.
        # 
        # > The domain name must match the specification of the certificate to apply for, which is specified by the **ProductCode** parameter. When you apply for a single-domain certificate, you must specify a single domain name. When you apply for a wildcard certificate, you must specify a wildcard domain name, such as `*.aliyundoc.com`.
        # 
        # This parameter is required.
        self.domain = domain
        # The email address of the contact for the application.
        # 
        # This parameter is required.
        self.email = email
        # The mobile phone number of the contact for the application.
        # 
        # This parameter is required.
        self.phone = phone
        # The specification of the certificate to apply for. Valid values:
        # 
        # - **digicert-free-1-free** (default): a free 3-month DV certificate for individual testing. Available only on the Alibaba Cloud China site.
        # - **symantec-free-1-free**: a 12-month DV certificate for individual testing (Pro). Available only on the Alibaba Cloud China site.
        # - **symantec-dv-1-starter**: a DigiCert DV wildcard certificate.
        # 
        # - **geotrust-dv-1-starter**: a GeoTrust DV single-domain certificate.
        # - **geotrust-dv-w-starter**: a GeoTrust DV wildcard certificate.
        # 
        # - **globalsign-dv-1-personal**: a GlobalSign DV single-domain certificate.
        # - **globalsign-dv-w-advanced**: a GlobalSign DV wildcard certificate.
        self.product_code = product_code
        # The list of tags.
        self.tags = tags
        # The name of the contact for the application.
        # 
        # This parameter is required.
        self.username = username
        # The verification method for domain name ownership. Valid values:
        # 
        # - **DNS**: DNS verification. You can verify the ownership of the domain name by adding a TXT DNS record for the domain name on the DNS management platform. You must have the management permissions on DNS resolution to complete the verification.
        # 
        # - **FILE**: file verification. You can verify the ownership of the domain name by creating a specified file on the domain name server. You must have the administrator permissions on the domain name server to complete the verification.
        # 
        # For more information about the two verification methods, see [How do I configure domain name authorization verification?](https://help.aliyun.com/document_detail/48016.html).
        # 
        # This parameter is required.
        self.validate_type = validate_type

    def validate(self):
        if self.tags:
            for v1 in self.tags:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.domain is not None:
            result['Domain'] = self.domain

        if self.email is not None:
            result['Email'] = self.email

        if self.phone is not None:
            result['Phone'] = self.phone

        if self.product_code is not None:
            result['ProductCode'] = self.product_code

        result['Tags'] = []
        if self.tags is not None:
            for k1 in self.tags:
                result['Tags'].append(k1.to_map() if k1 else None)

        if self.username is not None:
            result['Username'] = self.username

        if self.validate_type is not None:
            result['ValidateType'] = self.validate_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Domain') is not None:
            self.domain = m.get('Domain')

        if m.get('Email') is not None:
            self.email = m.get('Email')

        if m.get('Phone') is not None:
            self.phone = m.get('Phone')

        if m.get('ProductCode') is not None:
            self.product_code = m.get('ProductCode')

        self.tags = []
        if m.get('Tags') is not None:
            for k1 in m.get('Tags'):
                temp_model = main_models.CreateCertificateRequestRequestTags()
                self.tags.append(temp_model.from_map(k1))

        if m.get('Username') is not None:
            self.username = m.get('Username')

        if m.get('ValidateType') is not None:
            self.validate_type = m.get('ValidateType')

        return self

class CreateCertificateRequestRequestTags(DaraModel):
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

