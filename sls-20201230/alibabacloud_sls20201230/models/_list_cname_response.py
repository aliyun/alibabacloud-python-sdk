# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict, List

from alibabacloud_sls20201230 import models as main_models
from darabonba.model import DaraModel

class ListCnameResponse(DaraModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: List[main_models.ListCnameResponseBody] = None,
    ):
        self.headers = headers
        self.status_code = status_code
        self.body = body

    def validate(self):
        if self.body:
            for v1 in self.body:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.headers is not None:
            result['headers'] = self.headers

        if self.status_code is not None:
            result['statusCode'] = self.status_code

        result['body'] = []
        if self.body is not None:
            for k1 in self.body:
                result['body'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('headers') is not None:
            self.headers = m.get('headers')

        if m.get('statusCode') is not None:
            self.status_code = m.get('statusCode')

        self.body = []
        if m.get('body') is not None:
            for k1 in m.get('body'):
                temp_model = main_models.ListCnameResponseBody()
                self.body.append(temp_model.from_map(k1))

        return self

class ListCnameResponseBody(DaraModel):
    def __init__(
        self,
        domain: str = None,
        last_modified: int = None,
        status: str = None,
        certificate: main_models.ListCnameResponseBodyCertificate = None,
    ):
        # The bound custom domain name.
        self.domain = domain
        # The last modification time of the custom domain name configuration. The value is a UNIX timestamp in seconds.
        self.last_modified = last_modified
        # The domain name binding status. Valid values:
        # 
        # - `Enabled`: Enabled.
        # - `Disabled`: Disabled.
        # - `Blocked`: Blocked.
        # - `Forbidden`: Forbidden.
        # - `Unknown`: Unknown.
        self.status = status
        # The metadata object of the hosted HTTPS certificate. This field is not returned if no HTTPS certificate is hosted for the domain name.
        self.certificate = certificate

    def validate(self):
        if self.certificate:
            self.certificate.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.domain is not None:
            result['domain'] = self.domain

        if self.last_modified is not None:
            result['lastModified'] = self.last_modified

        if self.status is not None:
            result['status'] = self.status

        if self.certificate is not None:
            result['certificate'] = self.certificate.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('domain') is not None:
            self.domain = m.get('domain')

        if m.get('lastModified') is not None:
            self.last_modified = m.get('lastModified')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('certificate') is not None:
            temp_model = main_models.ListCnameResponseBodyCertificate()
            self.certificate = temp_model.from_map(m.get('certificate'))

        return self

class ListCnameResponseBodyCertificate(DaraModel):
    def __init__(
        self,
        type: str = None,
        cert_identifier: str = None,
        status: str = None,
        creation_date: str = None,
        fingerprint: str = None,
        valid_start_date: str = None,
        valid_end_date: str = None,
    ):
        # The certificate source type. Valid values:
        # 
        # - `CAS`: Alibaba Cloud Certificate Management Service.
        # - `Upload`: Manually uploaded by using OpenAPI.
        self.type = type
        # The unique identifier of the certificate in Alibaba Cloud Certificate Management Service. This field is returned only when certificate.type is set to CAS.
        self.cert_identifier = cert_identifier
        # The status of the hosted certificate. Valid values:
        # 
        # - `Enabled`: Enabled.
        # - `Disabled`: Disabled.
        # - `Review`: Under review.
        # - `Unknown`: Unknown.
        self.status = status
        # The time when the certificate was hosted for the current custom domain name. The value is a string in GMT format.
        self.creation_date = creation_date
        # The certificate fingerprint. The value is a colon-separated uppercase hexadecimal string.
        self.fingerprint = fingerprint
        # The start time of the certificate validity period. The value is a string in GMT format.
        self.valid_start_date = valid_start_date
        # The end time of the certificate validity period. The value is a string in GMT format.
        self.valid_end_date = valid_end_date

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.type is not None:
            result['type'] = self.type

        if self.cert_identifier is not None:
            result['certIdentifier'] = self.cert_identifier

        if self.status is not None:
            result['status'] = self.status

        if self.creation_date is not None:
            result['creationDate'] = self.creation_date

        if self.fingerprint is not None:
            result['fingerprint'] = self.fingerprint

        if self.valid_start_date is not None:
            result['validStartDate'] = self.valid_start_date

        if self.valid_end_date is not None:
            result['validEndDate'] = self.valid_end_date

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('type') is not None:
            self.type = m.get('type')

        if m.get('certIdentifier') is not None:
            self.cert_identifier = m.get('certIdentifier')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('creationDate') is not None:
            self.creation_date = m.get('creationDate')

        if m.get('fingerprint') is not None:
            self.fingerprint = m.get('fingerprint')

        if m.get('validStartDate') is not None:
            self.valid_start_date = m.get('validStartDate')

        if m.get('validEndDate') is not None:
            self.valid_end_date = m.get('validEndDate')

        return self

