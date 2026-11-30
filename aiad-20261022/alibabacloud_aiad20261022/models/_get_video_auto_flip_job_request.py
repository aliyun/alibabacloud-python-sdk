# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetVideoAutoFlipJobRequest(DaraModel):
    def __init__(
        self,
        job_id: str = None,
        yike_lang: str = None,
    ):
        # Submit 返回的任务 ID，不能为空白或含控制字符。
        # 
        # This parameter is required.
        self.job_id = job_id
        # 可选的展示错误语言，例如 zh-CN、en-US；只影响展示文案，不改变错误码或任务状态。
        self.yike_lang = yike_lang

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.job_id is not None:
            result['JobId'] = self.job_id

        if self.yike_lang is not None:
            result['YikeLang'] = self.yike_lang

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('JobId') is not None:
            self.job_id = m.get('JobId')

        if m.get('YikeLang') is not None:
            self.yike_lang = m.get('YikeLang')

        return self

