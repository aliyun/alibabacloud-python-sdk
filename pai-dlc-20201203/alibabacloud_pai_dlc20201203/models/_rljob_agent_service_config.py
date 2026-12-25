# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_pai_dlc20201203 import models as main_models
from darabonba.model import DaraModel

class RLJobAgentServiceConfig(DaraModel):
    def __init__(
        self,
        enable: bool = None,
        env: List[main_models.RLJobAgentServiceEnvVar] = None,
    ):
        # 是否为作业开通伴生 AgentService，缺省 false
        self.enable = enable
        # Name/Value 环境变量列表，不能覆盖平台保留变量。GetRLJob 对 E2B_API_KEY 和平台指定凭据项的 Value 返回 *，其他值保持不变；不保证所有自定义敏感值均会自动脱敏。
        self.env = env

    def validate(self):
        if self.env:
            for v1 in self.env:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.enable is not None:
            result['Enable'] = self.enable

        result['Env'] = []
        if self.env is not None:
            for k1 in self.env:
                result['Env'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Enable') is not None:
            self.enable = m.get('Enable')

        self.env = []
        if m.get('Env') is not None:
            for k1 in m.get('Env'):
                temp_model = main_models.RLJobAgentServiceEnvVar()
                self.env.append(temp_model.from_map(k1))

        return self

