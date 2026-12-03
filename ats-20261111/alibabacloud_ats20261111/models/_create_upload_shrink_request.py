# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateUploadShrinkRequest(DaraModel):
    def __init__(
        self,
        client_token: str = None,
        file_name: str = None,
        purpose: str = None,
        sha_256: str = None,
        size_bytes: int = None,
        target_ref_shrink: str = None,
        workspace_id: str = None,
    ):
        # 幂等标识，长度为 1 至 128 个字符，禁止 U+0000 至 U+001F 及 U+007F 控制字符，由 ATS 后端在业务执行前校验。
        # 
        # This parameter is required.
        self.client_token = client_token
        # 文件名
        # 
        # This parameter is required.
        self.file_name = file_name
        # 上传用途
        # 
        # This parameter is required.
        self.purpose = purpose
        # 文件 SHA-256 摘要，必须为 64 位十六进制字符串，格式由 ATS 后端在业务执行前校验。
        # 
        # This parameter is required.
        self.sha_256 = sha_256
        # 文件字节数
        # 
        # This parameter is required.
        self.size_bytes = size_bytes
        # 目标引用。
        self.target_ref_shrink = target_ref_shrink
        # UUID 标识
        # 
        # This parameter is required.
        self.workspace_id = workspace_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.file_name is not None:
            result['FileName'] = self.file_name

        if self.purpose is not None:
            result['Purpose'] = self.purpose

        if self.sha_256 is not None:
            result['Sha256'] = self.sha_256

        if self.size_bytes is not None:
            result['SizeBytes'] = self.size_bytes

        if self.target_ref_shrink is not None:
            result['TargetRef'] = self.target_ref_shrink

        if self.workspace_id is not None:
            result['WorkspaceId'] = self.workspace_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('FileName') is not None:
            self.file_name = m.get('FileName')

        if m.get('Purpose') is not None:
            self.purpose = m.get('Purpose')

        if m.get('Sha256') is not None:
            self.sha_256 = m.get('Sha256')

        if m.get('SizeBytes') is not None:
            self.size_bytes = m.get('SizeBytes')

        if m.get('TargetRef') is not None:
            self.target_ref_shrink = m.get('TargetRef')

        if m.get('WorkspaceId') is not None:
            self.workspace_id = m.get('WorkspaceId')

        return self

