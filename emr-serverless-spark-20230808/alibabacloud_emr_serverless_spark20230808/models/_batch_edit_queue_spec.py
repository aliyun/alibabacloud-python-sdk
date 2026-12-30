# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_emr_serverless_spark20230808 import models as main_models
from darabonba.model import DaraModel

class BatchEditQueueSpec(DaraModel):
    def __init__(
        self,
        description: str = None,
        environments: List[str] = None,
        gpu_spec: List[str] = None,
        resource_spec: main_models.ResourceSpec = None,
        workspace_queue_name: str = None,
    ):
        # 队列描述。不传表示不修改。
        self.description = description
        # 运行环境。不传表示不修改。
        self.environments = environments
        # GPU 机型列表。不传表示不修改。
        self.gpu_spec = gpu_spec
        # 资源规格（绝对目标值）。不传表示只修改描述 / 环境 / gpuSpec，不重算配额。
        self.resource_spec = resource_spec
        # 队列名称。
        # 
        # This parameter is required.
        self.workspace_queue_name = workspace_queue_name

    def validate(self):
        if self.resource_spec:
            self.resource_spec.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.description is not None:
            result['description'] = self.description

        if self.environments is not None:
            result['environments'] = self.environments

        if self.gpu_spec is not None:
            result['gpuSpec'] = self.gpu_spec

        if self.resource_spec is not None:
            result['resourceSpec'] = self.resource_spec.to_map()

        if self.workspace_queue_name is not None:
            result['workspaceQueueName'] = self.workspace_queue_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('environments') is not None:
            self.environments = m.get('environments')

        if m.get('gpuSpec') is not None:
            self.gpu_spec = m.get('gpuSpec')

        if m.get('resourceSpec') is not None:
            temp_model = main_models.ResourceSpec()
            self.resource_spec = temp_model.from_map(m.get('resourceSpec'))

        if m.get('workspaceQueueName') is not None:
            self.workspace_queue_name = m.get('workspaceQueueName')

        return self

