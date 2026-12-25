# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_cms20190101 import models as main_models
from darabonba.model import DaraModel

class CreateUserCloudAccessResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.CreateUserCloudAccessResponseBodyData = None,
        message: str = None,
        request_id: str = None,
        success: str = None,
    ):
        self.code = code
        self.data = data
        self.message = message
        self.request_id = request_id
        self.success = success

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        if self.data is not None:
            result['Data'] = self.data.to_map()

        if self.message is not None:
            result['Message'] = self.message

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Data') is not None:
            temp_model = main_models.CreateUserCloudAccessResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class CreateUserCloudAccessResponseBodyData(DaraModel):
    def __init__(
        self,
        cloud_access_desc: str = None,
        cloud_access_id: str = None,
        cloud_access_key_id_digest: str = None,
        cloud_access_secret_digest: str = None,
        cloud_type: str = None,
        cloud_user_id: str = None,
        kms_key_region: str = None,
        kms_main_key_id: str = None,
    ):
        self.cloud_access_desc = cloud_access_desc
        self.cloud_access_id = cloud_access_id
        self.cloud_access_key_id_digest = cloud_access_key_id_digest
        self.cloud_access_secret_digest = cloud_access_secret_digest
        self.cloud_type = cloud_type
        self.cloud_user_id = cloud_user_id
        self.kms_key_region = kms_key_region
        self.kms_main_key_id = kms_main_key_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cloud_access_desc is not None:
            result['CloudAccessDesc'] = self.cloud_access_desc

        if self.cloud_access_id is not None:
            result['CloudAccessId'] = self.cloud_access_id

        if self.cloud_access_key_id_digest is not None:
            result['CloudAccessKeyIdDigest'] = self.cloud_access_key_id_digest

        if self.cloud_access_secret_digest is not None:
            result['CloudAccessSecretDigest'] = self.cloud_access_secret_digest

        if self.cloud_type is not None:
            result['CloudType'] = self.cloud_type

        if self.cloud_user_id is not None:
            result['CloudUserId'] = self.cloud_user_id

        if self.kms_key_region is not None:
            result['KmsKeyRegion'] = self.kms_key_region

        if self.kms_main_key_id is not None:
            result['KmsMainKeyId'] = self.kms_main_key_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CloudAccessDesc') is not None:
            self.cloud_access_desc = m.get('CloudAccessDesc')

        if m.get('CloudAccessId') is not None:
            self.cloud_access_id = m.get('CloudAccessId')

        if m.get('CloudAccessKeyIdDigest') is not None:
            self.cloud_access_key_id_digest = m.get('CloudAccessKeyIdDigest')

        if m.get('CloudAccessSecretDigest') is not None:
            self.cloud_access_secret_digest = m.get('CloudAccessSecretDigest')

        if m.get('CloudType') is not None:
            self.cloud_type = m.get('CloudType')

        if m.get('CloudUserId') is not None:
            self.cloud_user_id = m.get('CloudUserId')

        if m.get('KmsKeyRegion') is not None:
            self.kms_key_region = m.get('KmsKeyRegion')

        if m.get('KmsMainKeyId') is not None:
            self.kms_main_key_id = m.get('KmsMainKeyId')

        return self

