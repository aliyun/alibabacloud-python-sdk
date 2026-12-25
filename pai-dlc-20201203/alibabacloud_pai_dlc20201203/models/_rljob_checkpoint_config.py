# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class RLJobCheckpointConfig(DaraModel):
    def __init__(
        self,
        path: str = None,
        save_interval_steps: int = None,
    ):
        # 工作容器内的绝对路径，必须位于可读写的数据源挂载目录内。
        # 
        # This parameter is required.
        self.path = path
        # Checkpoint 保存间隔。-1 表示关闭，正整数表示每 N 个训练步保存
        self.save_interval_steps = save_interval_steps

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.path is not None:
            result['Path'] = self.path

        if self.save_interval_steps is not None:
            result['SaveIntervalSteps'] = self.save_interval_steps

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Path') is not None:
            self.path = m.get('Path')

        if m.get('SaveIntervalSteps') is not None:
            self.save_interval_steps = m.get('SaveIntervalSteps')

        return self

