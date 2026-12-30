# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_cas20200630 import models as main_models
from darabonba.model import DaraModel

class DescribeClientCertificateResponseBody(DaraModel):
    def __init__(
        self,
        certificate: main_models.DescribeClientCertificateResponseBodyCertificate = None,
        request_id: str = None,
    ):
        # The details of the client certificate or server certificate.
        self.certificate = certificate
        # The ID of the request.
        self.request_id = request_id

    def validate(self):
        if self.certificate:
            self.certificate.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.certificate is not None:
            result['Certificate'] = self.certificate.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Certificate') is not None:
            temp_model = main_models.DescribeClientCertificateResponseBodyCertificate()
            self.certificate = temp_model.from_map(m.get('Certificate'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class DescribeClientCertificateResponseBodyCertificate(DaraModel):
    def __init__(
        self,
        after_date: int = None,
        algorithm: str = None,
        alias_name: str = None,
        before_date: int = None,
        cert_chain: str = None,
        certificate_type: str = None,
        common_name: str = None,
        country_code: str = None,
        custom_identifier: str = None,
        days: int = None,
        full_algorithm: str = None,
        id: int = None,
        identifier: str = None,
        key_size: int = None,
        locality: str = None,
        md_5: str = None,
        organization: str = None,
        organization_unit: str = None,
        parent_identifier: str = None,
        resource_group_id: str = None,
        sans: str = None,
        serial_number: str = None,
        sha_2: str = None,
        sign_algorithm: str = None,
        state: str = None,
        status: str = None,
        subject_dn: str = None,
        tags: List[main_models.DescribeClientCertificateResponseBodyCertificateTags] = None,
        upload_flag: int = None,
        x_509certificate: str = None,
    ):
        # The expiration date of the certificate. The value is a timestamp in milliseconds.
        self.after_date = after_date
        # The encryption algorithm type of the certificate. Valid values:
        # 
        # - **RSA**: RSA algorithm
        # - **ECC**: ECC algorithm
        # - **SM2**: SM2 algorithm
        self.algorithm = algorithm
        # The name of the issued certificate.
        self.alias_name = alias_name
        # The issuance date of the certificate. The value is a timestamp in milliseconds.
        self.before_date = before_date
        # The complete certificate chain.
        self.cert_chain = cert_chain
        # The type of the certificate. Valid values:
        # 
        # - **CLIENT**: client certificate
        # - **SERVER**: server certificate
        self.certificate_type = certificate_type
        # The common name of the certificate.
        self.common_name = common_name
        # The code of the country where the organization that is associated with the intermediate CA certificate that issued the certificate is located.
        # 
        # For more information about country codes, see the **Country code** section in [Manage company information](https://help.aliyun.com/document_detail/198289.html).
        self.country_code = country_code
        # The custom identifier, which serves as a unique key.
        self.custom_identifier = custom_identifier
        # The validity period of the certificate. Unit: days.
        self.days = days
        # The algorithm that includes the key length.
        self.full_algorithm = full_algorithm
        # The ID of the data source to which the certificate order belongs.
        self.id = id
        # The unique identifier of the certificate.
        self.identifier = identifier
        # The key length of the certificate.
        self.key_size = key_size
        # The name of the city where the organization that is associated with the intermediate CA certificate that issued the certificate is located.
        self.locality = locality
        # The MD5 fingerprint of the certificate.
        self.md_5 = md_5
        # The name of the organization that is associated with the intermediate CA certificate that issued the certificate.
        self.organization = organization
        # The name of the department under the organization that is associated with the intermediate CA certificate that issued the certificate.
        self.organization_unit = organization_unit
        # The unique identifier of the intermediate CA certificate that issued the certificate.
        self.parent_identifier = parent_identifier
        # The ID of the resource group to which the certificate belongs.
        self.resource_group_id = resource_group_id
        # The Subject Alternative Name (SAN) extension attribute of the certificate, which indicates other domain names and IP addresses that are associated with the certificate.
        # 
        # The value of this parameter is a string that is converted from a JSON array. Each element in the JSON array is a struct that corresponds to a SAN extension.
        # Each SAN extension struct includes the following parameters:
        # 
        # - **Type**: the type of the extension. This parameter is of the INTEGER type. Valid values:
        # 	- **1**: email address
        # 	- **2**: domain name
        # 	- **6**: Uniform Resource Identifier (URI)
        # 	- **7**: IP address
        # - **Value**: the content of the extension. This parameter is of the STRING type.
        self.sans = sans
        # The serial number of the certificate.
        self.serial_number = serial_number
        # The SHA-256 fingerprint of the certificate.
        self.sha_2 = sha_2
        # The signature algorithm of the certificate.
        self.sign_algorithm = sign_algorithm
        # <props="china">The name of the province, municipality, or autonomous region where the organization that is associated with the intermediate CA certificate that issued the certificate is located.
        # <props="intl">The name of the province or state where the organization that is associated with the intermediate CA certificate that issued the certificate is located.
        self.state = state
        # The status of the certificate. Valid values:
        # 
        # - **ISSUE**: The certificate is issued.
        # - **REVOKE**: The certificate is revoked.
        self.status = status
        # The distinguished name (DN) attribute of the certificate, which indicates the subject of the certificate. The attribute includes the following information:
        # 
        # - **C**: Country.
        # - **O**: Organization.
        # - **OU**: Organizational unit.
        # - **L**: Locality.
        # <props="china">- **ST**: Province, municipality, or autonomous region.
        # <props="intl">- **ST**: Province or state.
        # - **CN**: Common name.
        self.subject_dn = subject_dn
        # The list of tags.
        self.tags = tags
        # Indicates whether the synchronization of the digital certificate to the Certificate Service is complete.
        self.upload_flag = upload_flag
        # The content of the certificate.
        self.x_509certificate = x_509certificate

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
        if self.after_date is not None:
            result['AfterDate'] = self.after_date

        if self.algorithm is not None:
            result['Algorithm'] = self.algorithm

        if self.alias_name is not None:
            result['AliasName'] = self.alias_name

        if self.before_date is not None:
            result['BeforeDate'] = self.before_date

        if self.cert_chain is not None:
            result['CertChain'] = self.cert_chain

        if self.certificate_type is not None:
            result['CertificateType'] = self.certificate_type

        if self.common_name is not None:
            result['CommonName'] = self.common_name

        if self.country_code is not None:
            result['CountryCode'] = self.country_code

        if self.custom_identifier is not None:
            result['CustomIdentifier'] = self.custom_identifier

        if self.days is not None:
            result['Days'] = self.days

        if self.full_algorithm is not None:
            result['FullAlgorithm'] = self.full_algorithm

        if self.id is not None:
            result['Id'] = self.id

        if self.identifier is not None:
            result['Identifier'] = self.identifier

        if self.key_size is not None:
            result['KeySize'] = self.key_size

        if self.locality is not None:
            result['Locality'] = self.locality

        if self.md_5 is not None:
            result['Md5'] = self.md_5

        if self.organization is not None:
            result['Organization'] = self.organization

        if self.organization_unit is not None:
            result['OrganizationUnit'] = self.organization_unit

        if self.parent_identifier is not None:
            result['ParentIdentifier'] = self.parent_identifier

        if self.resource_group_id is not None:
            result['ResourceGroupId'] = self.resource_group_id

        if self.sans is not None:
            result['Sans'] = self.sans

        if self.serial_number is not None:
            result['SerialNumber'] = self.serial_number

        if self.sha_2 is not None:
            result['Sha2'] = self.sha_2

        if self.sign_algorithm is not None:
            result['SignAlgorithm'] = self.sign_algorithm

        if self.state is not None:
            result['State'] = self.state

        if self.status is not None:
            result['Status'] = self.status

        if self.subject_dn is not None:
            result['SubjectDN'] = self.subject_dn

        result['Tags'] = []
        if self.tags is not None:
            for k1 in self.tags:
                result['Tags'].append(k1.to_map() if k1 else None)

        if self.upload_flag is not None:
            result['UploadFlag'] = self.upload_flag

        if self.x_509certificate is not None:
            result['X509Certificate'] = self.x_509certificate

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AfterDate') is not None:
            self.after_date = m.get('AfterDate')

        if m.get('Algorithm') is not None:
            self.algorithm = m.get('Algorithm')

        if m.get('AliasName') is not None:
            self.alias_name = m.get('AliasName')

        if m.get('BeforeDate') is not None:
            self.before_date = m.get('BeforeDate')

        if m.get('CertChain') is not None:
            self.cert_chain = m.get('CertChain')

        if m.get('CertificateType') is not None:
            self.certificate_type = m.get('CertificateType')

        if m.get('CommonName') is not None:
            self.common_name = m.get('CommonName')

        if m.get('CountryCode') is not None:
            self.country_code = m.get('CountryCode')

        if m.get('CustomIdentifier') is not None:
            self.custom_identifier = m.get('CustomIdentifier')

        if m.get('Days') is not None:
            self.days = m.get('Days')

        if m.get('FullAlgorithm') is not None:
            self.full_algorithm = m.get('FullAlgorithm')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('Identifier') is not None:
            self.identifier = m.get('Identifier')

        if m.get('KeySize') is not None:
            self.key_size = m.get('KeySize')

        if m.get('Locality') is not None:
            self.locality = m.get('Locality')

        if m.get('Md5') is not None:
            self.md_5 = m.get('Md5')

        if m.get('Organization') is not None:
            self.organization = m.get('Organization')

        if m.get('OrganizationUnit') is not None:
            self.organization_unit = m.get('OrganizationUnit')

        if m.get('ParentIdentifier') is not None:
            self.parent_identifier = m.get('ParentIdentifier')

        if m.get('ResourceGroupId') is not None:
            self.resource_group_id = m.get('ResourceGroupId')

        if m.get('Sans') is not None:
            self.sans = m.get('Sans')

        if m.get('SerialNumber') is not None:
            self.serial_number = m.get('SerialNumber')

        if m.get('Sha2') is not None:
            self.sha_2 = m.get('Sha2')

        if m.get('SignAlgorithm') is not None:
            self.sign_algorithm = m.get('SignAlgorithm')

        if m.get('State') is not None:
            self.state = m.get('State')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('SubjectDN') is not None:
            self.subject_dn = m.get('SubjectDN')

        self.tags = []
        if m.get('Tags') is not None:
            for k1 in m.get('Tags'):
                temp_model = main_models.DescribeClientCertificateResponseBodyCertificateTags()
                self.tags.append(temp_model.from_map(k1))

        if m.get('UploadFlag') is not None:
            self.upload_flag = m.get('UploadFlag')

        if m.get('X509Certificate') is not None:
            self.x_509certificate = m.get('X509Certificate')

        return self

class DescribeClientCertificateResponseBodyCertificateTags(DaraModel):
    def __init__(
        self,
        tag_key: str = None,
        tag_value: str = None,
    ):
        # The tag key.
        self.tag_key = tag_key
        # The tag value.
        self.tag_value = tag_value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.tag_key is not None:
            result['TagKey'] = self.tag_key

        if self.tag_value is not None:
            result['TagValue'] = self.tag_value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('TagKey') is not None:
            self.tag_key = m.get('TagKey')

        if m.get('TagValue') is not None:
            self.tag_value = m.get('TagValue')

        return self

