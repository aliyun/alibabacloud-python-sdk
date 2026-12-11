# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_cas20200407 import models as main_models
from darabonba.model import DaraModel

class ListUploadInstancesResponseBody(DaraModel):
    def __init__(
        self,
        instance_list: List[main_models.ListUploadInstancesResponseBodyInstanceList] = None,
        max_results: int = None,
        next_token: str = None,
        request_id: str = None,
        total_count: int = None,
    ):
        # The instances.
        self.instance_list = instance_list
        # The maximum number of entries to return for a single request. Default value: 20.
        self.max_results = max_results
        # The pagination token for the next query. If this parameter is empty, no more results are available.
        self.next_token = next_token
        # The ID of the request.
        self.request_id = request_id
        # The total number of results.
        self.total_count = total_count

    def validate(self):
        if self.instance_list:
            for v1 in self.instance_list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['InstanceList'] = []
        if self.instance_list is not None:
            for k1 in self.instance_list:
                result['InstanceList'].append(k1.to_map() if k1 else None)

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
        self.instance_list = []
        if m.get('InstanceList') is not None:
            for k1 in m.get('InstanceList'):
                temp_model = main_models.ListUploadInstancesResponseBodyInstanceList()
                self.instance_list.append(temp_model.from_map(k1))

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class ListUploadInstancesResponseBodyInstanceList(DaraModel):
    def __init__(
        self,
        algorithm: str = None,
        all_domain: str = None,
        brand: str = None,
        certificate_id: int = None,
        certificate_name: str = None,
        certificate_status: str = None,
        domain: str = None,
        instance_id: str = None,
        issuer: str = None,
        key_size: int = None,
        name: str = None,
        not_after: int = None,
        not_before: int = None,
        resource_group_id: str = None,
        sans: str = None,
        status: str = None,
        trustee_flag: int = None,
        updated_count: int = None,
        upload_instance_id: int = None,
    ):
        # The key algorithm used by the CSR. Valid values: RSA, ECC, and SM2.
        self.algorithm = algorithm
        # All domain names.
        self.all_domain = all_domain
        # The CA brand. Valid values: WoSign, CFCA, DigiCert, GeoTrust, GlobalSign, vTrus, and Alibaba.
        self.brand = brand
        # The ID of the certificate.
        self.certificate_id = certificate_id
        # The name of the certificate.
        self.certificate_name = certificate_name
        # The status of the certificate. Valid values:
        # - **issued**: issued
        # - **revoked**: revoked
        # - **willExpire**: about to expire
        # - **expired**: expired
        self.certificate_status = certificate_status
        # The domain name associated with the certificate.
        self.domain = domain
        # The ID of the instance.
        self.instance_id = instance_id
        # The issuer.
        self.issuer = issuer
        # The length of the key algorithm.
        # - The length of the RSA algorithm is generally 2048, 3072, or 4096.
        # - The length of the ECC and SM2 algorithms is generally 256.
        self.key_size = key_size
        # The name of the contact.
        self.name = name
        # The end time of the certificate validity period.
        self.not_after = not_after
        # The start time of the certificate validity period.
        self.not_before = not_before
        # The ID of the resource group.
        self.resource_group_id = resource_group_id
        # The subject alternative names (SANs) of the certificate.
        self.sans = sans
        # The instance status. Valid values:
        # - **inactive**: not in use
        # - **pending**: under review, and the latest certificate is committed for review
        # - **willExpire**: the instance is about to expire
        # - **expired**: the instance has expired
        # - **refund**: refunded
        # - **normal**: normal
        # - **closed**: shutdown and unavailable
        self.status = status
        # Specifies whether hosting is enabled.
        # 
        # Valid values:
        # - 1: yes.
        # - 0: no.
        self.trustee_flag = trustee_flag
        # The number of cloud services where the certificate is deployed.
        self.updated_count = updated_count
        # The primary key of the uploaded instance.
        self.upload_instance_id = upload_instance_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.algorithm is not None:
            result['Algorithm'] = self.algorithm

        if self.all_domain is not None:
            result['AllDomain'] = self.all_domain

        if self.brand is not None:
            result['Brand'] = self.brand

        if self.certificate_id is not None:
            result['CertificateId'] = self.certificate_id

        if self.certificate_name is not None:
            result['CertificateName'] = self.certificate_name

        if self.certificate_status is not None:
            result['CertificateStatus'] = self.certificate_status

        if self.domain is not None:
            result['Domain'] = self.domain

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.issuer is not None:
            result['Issuer'] = self.issuer

        if self.key_size is not None:
            result['KeySize'] = self.key_size

        if self.name is not None:
            result['Name'] = self.name

        if self.not_after is not None:
            result['NotAfter'] = self.not_after

        if self.not_before is not None:
            result['NotBefore'] = self.not_before

        if self.resource_group_id is not None:
            result['ResourceGroupId'] = self.resource_group_id

        if self.sans is not None:
            result['Sans'] = self.sans

        if self.status is not None:
            result['Status'] = self.status

        if self.trustee_flag is not None:
            result['TrusteeFlag'] = self.trustee_flag

        if self.updated_count is not None:
            result['UpdatedCount'] = self.updated_count

        if self.upload_instance_id is not None:
            result['UploadInstanceId'] = self.upload_instance_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Algorithm') is not None:
            self.algorithm = m.get('Algorithm')

        if m.get('AllDomain') is not None:
            self.all_domain = m.get('AllDomain')

        if m.get('Brand') is not None:
            self.brand = m.get('Brand')

        if m.get('CertificateId') is not None:
            self.certificate_id = m.get('CertificateId')

        if m.get('CertificateName') is not None:
            self.certificate_name = m.get('CertificateName')

        if m.get('CertificateStatus') is not None:
            self.certificate_status = m.get('CertificateStatus')

        if m.get('Domain') is not None:
            self.domain = m.get('Domain')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('Issuer') is not None:
            self.issuer = m.get('Issuer')

        if m.get('KeySize') is not None:
            self.key_size = m.get('KeySize')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('NotAfter') is not None:
            self.not_after = m.get('NotAfter')

        if m.get('NotBefore') is not None:
            self.not_before = m.get('NotBefore')

        if m.get('ResourceGroupId') is not None:
            self.resource_group_id = m.get('ResourceGroupId')

        if m.get('Sans') is not None:
            self.sans = m.get('Sans')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('TrusteeFlag') is not None:
            self.trustee_flag = m.get('TrusteeFlag')

        if m.get('UpdatedCount') is not None:
            self.updated_count = m.get('UpdatedCount')

        if m.get('UploadInstanceId') is not None:
            self.upload_instance_id = m.get('UploadInstanceId')

        return self

