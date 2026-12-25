# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict, Any

from darabonba.model import DaraModel

class RLJobSettings(DaraModel):
    def __init__(
        self,
        advanced_settings: Dict[str, Any] = None,
        business_user_id: str = None,
        caller: str = None,
        enable_rdma: bool = None,
        pipeline_id: str = None,
        tags: Dict[str, str] = None,
    ):
        # 沿用 DLC 的高级设置键值约定；运行时值须为字符串且键不能为空，具体选项是否生效取决于运行环境支持。
        self.advanced_settings = advanced_settings
        # 作业关联用户 ID，沿用 DLC 的受信调用方规则。
        self.business_user_id = business_user_id
        # 调用方标识，与 DLC Settings.Caller 一致。
        self.caller = caller
        # 沿用 DLC 的 RDMA 配置，是否生效取决于配额和运行环境。
        self.enable_rdma = enable_rdma
        # 工作流 ID，与 DLC Settings.PipelineId 一致。
        self.pipeline_id = pipeline_id
        # DLC 作业标签，场景使用 rls.scene。
        self.tags = tags

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.advanced_settings is not None:
            result['AdvancedSettings'] = self.advanced_settings

        if self.business_user_id is not None:
            result['BusinessUserId'] = self.business_user_id

        if self.caller is not None:
            result['Caller'] = self.caller

        if self.enable_rdma is not None:
            result['EnableRDMA'] = self.enable_rdma

        if self.pipeline_id is not None:
            result['PipelineId'] = self.pipeline_id

        if self.tags is not None:
            result['Tags'] = self.tags

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AdvancedSettings') is not None:
            self.advanced_settings = m.get('AdvancedSettings')

        if m.get('BusinessUserId') is not None:
            self.business_user_id = m.get('BusinessUserId')

        if m.get('Caller') is not None:
            self.caller = m.get('Caller')

        if m.get('EnableRDMA') is not None:
            self.enable_rdma = m.get('EnableRDMA')

        if m.get('PipelineId') is not None:
            self.pipeline_id = m.get('PipelineId')

        if m.get('Tags') is not None:
            self.tags = m.get('Tags')

        return self

