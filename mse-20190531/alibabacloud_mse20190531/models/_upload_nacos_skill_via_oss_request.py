# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UploadNacosSkillViaOssRequest(DaraModel):
    def __init__(
        self,
        commit_msg: str = None,
        instance_id: str = None,
        namespace_id: str = None,
        oss_object_name: str = None,
        overwrite: bool = None,
        target_version: str = None,
    ):
        # The commit message for the current skill upload.
        self.commit_msg = commit_msg
        # The ID of the Nacos instance.
        # 
        # This parameter is required.
        self.instance_id = instance_id
        # The ID of the namespace in the destination Nacos instance. To use the default namespace, explicitly pass public.
        # 
        # This parameter is required.
        self.namespace_id = namespace_id
        # The name of the OSS object that stores the skill ZIP file to be uploaded.
        # 
        # This parameter is required.
        self.oss_object_name = oss_object_name
        # Specifies whether to overwrite an existing skill. Default value: false.
        self.overwrite = overwrite
        # Specifies the target version to upload. This parameter is optional and serves as a fallback when no version information is included in the ZIP file.
        self.target_version = target_version

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.commit_msg is not None:
            result['CommitMsg'] = self.commit_msg

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.namespace_id is not None:
            result['NamespaceId'] = self.namespace_id

        if self.oss_object_name is not None:
            result['OssObjectName'] = self.oss_object_name

        if self.overwrite is not None:
            result['Overwrite'] = self.overwrite

        if self.target_version is not None:
            result['TargetVersion'] = self.target_version

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CommitMsg') is not None:
            self.commit_msg = m.get('CommitMsg')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('NamespaceId') is not None:
            self.namespace_id = m.get('NamespaceId')

        if m.get('OssObjectName') is not None:
            self.oss_object_name = m.get('OssObjectName')

        if m.get('Overwrite') is not None:
            self.overwrite = m.get('Overwrite')

        if m.get('TargetVersion') is not None:
            self.target_version = m.get('TargetVersion')

        return self

