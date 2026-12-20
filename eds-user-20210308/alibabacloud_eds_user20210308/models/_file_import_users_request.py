# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class FileImportUsersRequest(DaraModel):
    def __init__(
        self,
        auto_lock_time: str = None,
        business_channel: str = None,
        file_path: str = None,
        is_local_admin: bool = None,
        owner_type: str = None,
        password_expire_days: int = None,
    ):
        # The automatic lock time of the convenience account, in the YYYY-MM-DD HH:mm:ss format.
        self.auto_lock_time = auto_lock_time
        # The channel.
        self.business_channel = business_channel
        # The object key of the user file to import in OSS.
        self.file_path = file_path
        # Specifies whether to set the imported account as the local administrator of the cloud desktop.
        self.is_local_admin = is_local_admin
        # The activation type of the convenience account to import.
        self.owner_type = owner_type
        # The password validity period of the imported account, in days.
        self.password_expire_days = password_expire_days

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.auto_lock_time is not None:
            result['AutoLockTime'] = self.auto_lock_time

        if self.business_channel is not None:
            result['BusinessChannel'] = self.business_channel

        if self.file_path is not None:
            result['FilePath'] = self.file_path

        if self.is_local_admin is not None:
            result['IsLocalAdmin'] = self.is_local_admin

        if self.owner_type is not None:
            result['OwnerType'] = self.owner_type

        if self.password_expire_days is not None:
            result['PasswordExpireDays'] = self.password_expire_days

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AutoLockTime') is not None:
            self.auto_lock_time = m.get('AutoLockTime')

        if m.get('BusinessChannel') is not None:
            self.business_channel = m.get('BusinessChannel')

        if m.get('FilePath') is not None:
            self.file_path = m.get('FilePath')

        if m.get('IsLocalAdmin') is not None:
            self.is_local_admin = m.get('IsLocalAdmin')

        if m.get('OwnerType') is not None:
            self.owner_type = m.get('OwnerType')

        if m.get('PasswordExpireDays') is not None:
            self.password_expire_days = m.get('PasswordExpireDays')

        return self

