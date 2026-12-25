# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class RecipeSpec(DaraModel):
    def __init__(
        self,
        cpu: str = None,
        ecs_spec: str = None,
        gpu: str = None,
        gputype: str = None,
        memory: str = None,
        pod_count: int = None,
        quota_id: str = None,
        shared_memory: str = None,
    ):
        # 单个 Pod 的 CPU 规格，Kubernetes quantity 字符串（如 "4"）
        self.cpu = cpu
        # ECS 实例规格名称。当前启动 RLJob 时不支持此字段，请省略；非空值会返回 Recipe.InvalidParameter。示例仅说明名称格式。
        self.ecs_spec = ecs_spec
        # 单个 Pod 的 GPU 数量（如 "1"）
        self.gpu = gpu
        # 显卡类型（如 "A100"），支持值从既有配额 / 规格 API 获取
        self.gputype = gputype
        # 单个 Pod 的内存规格，Kubernetes quantity 字符串（如 "8Gi"），指主机内存而非 GPU 显存
        self.memory = memory
        # 该条目的 Pod 数量，缺省 1；仅当大于 0 时生效，否则由下游 RLJob 采用默认值 1
        self.pod_count = pod_count
        # 配额 ID；当前 RLJob 启动路径要求单一配额，多配额尚不支持
        self.quota_id = quota_id
        # 单个 Pod 的共享内存规格，Kubernetes quantity 字符串（如 "4Gi"）
        self.shared_memory = shared_memory

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cpu is not None:
            result['CPU'] = self.cpu

        if self.ecs_spec is not None:
            result['EcsSpec'] = self.ecs_spec

        if self.gpu is not None:
            result['GPU'] = self.gpu

        if self.gputype is not None:
            result['GPUType'] = self.gputype

        if self.memory is not None:
            result['Memory'] = self.memory

        if self.pod_count is not None:
            result['PodCount'] = self.pod_count

        if self.quota_id is not None:
            result['QuotaId'] = self.quota_id

        if self.shared_memory is not None:
            result['SharedMemory'] = self.shared_memory

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CPU') is not None:
            self.cpu = m.get('CPU')

        if m.get('EcsSpec') is not None:
            self.ecs_spec = m.get('EcsSpec')

        if m.get('GPU') is not None:
            self.gpu = m.get('GPU')

        if m.get('GPUType') is not None:
            self.gputype = m.get('GPUType')

        if m.get('Memory') is not None:
            self.memory = m.get('Memory')

        if m.get('PodCount') is not None:
            self.pod_count = m.get('PodCount')

        if m.get('QuotaId') is not None:
            self.quota_id = m.get('QuotaId')

        if m.get('SharedMemory') is not None:
            self.shared_memory = m.get('SharedMemory')

        return self

