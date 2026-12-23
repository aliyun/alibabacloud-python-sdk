# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_agentcore20260804 import models as main_models
from darabonba.model import DaraModel

class UploadSkillViaOssRequest(DaraModel):
    def __init__(
        self,
        body: main_models.UploadSkillViaOssRequestBody = None,
    ):
        # The request body.
        self.body = body

    def validate(self):
        if self.body:
            self.body.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.body is not None:
            result['body'] = self.body.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('body') is not None:
            temp_model = main_models.UploadSkillViaOssRequestBody()
            self.body = temp_model.from_map(m.get('body'))

        return self

class UploadSkillViaOssRequestBody(DaraModel):
    def __init__(
        self,
        commit_msg: str = None,
        display_name: str = None,
        oss_object_name: str = None,
        overwrite: bool = None,
        target_version: str = None,
    ):
        # The commit message.
        self.commit_msg = commit_msg
        # The display name of the skill. This parameter is optional. The name can be up to 128 Unicode characters in length and cannot contain line breaks or control characters.
        self.display_name = display_name
        # The name of the OSS object.
        # 
        # This parameter is required.
        self.oss_object_name = oss_object_name
        # Specifies whether to overwrite an existing skill. Default value: false.
        self.overwrite = overwrite
        # Specifies the target version for the upload. This parameter is optional and serves as a fallback when the ZIP file does not contain version information.
        self.target_version = target_version

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.commit_msg is not None:
            result['commitMsg'] = self.commit_msg

        if self.display_name is not None:
            result['displayName'] = self.display_name

        if self.oss_object_name is not None:
            result['ossObjectName'] = self.oss_object_name

        if self.overwrite is not None:
            result['overwrite'] = self.overwrite

        if self.target_version is not None:
            result['targetVersion'] = self.target_version

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('commitMsg') is not None:
            self.commit_msg = m.get('commitMsg')

        if m.get('displayName') is not None:
            self.display_name = m.get('displayName')

        if m.get('ossObjectName') is not None:
            self.oss_object_name = m.get('ossObjectName')

        if m.get('overwrite') is not None:
            self.overwrite = m.get('overwrite')

        if m.get('targetVersion') is not None:
            self.target_version = m.get('targetVersion')

        return self

