# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SubmitVideoAutoFlipJobRequest(DaraModel):
    def __init__(
        self,
        client_token: str = None,
        media_id: str = None,
        output_height: int = None,
        output_width: int = None,
        user_data: str = None,
    ):
        # 幂等提交键；同一次逻辑请求重试保持不变，新请求换新值。具体必填性见本行。
        self.client_token = client_token
        # 源视频媒资 ID。必须是当前调用身份可访问的、状态 Normal 的视频；文件大小大于 0 且不超过当前媒资大小上限（文档为 5 GiB）。不接受 URL。不能为空白或含控制字符。
        # 
        # This parameter is required.
        self.media_id = media_id
        # 输出视频高度（像素），必填正整数；无默认值。不限于竖屏或 9:16 比例。
        # 
        # This parameter is required.
        self.output_height = output_height
        # 输出视频宽度（像素），必填正整数；无默认值。比例和实际处理能力由下游决定。
        # 
        # This parameter is required.
        self.output_width = output_width
        # 可选 JSON 对象字符串，最大 8192 字符，保存并在任务查询中回传；不能传非空 NotifyAddress（不支持回调）。
        self.user_data = user_data

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.media_id is not None:
            result['MediaId'] = self.media_id

        if self.output_height is not None:
            result['OutputHeight'] = self.output_height

        if self.output_width is not None:
            result['OutputWidth'] = self.output_width

        if self.user_data is not None:
            result['UserData'] = self.user_data

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('MediaId') is not None:
            self.media_id = m.get('MediaId')

        if m.get('OutputHeight') is not None:
            self.output_height = m.get('OutputHeight')

        if m.get('OutputWidth') is not None:
            self.output_width = m.get('OutputWidth')

        if m.get('UserData') is not None:
            self.user_data = m.get('UserData')

        return self

