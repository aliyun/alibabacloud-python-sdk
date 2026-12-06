# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_websitebuild20250429 import models as main_models
from darabonba.model import DaraModel

class GetAklessTmpIdentityForPartnerResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.GetAklessTmpIdentityForPartnerResponseBodyData = None,
        error_code: str = None,
        error_msg: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The business response data. If the call is successful, it contains the temporary credentials for the selected zero-trust role.
        self.data = data
        # The business error code. If the call fails, you can use this code along with the Code in the gateway response to identify the cause of the failure.
        self.error_code = error_code
        # The business error message. If the call fails, you can troubleshoot the issue by using this message along with the Message and request ID in the gateway response.
        self.error_msg = error_msg
        # The ID of the request. Provide this value for troubleshooting.
        self.request_id = request_id
        # Indicates whether the business call is successful. A value of true indicates that you can read Data.Credentials. A value of false indicates that credential retrieval failed.
        self.success = success

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data is not None:
            result['Data'] = self.data.to_map()

        if self.error_code is not None:
            result['ErrorCode'] = self.error_code

        if self.error_msg is not None:
            result['ErrorMsg'] = self.error_msg

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Data') is not None:
            temp_model = main_models.GetAklessTmpIdentityForPartnerResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('ErrorCode') is not None:
            self.error_code = m.get('ErrorCode')

        if m.get('ErrorMsg') is not None:
            self.error_msg = m.get('ErrorMsg')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class GetAklessTmpIdentityForPartnerResponseBodyData(DaraModel):
    def __init__(
        self,
        credentials: main_models.GetAklessTmpIdentityForPartnerResponseBodyDataCredentials = None,
    ):
        # The ciphertext strings of the three temporary credentials returned in the same call. Decrypt them separately and use them as a set.
        self.credentials = credentials

    def validate(self):
        if self.credentials:
            self.credentials.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.credentials is not None:
            result['Credentials'] = self.credentials.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Credentials') is not None:
            temp_model = main_models.GetAklessTmpIdentityForPartnerResponseBodyDataCredentials()
            self.credentials = temp_model.from_map(m.get('Credentials'))

        return self

class GetAklessTmpIdentityForPartnerResponseBodyDataCredentials(DaraModel):
    def __init__(
        self,
        encrypted_access_key_id: str = None,
        encrypted_access_key_secret: str = None,
        encrypted_security_token: str = None,
    ):
        # The ciphertext of the temporary AccessKey ID. Decode it by using standard Base64, take the first 16 bytes as the initialization vector, and decrypt the remaining bytes by using AES/CBC/PKCS5Padding.
        self.encrypted_access_key_id = encrypted_access_key_id
        # The ciphertext of the temporary AccessKey secret. Decode it by using standard Base64, take the first 16 bytes as the initialization vector, and decrypt the remaining bytes by using AES/CBC/PKCS5Padding.
        self.encrypted_access_key_secret = encrypted_access_key_secret
        # The ciphertext of the temporary security token. Decode it by using standard Base64, take the first 16 bytes as the initialization vector, and decrypt the remaining bytes by using AES/CBC/PKCS5Padding.
        self.encrypted_security_token = encrypted_security_token

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.encrypted_access_key_id is not None:
            result['EncryptedAccessKeyId'] = self.encrypted_access_key_id

        if self.encrypted_access_key_secret is not None:
            result['EncryptedAccessKeySecret'] = self.encrypted_access_key_secret

        if self.encrypted_security_token is not None:
            result['EncryptedSecurityToken'] = self.encrypted_security_token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EncryptedAccessKeyId') is not None:
            self.encrypted_access_key_id = m.get('EncryptedAccessKeyId')

        if m.get('EncryptedAccessKeySecret') is not None:
            self.encrypted_access_key_secret = m.get('EncryptedAccessKeySecret')

        if m.get('EncryptedSecurityToken') is not None:
            self.encrypted_security_token = m.get('EncryptedSecurityToken')

        return self

