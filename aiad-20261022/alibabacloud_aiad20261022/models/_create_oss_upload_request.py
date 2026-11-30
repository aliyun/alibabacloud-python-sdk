# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateOssUploadRequest(DaraModel):
    def __init__(
        self,
        client_token: str = None,
        file_ext: str = None,
        file_name: str = None,
        file_type: str = None,
    ):
        # 幂等提交键；同一次逻辑请求重试保持不变，新请求换新值。具体必填性见本行。
        self.client_token = client_token
        # 扩展名，按配置白名单校验，可使用 .png / .mp4 等。
        # 
        # This parameter is required.
        self.file_ext = file_ext
        # 文件名；媒资查询结果中为可下载名称。
        # 
        # This parameter is required.
        self.file_name = file_name
        # 业务用途标记，非空且最长 64 字符；不是 MIME Type 枚举。
        # 
        # This parameter is required.
        self.file_type = file_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.file_ext is not None:
            result['FileExt'] = self.file_ext

        if self.file_name is not None:
            result['FileName'] = self.file_name

        if self.file_type is not None:
            result['FileType'] = self.file_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('FileExt') is not None:
            self.file_ext = m.get('FileExt')

        if m.get('FileName') is not None:
            self.file_name = m.get('FileName')

        if m.get('FileType') is not None:
            self.file_type = m.get('FileType')

        return self

