# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_cas20200407 import models as main_models
from darabonba.model import DaraModel

class CreateCertificateWithCsrRequestRequest(DaraModel):
    def __init__(
        self,
        csr: str = None,
        email: str = None,
        phone: str = None,
        product_code: str = None,
        tags: List[main_models.CreateCertificateWithCsrRequestRequestTags] = None,
        username: str = None,
        validate_type: str = None,
    ):
        # The content of the existing CSR file.  
        # The key type of the CSR file must be RSA or ECC. If the RSA algorithm is used, the key length must be greater than or equal to 2048 bits. For more information about how to create a CSR file, see [How to create a CSR file](https://help.aliyun.com/document_detail/42218.html).  <props="china">You can also create a CSR in the [Certificate Management Service console](https://yundunnext.console.aliyun.com/?&p=cas). For more information, see [Create a CSR](https://help.aliyun.com/document_detail/313297.html).  
        # A CSR is digital certificate signing request file that contains your server and company information. When you apply for digital certificate, you must submit the CSR file to the CA for review. After the CA signs the CSR file with the private key of the root certificate, digital certificate public key file (the SSL certificate issued to you) is generated.
        # 
        # > The **CN** field in the CSR specifies the domain name bound to the certificate.
        # 
        # This parameter is required.
        self.csr = csr
        # The email address of the contact for the application.
        # 
        # This parameter is required.
        self.email = email
        # The mobile phone number of the contact for the application.
        # 
        # This parameter is required.
        self.phone = phone
        # The certificate specification for which you want to apply. Valid values:
        # 
        # - **digicert-free-1-free** (default): a 3-month free DV certificate for individual testing. Available only on the China site.
        # - **symantec-free-1-free**: a 12-month pro DV certificate for individual testing. Available only on the China site.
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
        # The validation method for domain name ownership. Valid values:
        # 
        # - **DNS**: DNS validation. You can validate the ownership of the domain name by adding a TXT DNS record for the domain name on the DNS management platform. You must have the management permissions on DNS resolution to complete the validation.
        # - **FILE**: file validation. You can validate the ownership of the domain name by creating a specified file on the domain name server. You must have the administrator permissions on the domain name server to complete the validation.
        # 
        # For more information about the two validation methods, see [How do I configure domain name ownership validation?](https://help.aliyun.com/document_detail/48016.html).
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
        if self.csr is not None:
            result['Csr'] = self.csr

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
        if m.get('Csr') is not None:
            self.csr = m.get('Csr')

        if m.get('Email') is not None:
            self.email = m.get('Email')

        if m.get('Phone') is not None:
            self.phone = m.get('Phone')

        if m.get('ProductCode') is not None:
            self.product_code = m.get('ProductCode')

        self.tags = []
        if m.get('Tags') is not None:
            for k1 in m.get('Tags'):
                temp_model = main_models.CreateCertificateWithCsrRequestRequestTags()
                self.tags.append(temp_model.from_map(k1))

        if m.get('Username') is not None:
            self.username = m.get('Username')

        if m.get('ValidateType') is not None:
            self.validate_type = m.get('ValidateType')

        return self

class CreateCertificateWithCsrRequestRequestTags(DaraModel):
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

