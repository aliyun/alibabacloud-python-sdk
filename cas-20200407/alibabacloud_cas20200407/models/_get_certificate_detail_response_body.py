# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_cas20200407 import models as main_models
from darabonba.model import DaraModel

class GetCertificateDetailResponseBody(DaraModel):
    def __init__(
        self,
        algorithm: str = None,
        cert_identifier: str = None,
        certificate_chain_list: List[main_models.GetCertificateDetailResponseBodyCertificateChainList] = None,
        certificate_id: int = None,
        certificate_name: str = None,
        certificate_source: str = None,
        certificate_status: str = None,
        common_name: str = None,
        company_id: int = None,
        contact_id: int = None,
        csr: str = None,
        deployment_desc: str = None,
        domain: str = None,
        exist_private_key: bool = None,
        finger_print: str = None,
        instance_id: str = None,
        issuer: str = None,
        key_size: int = None,
        not_after: int = None,
        not_before: int = None,
        owner_user_id: int = None,
        request_id: str = None,
        serial: str = None,
        subject_alternative_names: List[str] = None,
        tags: List[main_models.GetCertificateDetailResponseBodyTags] = None,
        using_product_list: List[str] = None,
    ):
        # The certificate algorithm. Valid values:
        # 
        # - **RSA**: the RSA algorithm.
        # - **ECC**: the ECC algorithm.
        # - **SM2**: the SM2 algorithm.
        self.algorithm = algorithm
        # The global certificate ID. The format is certificate ID + "-" + site region ID. This ID is commonly used across various Alibaba Cloud services.
        #   -- For the China site, the format is certificate ID + "-cn-hangzhou".
        # For the international site, the format is certificate ID + "-ap-southeast-1".
        # For example, if the certificate ID is 123, the CertIdentifier for the China site is "123-cn-hangzhou", and the CertIdentifier for the international site is "123-ap-southeast-1".
        self.cert_identifier = cert_identifier
        # The list of certificate chain information.
        self.certificate_chain_list = certificate_chain_list
        # The certificate ID.
        self.certificate_id = certificate_id
        # The certificate name.
        self.certificate_name = certificate_name
        # The source of the certificate. Valid values:
        # - BUY: a purchased certificate.
        # - TEST: a test certificate.
        # - UPLOAD: an uploaded certificate.
        self.certificate_source = certificate_source
        # The status of the certificate. Valid values:
        # - **issued**: The certificate is issued.
        # - **revoked**: The certificate is revoked.
        # - **willExpire**: The certificate is about to expire.
        # - **expired**: The certificate has expired.
        self.certificate_status = certificate_status
        # The common domain name.
        self.common_name = common_name
        # The ID of the company information associated with the certificate application. This parameter is empty for DV certificates.
        self.company_id = company_id
        # The contact ID.
        self.contact_id = contact_id
        # The certificate signing request (CSR) used to issue the certificate.
        self.csr = csr
        # The deployment information in JSON format:
        # 
        # --Scope: Valid values are all and server. If the certificate has a private key, the value is all. If the certificate does not have a private key, the value is server.
        # 
        # --ServerName: the name of the server associated with the certificate instance.
        # 
        # --ResourceInstanceId: the resource ID of the server associated with the certificate instance.
        self.deployment_desc = deployment_desc
        # All domain names included in the certificate. Multiple domain names are separated by commas.
        self.domain = domain
        # Indicates whether a private key exists in the backend for the current certificate. Valid values:
        # 
        # - **true**
        # - **false**
        self.exist_private_key = exist_private_key
        # The public key fingerprint.
        self.finger_print = finger_print
        # The ID of the instance.
        self.instance_id = instance_id
        # The certificate issuing authority.
        self.issuer = issuer
        # The length of the key algorithm.
        # - For the RSA algorithm, the length is generally 2048, 3072, or 4096.
        # - For the ECC and SM2 algorithms, the length is generally 256.
        self.key_size = key_size
        # The end time of the certificate validity period.
        self.not_after = not_after
        # The start time of the certificate validity period.
        self.not_before = not_before
        # The ID of the source account for sharing. This parameter is returned only for shared resources and is not returned for owned resources.
        self.owner_user_id = owner_user_id
        # The ID of the request. This ID is a unique identifier generated by Alibaba Cloud for the request and can be used to troubleshoot issues.
        self.request_id = request_id
        # The certificate serial number.
        self.serial = serial
        # The list of subject alternative names of the certificate in array format. This corresponds to the `Subject Alternative Name` field of the certificate.
        self.subject_alternative_names = subject_alternative_names
        # The list of tags.
        self.tags = tags
        # The list of cloud services to which the current certificate is being deployed.
        self.using_product_list = using_product_list

    def validate(self):
        if self.certificate_chain_list:
            for v1 in self.certificate_chain_list:
                 if v1:
                    v1.validate()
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

        if self.cert_identifier is not None:
            result['CertIdentifier'] = self.cert_identifier

        result['CertificateChainList'] = []
        if self.certificate_chain_list is not None:
            for k1 in self.certificate_chain_list:
                result['CertificateChainList'].append(k1.to_map() if k1 else None)

        if self.certificate_id is not None:
            result['CertificateId'] = self.certificate_id

        if self.certificate_name is not None:
            result['CertificateName'] = self.certificate_name

        if self.certificate_source is not None:
            result['CertificateSource'] = self.certificate_source

        if self.certificate_status is not None:
            result['CertificateStatus'] = self.certificate_status

        if self.common_name is not None:
            result['CommonName'] = self.common_name

        if self.company_id is not None:
            result['CompanyId'] = self.company_id

        if self.contact_id is not None:
            result['ContactId'] = self.contact_id

        if self.csr is not None:
            result['Csr'] = self.csr

        if self.deployment_desc is not None:
            result['DeploymentDesc'] = self.deployment_desc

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

        if self.owner_user_id is not None:
            result['OwnerUserId'] = self.owner_user_id

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.serial is not None:
            result['Serial'] = self.serial

        if self.subject_alternative_names is not None:
            result['SubjectAlternativeNames'] = self.subject_alternative_names

        result['Tags'] = []
        if self.tags is not None:
            for k1 in self.tags:
                result['Tags'].append(k1.to_map() if k1 else None)

        if self.using_product_list is not None:
            result['UsingProductList'] = self.using_product_list

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Algorithm') is not None:
            self.algorithm = m.get('Algorithm')

        if m.get('CertIdentifier') is not None:
            self.cert_identifier = m.get('CertIdentifier')

        self.certificate_chain_list = []
        if m.get('CertificateChainList') is not None:
            for k1 in m.get('CertificateChainList'):
                temp_model = main_models.GetCertificateDetailResponseBodyCertificateChainList()
                self.certificate_chain_list.append(temp_model.from_map(k1))

        if m.get('CertificateId') is not None:
            self.certificate_id = m.get('CertificateId')

        if m.get('CertificateName') is not None:
            self.certificate_name = m.get('CertificateName')

        if m.get('CertificateSource') is not None:
            self.certificate_source = m.get('CertificateSource')

        if m.get('CertificateStatus') is not None:
            self.certificate_status = m.get('CertificateStatus')

        if m.get('CommonName') is not None:
            self.common_name = m.get('CommonName')

        if m.get('CompanyId') is not None:
            self.company_id = m.get('CompanyId')

        if m.get('ContactId') is not None:
            self.contact_id = m.get('ContactId')

        if m.get('Csr') is not None:
            self.csr = m.get('Csr')

        if m.get('DeploymentDesc') is not None:
            self.deployment_desc = m.get('DeploymentDesc')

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

        if m.get('OwnerUserId') is not None:
            self.owner_user_id = m.get('OwnerUserId')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Serial') is not None:
            self.serial = m.get('Serial')

        if m.get('SubjectAlternativeNames') is not None:
            self.subject_alternative_names = m.get('SubjectAlternativeNames')

        self.tags = []
        if m.get('Tags') is not None:
            for k1 in m.get('Tags'):
                temp_model = main_models.GetCertificateDetailResponseBodyTags()
                self.tags.append(temp_model.from_map(k1))

        if m.get('UsingProductList') is not None:
            self.using_product_list = m.get('UsingProductList')

        return self

class GetCertificateDetailResponseBodyTags(DaraModel):
    def __init__(
        self,
        tag_key: str = None,
        tag_value: str = None,
    ):
        # The tag key of the instance. Valid values of N: **1** to **20**. The value cannot be an empty string.
        # 
        # The tag key can be up to 64 characters in length and cannot start with `aliyun` or `acs:`. It cannot contain `http://` or `https://`.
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

class GetCertificateDetailResponseBodyCertificateChainList(DaraModel):
    def __init__(
        self,
        issuer: str = None,
        not_after: int = None,
        not_before: int = None,
        remain_day: int = None,
        subject: str = None,
    ):
        # The issuer name of the certificate chain.
        self.issuer = issuer
        # The end time of the certificate validity period.
        self.not_after = not_after
        # The start time of the certificate validity period.
        self.not_before = not_before
        # The remaining validity period of the certificate chain in days.
        self.remain_day = remain_day
        # The subject name of the certificate chain.
        self.subject = subject

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.issuer is not None:
            result['Issuer'] = self.issuer

        if self.not_after is not None:
            result['NotAfter'] = self.not_after

        if self.not_before is not None:
            result['NotBefore'] = self.not_before

        if self.remain_day is not None:
            result['RemainDay'] = self.remain_day

        if self.subject is not None:
            result['Subject'] = self.subject

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Issuer') is not None:
            self.issuer = m.get('Issuer')

        if m.get('NotAfter') is not None:
            self.not_after = m.get('NotAfter')

        if m.get('NotBefore') is not None:
            self.not_before = m.get('NotBefore')

        if m.get('RemainDay') is not None:
            self.remain_day = m.get('RemainDay')

        if m.get('Subject') is not None:
            self.subject = m.get('Subject')

        return self

