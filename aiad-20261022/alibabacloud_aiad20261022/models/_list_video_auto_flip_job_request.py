# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListVideoAutoFlipJobRequest(DaraModel):
    def __init__(
        self,
        page_number: int = None,
        page_size: int = None,
        status: str = None,
        yike_lang: str = None,
    ):
        # 页码，从 1 开始，省略默认 1，显式 null 不合法。偏移量 (PageNumber-1)*PageSize 不得超过 2147483647。
        self.page_number = page_number
        # 每页数量，省略默认 20，显式 null 不合法。
        self.page_size = page_size
        # 按任务状态筛选：CREATED、EXECUTING、FINISHED、FAILED；不区分大小写，忽略首尾空白，不传或空白查询全部。不得含控制字符。为保留后端大小写兼容性，此处不配置平台严格枚举。
        self.status = status
        # 可选的展示错误语言，例如 zh-CN、en-US；只影响展示文案，不改变错误码或任务状态。
        self.yike_lang = yike_lang

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.status is not None:
            result['Status'] = self.status

        if self.yike_lang is not None:
            result['YikeLang'] = self.yike_lang

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('YikeLang') is not None:
            self.yike_lang = m.get('YikeLang')

        return self

