# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_cas20200630 import models as main_models
from darabonba.model import DaraModel

class CreateSubCACertificateRequest(DaraModel):
    def __init__(
        self,
        algorithm: str = None,
        cert_max_time: int = None,
        client_token: str = None,
        common_name: str = None,
        country_code: str = None,
        crl_day: int = None,
        enable_crl: bool = None,
        extended_key_usages: List[str] = None,
        locality: str = None,
        organization: str = None,
        organization_unit: str = None,
        parent_identifier: str = None,
        path_len_constraint: int = None,
        resource_group_id: str = None,
        state: str = None,
        tags: List[main_models.CreateSubCACertificateRequestTags] = None,
        years: int = None,
    ):
        # The key algorithm type of the subordinate CA certificate. The key algorithm is represented in the <Encryption algorithm>_<Key length> format. Valid values:
        # - **RSA_1024**: corresponds to the Sha256WithRSA signature algorithm.
        # - **RSA_2048**: corresponds to the Sha256WithRSA signature algorithm.
        # - **RSA_4096**: corresponds to the Sha256WithRSA signature algorithm.
        # - **ECC_256**: corresponds to the Sha256WithECDSA signature algorithm.
        # - **SM2_256**: corresponds to the SM3WithSM2 signature algorithm.
        # 
        # 
        # The encryption algorithm of the subordinate CA certificate must be the same as that of the root CA certificate, but the key length can be different. For example, if the key algorithm of the root CA certificate is **RSA_2048**, the key algorithm of the subordinate CA certificate must be **RSA_1024**, **RSA_2048**, or **RSA_4096**.
        # 
        # > You can call [DescribeCACertificate](https://help.aliyun.com/document_detail/465954.html) to query the key algorithm of the root CA certificate.
        # 
        # This parameter is required.
        self.algorithm = algorithm
        # The maximum validity period of the issued certificate, which is specified by the certMaxTime parameter of the CA. Unit: days.
        self.cert_max_time = cert_max_time
        # The client token that is used to ensure the idempotence of the request. You can use the client to generate the value, but you must ensure that it is unique among different requests. The token can contain a maximum of 64 ASCII characters and cannot contain non-ASCII characters.
        self.client_token = client_token
        # The common name or abbreviation of the organization. Chinese and English characters are supported.
        # 
        # This parameter is required.
        self.common_name = common_name
        # The code of the country or region where the organization is located, represented by a two-letter or three-letter uppercase English abbreviation. For example, **CN** indicates China, and **US** indicates the United States.
        # 
        # For more information about country codes, see the **International codes** section in [Manage company information](https://help.aliyun.com/document_detail/198289.html).
        self.country_code = country_code
        # The validity period of the CRL. Valid values: 1 to 365. Unit: days.
        self.crl_day = crl_day
        # Specifies whether to enable the Certificate Revocation List (CRL) service. Valid values:
        # 
        # - false: No.
        # - true: Yes.
        self.enable_crl = enable_crl
        # The extended key usages.
        self.extended_key_usages = extended_key_usages
        # The name of the city where the organization is located. Chinese and English characters are supported.
        # 
        # This parameter is required.
        self.locality = locality
        # The name of the organization (corresponding to your enterprise or institution) associated with the subordinate CA certificate. Chinese and English characters are supported.
        # 
        # This parameter is required.
        self.organization = organization
        # The name of the department or branch under the organization. Chinese and English characters are supported.
        # 
        # This parameter is required.
        self.organization_unit = organization_unit
        # The unique identifier of the root CA certificate.
        # 
        # 
        # > You can call [DescribeCACertificateList](https://help.aliyun.com/document_detail/465957.html) to query the unique identifiers of all CA certificates.
        self.parent_identifier = parent_identifier
        # The path length constraint of the certificate. Default value: 0.
        self.path_len_constraint = path_len_constraint
        # The ID of the resource group.
        self.resource_group_id = resource_group_id
        # <props="china">The name of the province, municipality, or autonomous region where the organization is located. Chinese and English characters are supported.
        # <props="intl">The name of the province or state where the organization is located. Chinese and English characters are supported.
        # 
        # This parameter is required.
        self.state = state
        # The list of tags.
        self.tags = tags
        # The validity period of the subordinate CA certificate. Unit: years.
        # 
        # Set this parameter to a value from 5 to 10.
        # 
        # 
        # > The validity period of the subordinate CA certificate cannot exceed the validity period of the root CA certificate. You can call [DescribeCACertificate](https://help.aliyun.com/document_detail/465954.html) to query the validity period of the root CA certificate.
        # 
        # This parameter is required.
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
        if self.algorithm is not None:
            result['Algorithm'] = self.algorithm

        if self.cert_max_time is not None:
            result['CertMaxTime'] = self.cert_max_time

        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.common_name is not None:
            result['CommonName'] = self.common_name

        if self.country_code is not None:
            result['CountryCode'] = self.country_code

        if self.crl_day is not None:
            result['CrlDay'] = self.crl_day

        if self.enable_crl is not None:
            result['EnableCrl'] = self.enable_crl

        if self.extended_key_usages is not None:
            result['ExtendedKeyUsages'] = self.extended_key_usages

        if self.locality is not None:
            result['Locality'] = self.locality

        if self.organization is not None:
            result['Organization'] = self.organization

        if self.organization_unit is not None:
            result['OrganizationUnit'] = self.organization_unit

        if self.parent_identifier is not None:
            result['ParentIdentifier'] = self.parent_identifier

        if self.path_len_constraint is not None:
            result['PathLenConstraint'] = self.path_len_constraint

        if self.resource_group_id is not None:
            result['ResourceGroupId'] = self.resource_group_id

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
        if m.get('Algorithm') is not None:
            self.algorithm = m.get('Algorithm')

        if m.get('CertMaxTime') is not None:
            self.cert_max_time = m.get('CertMaxTime')

        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('CommonName') is not None:
            self.common_name = m.get('CommonName')

        if m.get('CountryCode') is not None:
            self.country_code = m.get('CountryCode')

        if m.get('CrlDay') is not None:
            self.crl_day = m.get('CrlDay')

        if m.get('EnableCrl') is not None:
            self.enable_crl = m.get('EnableCrl')

        if m.get('ExtendedKeyUsages') is not None:
            self.extended_key_usages = m.get('ExtendedKeyUsages')

        if m.get('Locality') is not None:
            self.locality = m.get('Locality')

        if m.get('Organization') is not None:
            self.organization = m.get('Organization')

        if m.get('OrganizationUnit') is not None:
            self.organization_unit = m.get('OrganizationUnit')

        if m.get('ParentIdentifier') is not None:
            self.parent_identifier = m.get('ParentIdentifier')

        if m.get('PathLenConstraint') is not None:
            self.path_len_constraint = m.get('PathLenConstraint')

        if m.get('ResourceGroupId') is not None:
            self.resource_group_id = m.get('ResourceGroupId')

        if m.get('State') is not None:
            self.state = m.get('State')

        self.tags = []
        if m.get('Tags') is not None:
            for k1 in m.get('Tags'):
                temp_model = main_models.CreateSubCACertificateRequestTags()
                self.tags.append(temp_model.from_map(k1))

        if m.get('Years') is not None:
            self.years = m.get('Years')

        return self

class CreateSubCACertificateRequestTags(DaraModel):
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

