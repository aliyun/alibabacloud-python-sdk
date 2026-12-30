# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_cas20200630 import models as main_models
from darabonba.model import DaraModel

class CreateClientCertificateRequest(DaraModel):
    def __init__(
        self,
        after_time: int = None,
        algorithm: str = None,
        alias_name: str = None,
        asynchronous_flag: bool = None,
        before_time: int = None,
        client_token: str = None,
        common_name: str = None,
        country: str = None,
        custom_identifier: str = None,
        days: int = None,
        enable_crl: int = None,
        immediately: int = None,
        locality: str = None,
        months: int = None,
        organization: str = None,
        organization_unit: str = None,
        parent_identifier: str = None,
        resource_group_id: str = None,
        san_type: int = None,
        san_value: str = None,
        state: str = None,
        tags: List[main_models.CreateClientCertificateRequestTags] = None,
        years: int = None,
    ):
        # The expiration time of the client certificate. The value is a UNIX timestamp. Unit: seconds.
        # >The **BeforeTime** and **AfterTime** parameters must be both empty or both specified.
        self.after_time = after_time
        # The key algorithm of the client certificate. The key algorithm is in the `<Encryption algorithm>_<Key length>` format. Valid values:
        # 
        # - **RSA_1024**: Corresponds to the Sha256WithRSA signature algorithm.
        # - **RSA_2048**: Corresponds to the Sha256WithRSA signature algorithm.
        # - **RSA_4096**: Corresponds to the Sha256WithRSA signature algorithm.
        # - **ECC_256**: Corresponds to the Sha256WithECDSA signature algorithm.
        # - **ECC_384**: Corresponds to the Sha256WithECDSA signature algorithm.
        # - **ECC_512**: Corresponds to the Sha256WithECDSA signature algorithm.
        # - **SM2_256**: Corresponds to the SM3WithSM2 signature algorithm.
        # 
        # The encryption algorithm of the client certificate must be the same as that of the subordinate CA certificate, but the key length can be different. For example, if the key algorithm of the subordinate CA certificate is RSA_2048, the key algorithm of the client certificate must be RSA_1024, RSA_2048, or RSA_4096.
        # 
        # >You can call [DescribeCACertificate](https://help.aliyun.com/document_detail/465954.html) to query the key algorithm of the subordinate CA certificate.
        self.algorithm = algorithm
        # The name of the issued certificate.
        self.alias_name = alias_name
        # The asynchronous processing flag. If you set this parameter to true, the backend service applies for the certificate asynchronously. After the request is submitted, you can call the ListClientCertificate operation to obtain the latest certificate.
        self.asynchronous_flag = asynchronous_flag
        # The issuance time of the client certificate. The value is a UNIX timestamp. The default value is the time when you call this operation. Unit: seconds.
        # 
        # >The **BeforeTime** and **AfterTime** parameters must be both empty or both specified.
        self.before_time = before_time
        # The client token that is used to ensure the idempotence of the request. You can use the client to generate the value, but you must ensure that it is unique among different requests. The token can contain only ASCII characters and cannot exceed 64 characters in length.
        self.client_token = client_token
        # The name of the certificate subject. The subject of a client authentication certificate is typically a natural person, company, organization, or application. Enter the common name of the subject. Examples: Zhang San, Alibaba, Alibaba Cloud Cryptography Platform, and Tmall Genie.
        self.common_name = common_name
        # The country or region. Default value: CN.
        self.country = country
        # The custom identifier, which serves as a unique key.
        self.custom_identifier = custom_identifier
        # The validity period of the client certificate. Unit: days.
        # The **Days**, **BeforeTime**, and **AfterTime** parameters cannot be left empty at the same time. The **BeforeTime** and **AfterTime** parameters must be both empty or both specified. The configuration instructions are as follows:
        # 
        # - If you specify the **Days** parameter, you can choose to specify both the **BeforeTime** and **AfterTime** parameters or leave them empty.
        # - If you do not specify the **Days** parameter, you must specify both the **BeforeTime** and **AfterTime** parameters.
        # 
        # >- If you specify the **Days**, **BeforeTime**, and **AfterTime** parameters at the same time, the validity period of the client certificate is subject to the value of the **Days** parameter.
        # - The validity period of the client certificate cannot exceed the validity period of the subordinate CA certificate. You can call [DescribeCACertificate](https://help.aliyun.com/document_detail/465954.html) to view the validity period of the subordinate CA certificate.
        self.days = days
        # Specifies whether to include the Certificate Revocation List (CRL) URL. Valid values:
        # 
        # - **0**: No.
        # - **1**: Yes.
        self.enable_crl = enable_crl
        # Specifies whether to immediately return the digital certificate. Valid values:
        # - **0**: Does not return the certificate. This is the default value.
        # - **1**: Returns the certificate.
        # - **2**: Returns the certificate and its certificate chain.
        self.immediately = immediately
        # The name of the city where the organization is located. Chinese and English characters are supported. The default value is the name of the city where the organization of the subordinate CA certificate that issues the certificate is located.
        self.locality = locality
        # The purchase duration of the certificate. Unit: months.
        self.months = months
        # The name of the organization. Default value: Alibaba Inc.
        self.organization = organization
        # The name of the organizational unit. Default value: Aliyun CDN.
        self.organization_unit = organization_unit
        # The unique identifier of the subordinate CA certificate that issues the certificate. The private CA instance (PrivateCaInstanceId) bound to the subordinate CA must be valid and not expired.
        # >You can call [DescribeCACertificateList] to query the unique identifier of the subordinate CA certificate.
        self.parent_identifier = parent_identifier
        # The ID of the resource group.
        self.resource_group_id = resource_group_id
        # The type of the Subject Alternative Name (SAN) extension supported by the client certificate. Valid values:
        # 
        # - **1**: Email address.
        # - **6**: Uniform Resource Identifier (URI).
        self.san_type = san_type
        # The specific extension information of the client certificate. You can specify multiple extensions. Separate multiple extensions with commas (,).
        self.san_value = san_value
        # <props="china">The name of the province, municipality, or autonomous region where the organization is located. Chinese and English characters are supported. The default value is the name of the province, municipality, or autonomous region where the organization of the subordinate CA certificate that issues the certificate is located.
        # <props="intl">The name of the province or state where the organization is located. Chinese and English characters are supported. The default value is the name of the province or state where the organization of the subordinate CA certificate that issues the certificate is located.
        self.state = state
        # The list of tags.
        self.tags = tags
        # The purchase duration of the certificate. Unit: years.
        self.years = years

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
        if self.after_time is not None:
            result['AfterTime'] = self.after_time

        if self.algorithm is not None:
            result['Algorithm'] = self.algorithm

        if self.alias_name is not None:
            result['AliasName'] = self.alias_name

        if self.asynchronous_flag is not None:
            result['AsynchronousFlag'] = self.asynchronous_flag

        if self.before_time is not None:
            result['BeforeTime'] = self.before_time

        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.common_name is not None:
            result['CommonName'] = self.common_name

        if self.country is not None:
            result['Country'] = self.country

        if self.custom_identifier is not None:
            result['CustomIdentifier'] = self.custom_identifier

        if self.days is not None:
            result['Days'] = self.days

        if self.enable_crl is not None:
            result['EnableCrl'] = self.enable_crl

        if self.immediately is not None:
            result['Immediately'] = self.immediately

        if self.locality is not None:
            result['Locality'] = self.locality

        if self.months is not None:
            result['Months'] = self.months

        if self.organization is not None:
            result['Organization'] = self.organization

        if self.organization_unit is not None:
            result['OrganizationUnit'] = self.organization_unit

        if self.parent_identifier is not None:
            result['ParentIdentifier'] = self.parent_identifier

        if self.resource_group_id is not None:
            result['ResourceGroupId'] = self.resource_group_id

        if self.san_type is not None:
            result['SanType'] = self.san_type

        if self.san_value is not None:
            result['SanValue'] = self.san_value

        if self.state is not None:
            result['State'] = self.state

        result['Tags'] = []
        if self.tags is not None:
            for k1 in self.tags:
                result['Tags'].append(k1.to_map() if k1 else None)

        if self.years is not None:
            result['Years'] = self.years

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AfterTime') is not None:
            self.after_time = m.get('AfterTime')

        if m.get('Algorithm') is not None:
            self.algorithm = m.get('Algorithm')

        if m.get('AliasName') is not None:
            self.alias_name = m.get('AliasName')

        if m.get('AsynchronousFlag') is not None:
            self.asynchronous_flag = m.get('AsynchronousFlag')

        if m.get('BeforeTime') is not None:
            self.before_time = m.get('BeforeTime')

        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('CommonName') is not None:
            self.common_name = m.get('CommonName')

        if m.get('Country') is not None:
            self.country = m.get('Country')

        if m.get('CustomIdentifier') is not None:
            self.custom_identifier = m.get('CustomIdentifier')

        if m.get('Days') is not None:
            self.days = m.get('Days')

        if m.get('EnableCrl') is not None:
            self.enable_crl = m.get('EnableCrl')

        if m.get('Immediately') is not None:
            self.immediately = m.get('Immediately')

        if m.get('Locality') is not None:
            self.locality = m.get('Locality')

        if m.get('Months') is not None:
            self.months = m.get('Months')

        if m.get('Organization') is not None:
            self.organization = m.get('Organization')

        if m.get('OrganizationUnit') is not None:
            self.organization_unit = m.get('OrganizationUnit')

        if m.get('ParentIdentifier') is not None:
            self.parent_identifier = m.get('ParentIdentifier')

        if m.get('ResourceGroupId') is not None:
            self.resource_group_id = m.get('ResourceGroupId')

        if m.get('SanType') is not None:
            self.san_type = m.get('SanType')

        if m.get('SanValue') is not None:
            self.san_value = m.get('SanValue')

        if m.get('State') is not None:
            self.state = m.get('State')

        self.tags = []
        if m.get('Tags') is not None:
            for k1 in m.get('Tags'):
                temp_model = main_models.CreateClientCertificateRequestTags()
                self.tags.append(temp_model.from_map(k1))

        if m.get('Years') is not None:
            self.years = m.get('Years')

        return self



class CreateClientCertificateRequestTags(DaraModel):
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

