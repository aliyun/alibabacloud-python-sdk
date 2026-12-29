# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_cas20200407 import models as main_models
from darabonba.model import DaraModel

class UploadUserCertificateRequest(DaraModel):
    def __init__(
        self,
        cert: str = None,
        client_token: str = None,
        dry_run: bool = None,
        encrypt_cert: str = None,
        encrypt_private_key: str = None,
        instance_id: str = None,
        key: str = None,
        name: str = None,
        resource_group_id: str = None,
        sign_cert: str = None,
        sign_private_key: str = None,
        tags: List[main_models.UploadUserCertificateRequestTags] = None,
    ):
        # The content of the non-ShangMi (SM) certificate in PEM format.
        self.cert = cert
        # The client token that is used to ensure the idempotence of the request.
        self.client_token = client_token
        # Specifies whether to perform a dry run on this request. Valid values:
        # 
        # - **true**: sends a check request and does not create an application load balancing instance. The check items include whether required parameters are specified, the request format, and service limits. If the check fails, the corresponding error is returned. If the check succeeds, the `DryRunOperation` error code is returned.
        # 
        # - **false** (default): sends a normal request. If the check succeeds, the HTTP 2xx status code is returned and the operation is directly performed.
        self.dry_run = dry_run
        # The content of the ShangMi (SM) encryption certificate in PEM format. This field is ignored if Cert and Key are not empty.
        self.encrypt_cert = encrypt_cert
        # The private key content of the ShangMi (SM) encryption certificate in PEM format. This field is ignored if Cert and Key are not empty.
        self.encrypt_private_key = encrypt_private_key
        # The identifier of the upload instance after certificate upload hosting is enabled.
        self.instance_id = instance_id
        # The private key content of the non-ShangMi (SM) certificate in PEM format.
        self.key = key
        # The custom certificate name. Maximum length: 63 characters. All character types are supported, including letters, digits, and underscores.
        # > The certificate name must be unique within the same account.
        # 
        # This parameter is required.
        self.name = name
        # The ID of the resource group.
        self.resource_group_id = resource_group_id
        # The content of the ShangMi (SM) signing certificate in PEM format. This field is ignored if Cert and Key are not empty.
        self.sign_cert = sign_cert
        # The private key content of the ShangMi (SM) signing certificate in PEM format. This field is ignored if Cert and Key are not empty.
        self.sign_private_key = sign_private_key
        # The list of tags.
        self.tags = tags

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
        if self.cert is not None:
            result['Cert'] = self.cert

        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.dry_run is not None:
            result['DryRun'] = self.dry_run

        if self.encrypt_cert is not None:
            result['EncryptCert'] = self.encrypt_cert

        if self.encrypt_private_key is not None:
            result['EncryptPrivateKey'] = self.encrypt_private_key

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.key is not None:
            result['Key'] = self.key

        if self.name is not None:
            result['Name'] = self.name

        if self.resource_group_id is not None:
            result['ResourceGroupId'] = self.resource_group_id

        if self.sign_cert is not None:
            result['SignCert'] = self.sign_cert

        if self.sign_private_key is not None:
            result['SignPrivateKey'] = self.sign_private_key

        result['Tags'] = []
        if self.tags is not None:
            for k1 in self.tags:
                result['Tags'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Cert') is not None:
            self.cert = m.get('Cert')

        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('DryRun') is not None:
            self.dry_run = m.get('DryRun')

        if m.get('EncryptCert') is not None:
            self.encrypt_cert = m.get('EncryptCert')

        if m.get('EncryptPrivateKey') is not None:
            self.encrypt_private_key = m.get('EncryptPrivateKey')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('Key') is not None:
            self.key = m.get('Key')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('ResourceGroupId') is not None:
            self.resource_group_id = m.get('ResourceGroupId')

        if m.get('SignCert') is not None:
            self.sign_cert = m.get('SignCert')

        if m.get('SignPrivateKey') is not None:
            self.sign_private_key = m.get('SignPrivateKey')

        self.tags = []
        if m.get('Tags') is not None:
            for k1 in m.get('Tags'):
                temp_model = main_models.UploadUserCertificateRequestTags()
                self.tags.append(temp_model.from_map(k1))

        return self

class UploadUserCertificateRequestTags(DaraModel):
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

