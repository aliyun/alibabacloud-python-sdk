# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class BackupAndroidInstanceRequest(DaraModel):
    def __init__(
        self,
        android_instance_id_list: List[str] = None,
        backup_file_name: str = None,
        backup_file_path: str = None,
        backup_type: str = None,
        description: str = None,
        exclude_app_list: List[str] = None,
        upload_endpoint: str = None,
    ):
        # The list of instance IDs.
        # 
        # This parameter is required.
        self.android_instance_id_list = android_instance_id_list
        # The name of the backup file.
        self.backup_file_name = backup_file_name
        # The upload URL of the backup file.
        # 
        # This parameter is required.
        self.backup_file_path = backup_file_path
        # The full instance backup mode. This parameter is optional and specifies the backup method used for the full instance backup. Different methods have different instance version requirements. PARTIAL_FILE (default): if not specified, the system selects the method based on existing policies. FULL_FILE: full instance backup, which requires an image version later than 26.04 and Android 12, 14, or 17. FILE_SYSTEM: block-level file system image backup, which fully retains file system data to resolve application compatibility issues and requires an image version of 26.09 or later and Android 12 or 14. If the corresponding version requirements are not met, the default method is used. This parameter takes effect only for full instance backups of VM instances.
        self.backup_type = backup_type
        # The description of the full instance backup.
        self.description = description
        # The list of excluded application package names for full instance backup. Matched applications skip APK collection while user data is backed up as usual. If this parameter is not specified, no applications are excluded.
        self.exclude_app_list = exclude_app_list
        # The backup region.
        # 
        # This parameter is required.
        self.upload_endpoint = upload_endpoint

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.android_instance_id_list is not None:
            result['AndroidInstanceIdList'] = self.android_instance_id_list

        if self.backup_file_name is not None:
            result['BackupFileName'] = self.backup_file_name

        if self.backup_file_path is not None:
            result['BackupFilePath'] = self.backup_file_path

        if self.backup_type is not None:
            result['BackupType'] = self.backup_type

        if self.description is not None:
            result['Description'] = self.description

        if self.exclude_app_list is not None:
            result['ExcludeAppList'] = self.exclude_app_list

        if self.upload_endpoint is not None:
            result['UploadEndpoint'] = self.upload_endpoint

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AndroidInstanceIdList') is not None:
            self.android_instance_id_list = m.get('AndroidInstanceIdList')

        if m.get('BackupFileName') is not None:
            self.backup_file_name = m.get('BackupFileName')

        if m.get('BackupFilePath') is not None:
            self.backup_file_path = m.get('BackupFilePath')

        if m.get('BackupType') is not None:
            self.backup_type = m.get('BackupType')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('ExcludeAppList') is not None:
            self.exclude_app_list = m.get('ExcludeAppList')

        if m.get('UploadEndpoint') is not None:
            self.upload_endpoint = m.get('UploadEndpoint')

        return self

