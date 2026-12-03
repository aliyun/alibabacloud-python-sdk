# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateWHClientCertificateRequest(DaraModel):
    def __init__(
        self,
        after_time: int = None,
        algorithm: str = None,
        before_time: int = None,
        common_name: str = None,
        country: str = None,
        csr: str = None,
        days: int = None,
        immediately: int = None,
        locality: str = None,
        months: int = None,
        organization: str = None,
        organization_unit: str = None,
        parent_identifier: str = None,
        san_type: int = None,
        san_value: str = None,
        state: str = None,
        years: int = None,
    ):
        # The expiration time of the client certificate. The value is a UNIX timestamp. Unit: seconds.
        # 
        # > The BeforeTime and AfterTime parameters must be both empty or both specified.
        self.after_time = after_time
        # The key algorithm of the client certificate. The key algorithm is in the `<Encryption algorithm>_<Key length>` format. Valid values:
        # 
        # - **RSA_1024**: The signature algorithm is Sha256WithRSA.
        # - **RSA_2048**: The signature algorithm is Sha256WithRSA.
        # - **RSA_4096**: The signature algorithm is Sha256WithRSA.
        # - **ECC_256**: The signature algorithm is Sha256WithECDSA.
        # - **ECC_384**: The signature algorithm is Sha256WithECDSA.
        # - **ECC_512**: The signature algorithm is Sha256WithECDSA.
        # - **SM2_256**: The signature algorithm is SM3WithSM2.
        # 
        # The encryption algorithm of the client certificate must be the same as that of the subordinate CA certificate, but the key length can be different. For example, if the key algorithm of the subordinate CA certificate is RSA_2048, the key algorithm of the client certificate must be RSA_1024, RSA_2048, or RSA_4096.
        self.algorithm = algorithm
        # The issuance time of the client certificate. The value is a UNIX timestamp. Default value: the time when you call this operation. Unit: seconds.
        # 
        # > The BeforeTime and AfterTime parameters must be both empty or both specified.
        self.before_time = before_time
        # The common name of the client certificate. Chinese and English characters are supported.
        self.common_name = common_name
        # The country where the company or organization of the user who purchases the certificate is located.
        self.country = country
        # The content of the certificate signing request (CSR). You can use OpenSSL or Keytool to generate a CSR.
        self.csr = csr
        # The validity period of the client certificate. Unit: days.
        # 
        # The Days, BeforeTime, and AfterTime parameters cannot be left empty at the same time. The BeforeTime and AfterTime parameters must be both empty or both specified. The configuration rules are as follows:
        # 
        # - If you specify the Days parameter, you can choose to specify or not specify the BeforeTime and AfterTime parameters.
        # - If you do not specify the Days parameter, you must specify the BeforeTime and AfterTime parameters.
        # 
        # 
        # > If you specify the Days, BeforeTime, and AfterTime parameters at the same time, the validity period of the client certificate is subject to the value of the Days parameter.
        self.days = days
        # Specifies whether to immediately return the digital certificate. Valid values:
        # - **0**: No. This is the default value.
        # - **1**: Yes, return the certificate.
        # - **2**: Yes, return the certificate and its certificate chain.
        self.immediately = immediately
        # The name of the city where the organization is located. Chinese and English characters are supported.
        self.locality = locality
        # The certificate validity period. Unit: months.
        self.months = months
        # The name of the organization associated with the root CA certificate. The organization corresponds to your enterprise or institution. Chinese and English characters are supported.
        self.organization = organization
        # The name of the company or organization to which the certificate belongs.
        self.organization_unit = organization_unit
        # The unique identifier of the subordinate CA certificate that issues the client certificate.
        # 
        # This parameter is required.
        self.parent_identifier = parent_identifier
        # The Subject Alternative Name (SAN) type supported by the client certificate. Valid values:
        # 
        # - **1**: Email address.
        # - **2**: Domain name.
        # - **6**: Uniform Resource Identifier (URI).
        # - **7**: IP address.
        self.san_type = san_type
        # The specific SAN of the client certificate. You can specify multiple SANs. Separate multiple SANs with commas (,).
        self.san_value = san_value
        # The name of the province, municipality, or autonomous region where the organization is located. Chinese and English characters are supported.
        self.state = state
        # The certificate validity period. Unit: years.
        self.years = years

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.after_time is not None:
            result['AfterTime'] = self.after_time

        if self.algorithm is not None:
            result['Algorithm'] = self.algorithm

        if self.before_time is not None:
            result['BeforeTime'] = self.before_time

        if self.common_name is not None:
            result['CommonName'] = self.common_name

        if self.country is not None:
            result['Country'] = self.country

        if self.csr is not None:
            result['Csr'] = self.csr

        if self.days is not None:
            result['Days'] = self.days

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

        if self.san_type is not None:
            result['SanType'] = self.san_type

        if self.san_value is not None:
            result['SanValue'] = self.san_value

        if self.state is not None:
            result['State'] = self.state

        if self.years is not None:
            result['Years'] = self.years

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AfterTime') is not None:
            self.after_time = m.get('AfterTime')

        if m.get('Algorithm') is not None:
            self.algorithm = m.get('Algorithm')

        if m.get('BeforeTime') is not None:
            self.before_time = m.get('BeforeTime')

        if m.get('CommonName') is not None:
            self.common_name = m.get('CommonName')

        if m.get('Country') is not None:
            self.country = m.get('Country')

        if m.get('Csr') is not None:
            self.csr = m.get('Csr')

        if m.get('Days') is not None:
            self.days = m.get('Days')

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

        if m.get('SanType') is not None:
            self.san_type = m.get('SanType')

        if m.get('SanValue') is not None:
            self.san_value = m.get('SanValue')

        if m.get('State') is not None:
            self.state = m.get('State')

        if m.get('Years') is not None:
            self.years = m.get('Years')

        return self

