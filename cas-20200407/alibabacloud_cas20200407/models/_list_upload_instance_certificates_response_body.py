# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_cas20200407 import models as main_models
from darabonba.model import DaraModel

class ListUploadInstanceCertificatesResponseBody(DaraModel):
    def __init__(
        self,
        certificate_list: List[main_models.ListUploadInstanceCertificatesResponseBodyCertificateList] = None,
        max_results: int = None,
        next_token: str = None,
        request_id: str = None,
        total_count: int = None,
    ):
        # The certificate information.
        self.certificate_list = certificate_list
        # The maximum number of entries to return per page.
        self.max_results = max_results
        # The pagination token for the next query. If NextToken is empty, no more results are available.
        self.next_token = next_token
        # The ID of the request.
        self.request_id = request_id
        # The total number of certificate instances.
        self.total_count = total_count

    def validate(self):
        if self.certificate_list:
            for v1 in self.certificate_list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['CertificateList'] = []
        if self.certificate_list is not None:
            for k1 in self.certificate_list:
                result['CertificateList'].append(k1.to_map() if k1 else None)

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.certificate_list = []
        if m.get('CertificateList') is not None:
            for k1 in m.get('CertificateList'):
                temp_model = main_models.ListUploadInstanceCertificatesResponseBodyCertificateList()
                self.certificate_list.append(temp_model.from_map(k1))

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class ListUploadInstanceCertificatesResponseBodyCertificateList(DaraModel):
    def __init__(
        self,
        algorithm: str = None,
        cert_identifier: str = None,
        certificate_id: str = None,
        certificate_name: str = None,
        certificate_sha: str = None,
        certificate_status: str = None,
        common_name: str = None,
        domain: str = None,
        exist_private_key: bool = None,
        finger_print: str = None,
        instance_id: str = None,
        issuer: str = None,
        key_size: int = None,
        not_after: int = None,
        not_before: int = None,
        serial_no: str = None,
        sha: str = None,
        sign_algorithm: str = None,
        subject_alternative_names: List[str] = None,
        using_product_list: List[str] = None,
    ):
        # The encryption algorithm type of the certificate. Valid values:
        # 
        # - **RSA**: RSA algorithm.
        # - **ECC**: ECC algorithm.
        # - **SM2**: SM2 algorithm.
        self.algorithm = algorithm
        # The global certificate ID. The format is Certificate ID + "-" + Site region ID. This ID is commonly used across various Alibaba Cloud services.
        # - For the China site, the format is Certificate ID + "-cn-hangzhou".
        # - For the International site, the format is Certificate ID + "-ap-southeast-1".
        # 
        # For example, if the certificate ID is 123, the CertIdentifier for the China site is "123-cn-hangzhou", and the CertIdentifier for the International site is "123-ap-southeast-1".
        self.cert_identifier = cert_identifier
        # The ID of the certificate.
        self.certificate_id = certificate_id
        # The name of the certificate.
        self.certificate_name = certificate_name
        # The SHA value of the certificate.
        self.certificate_sha = certificate_sha
        # The status of the certificate. Valid values:
        # - **issued**: Issued.
        # - **revoked**: Revoked.
        # - **willExpire**: Expiring soon.
        # - **expired**: Expired.
        self.certificate_status = certificate_status
        # The common name of the certificate.
        self.common_name = common_name
        # The domain names bound to the certificate. Multiple domain names are separated by commas.
        self.domain = domain
        # Indicates whether the certificate has a private key. Valid values:
        # 
        # - **true**: Yes.
        # - **false**: No.
        self.exist_private_key = exist_private_key
        # The public key fingerprint.
        self.finger_print = finger_print
        # The certificate instance ID.
        self.instance_id = instance_id
        # The certificate issuer.
        self.issuer = issuer
        # The key length of the algorithm.
        # - The length of the RSA algorithm is typically 2048, 3072, or 4096 bits.
        # - The length of the ECC and SM2 algorithms is typically 256 bits.
        self.key_size = key_size
        # The end time of the certificate validity period.
        self.not_after = not_after
        # The start time of the certificate validity period.
        self.not_before = not_before
        # The certificate sequence number. This parameter is returned when the input parameter OrderType is set to CERT or UPLOAD.
        self.serial_no = serial_no
        # The branch name, tag name, or commit version.
        self.sha = sha
        # The signature algorithm of the certificate.
        self.sign_algorithm = sign_algorithm
        # The subject alternative names of the certificate.
        self.subject_alternative_names = subject_alternative_names
        # The cloud services.
        self.using_product_list = using_product_list

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.algorithm is not None:
            result['Algorithm'] = self.algorithm

        if self.cert_identifier is not None:
            result['CertIdentifier'] = self.cert_identifier

        if self.certificate_id is not None:
            result['CertificateId'] = self.certificate_id

        if self.certificate_name is not None:
            result['CertificateName'] = self.certificate_name

        if self.certificate_sha is not None:
            result['CertificateSha'] = self.certificate_sha

        if self.certificate_status is not None:
            result['CertificateStatus'] = self.certificate_status

        if self.common_name is not None:
            result['CommonName'] = self.common_name

        if self.domain is not None:
            result['Domain'] = self.domain

        if self.exist_private_key is not None:
            result['ExistPrivateKey'] = self.exist_private_key

        if self.finger_print is not None:
            result['FingerPrint'] = self.finger_print

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.issuer is not None:
            result['Issuer'] = self.issuer

        if self.key_size is not None:
            result['KeySize'] = self.key_size

        if self.not_after is not None:
            result['NotAfter'] = self.not_after

        if self.not_before is not None:
            result['NotBefore'] = self.not_before

        if self.serial_no is not None:
            result['SerialNo'] = self.serial_no

        if self.sha is not None:
            result['Sha'] = self.sha

        if self.sign_algorithm is not None:
            result['SignAlgorithm'] = self.sign_algorithm

        if self.subject_alternative_names is not None:
            result['SubjectAlternativeNames'] = self.subject_alternative_names

        if self.using_product_list is not None:
            result['UsingProductList'] = self.using_product_list

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Algorithm') is not None:
            self.algorithm = m.get('Algorithm')

        if m.get('CertIdentifier') is not None:
            self.cert_identifier = m.get('CertIdentifier')

        if m.get('CertificateId') is not None:
            self.certificate_id = m.get('CertificateId')

        if m.get('CertificateName') is not None:
            self.certificate_name = m.get('CertificateName')

        if m.get('CertificateSha') is not None:
            self.certificate_sha = m.get('CertificateSha')

        if m.get('CertificateStatus') is not None:
            self.certificate_status = m.get('CertificateStatus')

        if m.get('CommonName') is not None:
            self.common_name = m.get('CommonName')

        if m.get('Domain') is not None:
            self.domain = m.get('Domain')

        if m.get('ExistPrivateKey') is not None:
            self.exist_private_key = m.get('ExistPrivateKey')

        if m.get('FingerPrint') is not None:
            self.finger_print = m.get('FingerPrint')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('Issuer') is not None:
            self.issuer = m.get('Issuer')

        if m.get('KeySize') is not None:
            self.key_size = m.get('KeySize')

        if m.get('NotAfter') is not None:
            self.not_after = m.get('NotAfter')

        if m.get('NotBefore') is not None:
            self.not_before = m.get('NotBefore')

        if m.get('SerialNo') is not None:
            self.serial_no = m.get('SerialNo')

        if m.get('Sha') is not None:
            self.sha = m.get('Sha')

        if m.get('SignAlgorithm') is not None:
            self.sign_algorithm = m.get('SignAlgorithm')

        if m.get('SubjectAlternativeNames') is not None:
            self.subject_alternative_names = m.get('SubjectAlternativeNames')

        if m.get('UsingProductList') is not None:
            self.using_product_list = m.get('UsingProductList')

        return self

