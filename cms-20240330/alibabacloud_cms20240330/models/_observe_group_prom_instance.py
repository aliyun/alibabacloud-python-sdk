# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ObserveGroupPromInstance(DaraModel):
    def __init__(
        self,
        id: str = None,
        kind: str = None,
        region: str = None,
        time: str = None,
    ):
        # Prometheus 实例 ID，如 rw-xxxxxxxxxx。
        self.id = id
        # 实例来源：system 表示系统根据 workspace/UModel 自动识别，custom 表示用户在控制台手动选择。
        self.kind = kind
        # Prometheus 实例所在地域。为空时后端按观测分组所属 workspace 地域补齐。
        self.region = region
        # 记录写入或选择时间，格式 yyyy-MM-dd HH:mm:ss。
        self.time = time

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.id is not None:
            result['id'] = self.id

        if self.kind is not None:
            result['kind'] = self.kind

        if self.region is not None:
            result['region'] = self.region

        if self.time is not None:
            result['time'] = self.time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('id') is not None:
            self.id = m.get('id')

        if m.get('kind') is not None:
            self.kind = m.get('kind')

        if m.get('region') is not None:
            self.region = m.get('region')

        if m.get('time') is not None:
            self.time = m.get('time')

        return self

