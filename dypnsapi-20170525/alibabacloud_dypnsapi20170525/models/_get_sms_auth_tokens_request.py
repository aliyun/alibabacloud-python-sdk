# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetSmsAuthTokensRequest(DaraModel):
    def __init__(
        self,
        bundle_id: str = None,
        expire: int = None,
        os_type: str = None,
        owner_id: int = None,
        package_name: str = None,
        resource_owner_account: str = None,
        resource_owner_id: int = None,
        scene_code: str = None,
        sign_name: str = None,
        sms_code_expire: int = None,
        sms_template_code: str = None,
    ):
        # The iOS application ID. Required when OsType is set to **iOS**.
        self.bundle_id = bundle_id
        # The validity period of the token, in seconds. Minimum value: 900. Maximum value: 43200.
        # 
        # This parameter is required.
        self.expire = expire
        # The operating system type. Valid values: **Android** and **iOS**.
        # 
        # This parameter is required.
        self.os_type = os_type
        self.owner_id = owner_id
        # The package name. Required when OsType is set to **Android**.
        self.package_name = package_name
        self.resource_owner_account = resource_owner_account
        self.resource_owner_id = resource_owner_id
        # The scheme code.
        # 
        # This parameter is required.
        self.scene_code = scene_code
        # The signature. Required when OsType is set to **Android**.
        self.sign_name = sign_name
        # The validity period of the SMS verification code, in seconds. Default value: 180.
        self.sms_code_expire = sms_code_expire
        # The SMS template code.
        # 
        # This parameter is required.
        self.sms_template_code = sms_template_code

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.bundle_id is not None:
            result['BundleId'] = self.bundle_id

        if self.expire is not None:
            result['Expire'] = self.expire

        if self.os_type is not None:
            result['OsType'] = self.os_type

        if self.owner_id is not None:
            result['OwnerId'] = self.owner_id

        if self.package_name is not None:
            result['PackageName'] = self.package_name

        if self.resource_owner_account is not None:
            result['ResourceOwnerAccount'] = self.resource_owner_account

        if self.resource_owner_id is not None:
            result['ResourceOwnerId'] = self.resource_owner_id

        if self.scene_code is not None:
            result['SceneCode'] = self.scene_code

        if self.sign_name is not None:
            result['SignName'] = self.sign_name

        if self.sms_code_expire is not None:
            result['SmsCodeExpire'] = self.sms_code_expire

        if self.sms_template_code is not None:
            result['SmsTemplateCode'] = self.sms_template_code

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BundleId') is not None:
            self.bundle_id = m.get('BundleId')

        if m.get('Expire') is not None:
            self.expire = m.get('Expire')

        if m.get('OsType') is not None:
            self.os_type = m.get('OsType')

        if m.get('OwnerId') is not None:
            self.owner_id = m.get('OwnerId')

        if m.get('PackageName') is not None:
            self.package_name = m.get('PackageName')

        if m.get('ResourceOwnerAccount') is not None:
            self.resource_owner_account = m.get('ResourceOwnerAccount')

        if m.get('ResourceOwnerId') is not None:
            self.resource_owner_id = m.get('ResourceOwnerId')

        if m.get('SceneCode') is not None:
            self.scene_code = m.get('SceneCode')

        if m.get('SignName') is not None:
            self.sign_name = m.get('SignName')

        if m.get('SmsCodeExpire') is not None:
            self.sms_code_expire = m.get('SmsCodeExpire')

        if m.get('SmsTemplateCode') is not None:
            self.sms_template_code = m.get('SmsTemplateCode')

        return self

