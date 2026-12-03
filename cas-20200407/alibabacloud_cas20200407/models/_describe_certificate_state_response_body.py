# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeCertificateStateResponseBody(DaraModel):
    def __init__(
        self,
        cert_id: str = None,
        certificate: str = None,
        content: str = None,
        domain: str = None,
        private_key: str = None,
        record_domain: str = None,
        record_type: str = None,
        record_value: str = None,
        request_id: str = None,
        type: str = None,
        uri: str = None,
        validate_type: str = None,
    ):
        # The ID of the certificate.
        # 
        # > This parameter is returned when the certificate is issued.
        self.cert_id = cert_id
        # The content of the certificate in PEM format. For more information about the PEM format and how to transform the certificate format (Convert the format of a certificate), refer to [What are the formats of mainstream digital certificates?](https://help.aliyun.com/document_detail/42214.html).
        # 
        # > This parameter is returned only when **Type** is set to **certificate** (which indicates that the certificate is issued).
        self.certificate = certificate
        # The content that you must write to the newly created file when file verification is used for domain name verification.
        # 
        # > This parameter is returned only when **Type** is set to **domain_verify** (which indicates the domain name verification stage) and **ValidateType** is set to **FILE** (which indicates file verification).
        self.content = content
        # The domain name to be verified when file verification is used for domain name verification. You must connect to the server corresponding to the domain name and create a specified file (that is, **Uri**) on the server.
        # 
        # > This parameter is returned only when **Type** is set to **domain_verify** (which indicates the domain name verification stage) and **ValidateType** is set to **FILE** (which indicates file verification).
        self.domain = domain
        # The content of the certificate private key in PEM format. For more information about the PEM format and how to transform the certificate format (Convert the format of a certificate), refer to [What are the formats of mainstream digital certificates?](https://help.aliyun.com/document_detail/42214.html).
        # 
        # > This parameter is returned only when **Type** is set to **certificate** (which indicates that the certificate is issued).
        self.private_key = private_key
        # The host record that you must configure when DNS verification is used for domain name verification.
        # 
        # > This parameter is returned only when **Type** is set to **domain_verify** (which indicates the domain name verification stage) and **ValidateType** is set to **DNS** (which indicates DNS verification).
        self.record_domain = record_domain
        # The type of the DNS record that you must add when DNS verification is used for domain name verification. Valid values:
        # 
        # - **TXT**: indicates a text record.
        # - **CNAME**: indicates a canonical name (CNAME) record.
        # 
        # > This parameter is returned only when **Type** is set to **domain_verify** (which indicates the domain name verification stage) and **ValidateType** is set to **DNS** (which indicates DNS verification).
        self.record_type = record_type
        # The value of the DNS record that you must add when DNS verification is used for domain name verification.
        # 
        # > This parameter is returned only when **Type** is set to **domain_verify** (which indicates the domain name verification stage) and **ValidateType** is set to **DNS** (which indicates DNS verification).
        self.record_value = record_value
        # The ID of the request.
        self.request_id = request_id
        # The status of the certificate application order. Valid values:
        # 
        # - **domain_verify**: **Pending verification**. This value indicates that you have not completed domain name verification after submitting the certificate application.
        # 
        #     > After you submit a certificate application, you must manually complete domain name ownership verification before the application can enter the review process. If you have not completed the domain name verification, you can refer to the response data of this operation to complete the verification.
        # 
        # - **process**: **Under review**. This value indicates that the certificate application is under review by the CA.
        # - **verify_fail**: **Review failed**. This value indicates that the certificate application failed the review.
        # 
        #     > The review may fail because the certificate application information you submitted is incorrect. We recommend that you call the [DeleteCertificateRequest](https://help.aliyun.com/document_detail/455294.html) operation to delete the order that failed the review (deleted orders do not consume the quota of the certificate resource plan) and resubmit the certificate application.
        # 
        # - **certificate**: **Issued**. This value indicates that the certificate is issued.
        # 
        # - **payed**: **Pending application**. This value indicates that the certificate is pending application.
        # 
        # - **unknow**: **Unknown status**.
        self.type = type
        # The file that you must create on the domain name server when file verification is used for domain name verification. **Uri** includes the file path and name.
        # 
        # > This parameter is returned only when **Type** is set to **domain_verify** (which indicates the domain name verification stage) and **ValidateType** is set to **FILE** (which indicates file verification).
        self.uri = uri
        # The domain name verification method selected when the certificate application is submitted. Valid values:
        # 
        # - **DNS**: indicates DNS verification. This method verifies domain name ownership by adding a specified DNS record for the domain name on the DNS management platform of the domain name.
        # - **FILE**: indicates file verification. This method verifies domain name ownership by creating a specified file on the domain name server.
        # 
        # > This parameter is returned only when **Type** is set to **domain_verify** (which indicates the domain name verification stage).
        self.validate_type = validate_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cert_id is not None:
            result['CertId'] = self.cert_id

        if self.certificate is not None:
            result['Certificate'] = self.certificate

        if self.content is not None:
            result['Content'] = self.content

        if self.domain is not None:
            result['Domain'] = self.domain

        if self.private_key is not None:
            result['PrivateKey'] = self.private_key

        if self.record_domain is not None:
            result['RecordDomain'] = self.record_domain

        if self.record_type is not None:
            result['RecordType'] = self.record_type

        if self.record_value is not None:
            result['RecordValue'] = self.record_value

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.type is not None:
            result['Type'] = self.type

        if self.uri is not None:
            result['Uri'] = self.uri

        if self.validate_type is not None:
            result['ValidateType'] = self.validate_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CertId') is not None:
            self.cert_id = m.get('CertId')

        if m.get('Certificate') is not None:
            self.certificate = m.get('Certificate')

        if m.get('Content') is not None:
            self.content = m.get('Content')

        if m.get('Domain') is not None:
            self.domain = m.get('Domain')

        if m.get('PrivateKey') is not None:
            self.private_key = m.get('PrivateKey')

        if m.get('RecordDomain') is not None:
            self.record_domain = m.get('RecordDomain')

        if m.get('RecordType') is not None:
            self.record_type = m.get('RecordType')

        if m.get('RecordValue') is not None:
            self.record_value = m.get('RecordValue')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        if m.get('Uri') is not None:
            self.uri = m.get('Uri')

        if m.get('ValidateType') is not None:
            self.validate_type = m.get('ValidateType')

        return self

