# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class RLJobObservabilityConfig(DaraModel):
    def __init__(
        self,
        ray_dashboard_enabled: bool = None,
        xfuse_enabled: bool = None,
    ):
        # 是否开启 Ray Dashboard 入口。Ray 后端缺省 true，Monarch 后端缺省 false；Monarch 不接受 true
        self.ray_dashboard_enabled = ray_dashboard_enabled
        # 是否启用训练观测数据采集，默认 true。
        self.xfuse_enabled = xfuse_enabled

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.ray_dashboard_enabled is not None:
            result['RayDashboardEnabled'] = self.ray_dashboard_enabled

        if self.xfuse_enabled is not None:
            result['XfuseEnabled'] = self.xfuse_enabled

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('RayDashboardEnabled') is not None:
            self.ray_dashboard_enabled = m.get('RayDashboardEnabled')

        if m.get('XfuseEnabled') is not None:
            self.xfuse_enabled = m.get('XfuseEnabled')

        return self

