# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_eds_aic20230930 import models as main_models
from darabonba.model import DaraModel

class BackupFileRequest(DaraModel):
    def __init__(
        self,
        android_instance_id_list: List[str] = None,
        backup_all: bool = None,
        backup_file_name: str = None,
        backup_file_path: str = None,
        backup_type: str = None,
        custom_scripts: List[main_models.BackupFileRequestCustomScripts] = None,
        description: str = None,
        exclude_app_list: List[str] = None,
        exclude_source_file_path_list: List[str] = None,
        source_app_list: List[str] = None,
        source_file_path_list: List[str] = None,
        upload_endpoint: str = None,
        upload_type: str = None,
    ):
        # The list of instance IDs.
        # 
        # This parameter is required.
        self.android_instance_id_list = android_instance_id_list
        # Specifies whether to perform a full-device backup.
        self.backup_all = backup_all
        # The name of the backup file.
        self.backup_file_name = backup_file_name
        # The upload address of the backup file.
        # > If you upload the file to an OSS bucket, call the describeBuckets operation to obtain the bucketName, and select ossObjectList to obtain the key. The key is the folder path in the OSS bucket. Concatenate them into `oss://${bucketName}/${key}`.
        # 
        # This parameter is required.
        self.backup_file_path = backup_file_path
        # The full-device backup link mode (optional). Specifies the backup method used for full-device backup. Different methods have different instance version requirements. PARTIAL_FILE (default): if not specified, the system selects based on the existing policy. FULL_FILE: full-device backup, which requires image version > 26.04 and Android system version 12, 14, or 17. FILE_SYSTEM: block-level file system image backup (fully retains file system data to resolve some app compatibility issues), which requires image version >= 26.09 and Android system version 12 or 14. If the corresponding version requirements are not met, the default method is used. This parameter takes effect only for full-device backup of VM instances.
        self.backup_type = backup_type
        # The user-defined backup scripts (optional). If this parameter is not specified, all instances use the built-in scripts of the platform, and the behavior remains exactly the same as before. Each item represents a script: if TestInstanceIds is specified, only the instances in the list use this script (which must be a subset of AndroidInstanceIdList); if not specified, the script serves as the full fallback script for this task (a task can have at most one item without TestInstanceIds). The array limit is 11. Contact Wuying technical support to use this field.
        self.custom_scripts = custom_scripts
        # The description of the backup file.
        self.description = description
        # The list of application package names excluded from full-device backup. For matched applications, only APK collection is skipped, and user data is backed up as usual. If this parameter is not specified, no applications are excluded.
        self.exclude_app_list = exclude_app_list
        # The list of file paths in the Android container to exclude during backup.
        self.exclude_source_file_path_list = exclude_source_file_path_list
        # The list of application package names to back up.
        self.source_app_list = source_app_list
        # The list of file paths to back up.
        self.source_file_path_list = source_file_path_list
        # The domain name of the backup address.
        # 
        # > If you upload the file to an OSS bucket, call the describeBuckets operation to obtain the bucket. If the cloud phone and the bucket are in the same region, obtain the intranetEndpoint field. If they are in different regions, obtain the extranetEndpoint field.
        self.upload_endpoint = upload_endpoint
        # The backup type.
        self.upload_type = upload_type

    def validate(self):
        if self.custom_scripts:
            for v1 in self.custom_scripts:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.android_instance_id_list is not None:
            result['AndroidInstanceIdList'] = self.android_instance_id_list

        if self.backup_all is not None:
            result['BackupAll'] = self.backup_all

        if self.backup_file_name is not None:
            result['BackupFileName'] = self.backup_file_name

        if self.backup_file_path is not None:
            result['BackupFilePath'] = self.backup_file_path

        if self.backup_type is not None:
            result['BackupType'] = self.backup_type

        result['CustomScripts'] = []
        if self.custom_scripts is not None:
            for k1 in self.custom_scripts:
                result['CustomScripts'].append(k1.to_map() if k1 else None)

        if self.description is not None:
            result['Description'] = self.description

        if self.exclude_app_list is not None:
            result['ExcludeAppList'] = self.exclude_app_list

        if self.exclude_source_file_path_list is not None:
            result['ExcludeSourceFilePathList'] = self.exclude_source_file_path_list

        if self.source_app_list is not None:
            result['SourceAppList'] = self.source_app_list

        if self.source_file_path_list is not None:
            result['SourceFilePathList'] = self.source_file_path_list

        if self.upload_endpoint is not None:
            result['UploadEndpoint'] = self.upload_endpoint

        if self.upload_type is not None:
            result['UploadType'] = self.upload_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AndroidInstanceIdList') is not None:
            self.android_instance_id_list = m.get('AndroidInstanceIdList')

        if m.get('BackupAll') is not None:
            self.backup_all = m.get('BackupAll')

        if m.get('BackupFileName') is not None:
            self.backup_file_name = m.get('BackupFileName')

        if m.get('BackupFilePath') is not None:
            self.backup_file_path = m.get('BackupFilePath')

        if m.get('BackupType') is not None:
            self.backup_type = m.get('BackupType')

        self.custom_scripts = []
        if m.get('CustomScripts') is not None:
            for k1 in m.get('CustomScripts'):
                temp_model = main_models.BackupFileRequestCustomScripts()
                self.custom_scripts.append(temp_model.from_map(k1))

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('ExcludeAppList') is not None:
            self.exclude_app_list = m.get('ExcludeAppList')

        if m.get('ExcludeSourceFilePathList') is not None:
            self.exclude_source_file_path_list = m.get('ExcludeSourceFilePathList')

        if m.get('SourceAppList') is not None:
            self.source_app_list = m.get('SourceAppList')

        if m.get('SourceFilePathList') is not None:
            self.source_file_path_list = m.get('SourceFilePathList')

        if m.get('UploadEndpoint') is not None:
            self.upload_endpoint = m.get('UploadEndpoint')

        if m.get('UploadType') is not None:
            self.upload_type = m.get('UploadType')

        return self

class BackupFileRequestCustomScripts(DaraModel):
    def __init__(
        self,
        oss_bucket: str = None,
        oss_endpoint: str = None,
        oss_object_key: str = None,
        oss_region: str = None,
        test_instance_ids: List[str] = None,
    ):
        # The name of the user OSS bucket.
        self.oss_bucket = oss_bucket
        # The internal endpoint of the user OSS (must end with -internal.aliyuncs.com).
        self.oss_endpoint = oss_endpoint
        # The objectKey of the user OSS (the path of the script in the bucket).
        self.oss_object_key = oss_object_key
        # The region of the user OSS bucket (must be the same as the instance region).
        self.oss_region = oss_region
        # Optional. The list of instance IDs bound to this script, which must be a subset of the current AndroidInstanceIdList. If this parameter is not specified, the script serves as the full fallback script for this task. Maximum 100.
        self.test_instance_ids = test_instance_ids

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.oss_bucket is not None:
            result['OssBucket'] = self.oss_bucket

        if self.oss_endpoint is not None:
            result['OssEndpoint'] = self.oss_endpoint

        if self.oss_object_key is not None:
            result['OssObjectKey'] = self.oss_object_key

        if self.oss_region is not None:
            result['OssRegion'] = self.oss_region

        if self.test_instance_ids is not None:
            result['TestInstanceIds'] = self.test_instance_ids

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('OssBucket') is not None:
            self.oss_bucket = m.get('OssBucket')

        if m.get('OssEndpoint') is not None:
            self.oss_endpoint = m.get('OssEndpoint')

        if m.get('OssObjectKey') is not None:
            self.oss_object_key = m.get('OssObjectKey')

        if m.get('OssRegion') is not None:
            self.oss_region = m.get('OssRegion')

        if m.get('TestInstanceIds') is not None:
            self.test_instance_ids = m.get('TestInstanceIds')

        return self

