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
        # The CPU specification of a single pod, represented as a Kubernetes quantity string such as "4".
        self.cpu = cpu
        # The name of the ECS instance specification. This field is not supported when starting an RLJob. Omit this field. A non-empty value returns Recipe.InvalidParameter. The example only illustrates the name format.
        self.ecs_spec = ecs_spec
        # The number of GPUs for a single pod, such as "1".
        self.gpu = gpu
        # The GPU type, such as "A100". You can obtain the supported values from the existing quota or specification API.
        self.gputype = gputype
        # The memory specification of a single pod, represented as a Kubernetes quantity string such as "8Gi". This refers to the host memory rather than the GPU memory.
        self.memory = memory
        # The number of pods for the entry. The default value is 1. This parameter takes effect only when the value is greater than 0. Otherwise, the downstream RLJob uses the default value of 1.
        self.pod_count = pod_count
        # The quota ID. The current RLJob startup path requires a single quota. Multiple quotas are not supported.
        self.quota_id = quota_id
        # The shared memory specification of a single pod, represented as a Kubernetes quantity string such as "4Gi".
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

