# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class BeginAssetUploadShrinkRequest(DaraModel):
    def __init__(
        self,
        body_shrink: str = None,
        client_token: str = None,
    ):
        # 新建资产或为已有资产申请上传地址。
        # 
        # This parameter is required.
        self.body_shrink = body_shrink
        # 可选的幂等标识，最长 128 个字符，不能仅包含空白。仅对该资产最近一次上传请求有效。以相同标识重试时，请保持所有参数一致，否则返回 409。再次发起上传会替换前一次标识。
        self.client_token = client_token

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.body_shrink is not None:
            result['body'] = self.body_shrink

        if self.client_token is not None:
            result['clientToken'] = self.client_token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('body') is not None:
            self.body_shrink = m.get('body')

        if m.get('clientToken') is not None:
            self.client_token = m.get('clientToken')

        return self

