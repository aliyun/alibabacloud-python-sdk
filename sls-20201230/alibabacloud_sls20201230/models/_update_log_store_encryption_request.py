# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_sls20201230 import models as main_models
from darabonba.model import DaraModel

class UpdateLogStoreEncryptionRequest(DaraModel):
    def __init__(
        self,
        enable: bool = None,
        encrypt_type: str = None,
        user_cmk_info: main_models.UpdateLogStoreEncryptionRequestUserCmkInfo = None,
    ):
        # Specifies whether to enable log encryption.
        # After the encryption configuration is updated, subsequent update requests only allow you to change whether log encryption is enabled. You cannot modify the encryptType and userCmkInfo parameters.
        # 
        # This parameter is required.
        self.enable = enable
        # The encryption algorithm type. Valid values: default, m4, sm4_ecb, sm4_cbc, sm4_gcm, aes_ecb, aes_cbc, aes_cfb, aes_ofb, and aes_gcm.
        self.encrypt_type = encrypt_type
        # Optional. Specify this parameter when you use Bring Your Own Key (BYOK) for encryption. You do not need to specify this parameter when you use the service key provided by Simple Log Service for encryption.
        self.user_cmk_info = user_cmk_info

    def validate(self):
        if self.user_cmk_info:
            self.user_cmk_info.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.enable is not None:
            result['enable'] = self.enable

        if self.encrypt_type is not None:
            result['encryptType'] = self.encrypt_type

        if self.user_cmk_info is not None:
            result['userCmkInfo'] = self.user_cmk_info.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('enable') is not None:
            self.enable = m.get('enable')

        if m.get('encryptType') is not None:
            self.encrypt_type = m.get('encryptType')

        if m.get('userCmkInfo') is not None:
            temp_model = main_models.UpdateLogStoreEncryptionRequestUserCmkInfo()
            self.user_cmk_info = temp_model.from_map(m.get('userCmkInfo'))

        return self

class UpdateLogStoreEncryptionRequestUserCmkInfo(DaraModel):
    def __init__(
        self,
        key_id: str = None,
        region_id: str = None,
        role_arn: str = None,
    ):
        # The ID of the CMK for BYOK. You can create a CMK in KMS. The region of the CMK must be the same as the endpoint of Simple Log Service.
        self.key_id = key_id
        # The region ID. Example: cn-hangzhou.
        self.region_id = region_id
        # The ARN of the RAM role. Format: acs:ram::12344***:role/xxxxx. To use BYOK encryption, you must create a RAM role and grant the AliyunKMSReadOnlyAccess and AliyunKMSCryptoUserAccess permissions to the role. You must also grant the PassRole permission on the RAM role to the API caller.
        self.role_arn = role_arn

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.key_id is not None:
            result['keyId'] = self.key_id

        if self.region_id is not None:
            result['regionId'] = self.region_id

        if self.role_arn is not None:
            result['roleArn'] = self.role_arn

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('keyId') is not None:
            self.key_id = m.get('keyId')

        if m.get('regionId') is not None:
            self.region_id = m.get('regionId')

        if m.get('roleArn') is not None:
            self.role_arn = m.get('roleArn')

        return self

