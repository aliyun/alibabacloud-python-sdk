# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_waf_openapi20190910 import models as main_models
from darabonba.model import DaraModel

class DescribeCertificatesResponseBody(DaraModel):
    def __init__(
        self,
        certificates: List[main_models.DescribeCertificatesResponseBodyCertificates] = None,
        request_id: str = None,
    ):
        # The information about the SSL certificates associated with the domain name.
        self.certificates = certificates
        # The ID of the request.
        self.request_id = request_id

    def validate(self):
        if self.certificates:
            for v1 in self.certificates:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Certificates'] = []
        if self.certificates is not None:
            for k1 in self.certificates:
                result['Certificates'].append(k1.to_map() if k1 else None)

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.certificates = []
        if m.get('Certificates') is not None:
            for k1 in m.get('Certificates'):
                temp_model = main_models.DescribeCertificatesResponseBodyCertificates()
                self.certificates.append(temp_model.from_map(k1))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self



class DescribeCertificatesResponseBodyCertificates(DaraModel):
    def __init__(
        self,
        certificate_id: int = None,
        certificate_name: str = None,
        common_name: str = None,
        end_time: int = None,
        is_using: bool = None,
        sans: List[str] = None,
    ):
        # The ID of the certificate.
        self.certificate_id = certificate_id
        # The name of the certificate.
        self.certificate_name = certificate_name
        # The domain name bound to the certificate.
        self.common_name = common_name
        # The expiration time of the certificate. The value is a UNIX timestamp in milliseconds. The time is displayed in UTC.
        self.end_time = end_time
        # Specifies whether the certificate is currently used by the domain name. Valid values:
        # 
        # - **true**: yes.
        # - **false**: no.
        self.is_using = is_using
        # The list of SAN extension attributes of the certificate.
        self.sans = sans

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.certificate_id is not None:
            result['CertificateId'] = self.certificate_id

        if self.certificate_name is not None:
            result['CertificateName'] = self.certificate_name

        if self.common_name is not None:
            result['CommonName'] = self.common_name

        if self.end_time is not None:
            result['EndTime'] = self.end_time

        if self.is_using is not None:
            result['IsUsing'] = self.is_using

        if self.sans is not None:
            result['Sans'] = self.sans

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CertificateId') is not None:
            self.certificate_id = m.get('CertificateId')

        if m.get('CertificateName') is not None:
            self.certificate_name = m.get('CertificateName')

        if m.get('CommonName') is not None:
            self.common_name = m.get('CommonName')

        if m.get('EndTime') is not None:
            self.end_time = m.get('EndTime')

        if m.get('IsUsing') is not None:
            self.is_using = m.get('IsUsing')

        if m.get('Sans') is not None:
            self.sans = m.get('Sans')

        return self

