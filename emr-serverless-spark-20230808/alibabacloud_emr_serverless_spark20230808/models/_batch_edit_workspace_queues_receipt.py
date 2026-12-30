# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class BatchEditWorkspaceQueuesReceipt(DaraModel):
    def __init__(
        self,
        accepted_queues: List[str] = None,
        skipped_queues: List[str] = None,
        workflow_instance_id: int = None,
        workspace_id: str = None,
    ):
        # 这些队列的目标形态会在工作流里被逐步写下去。
        self.accepted_queues = accepted_queues
        # 现值已经等于目标值，无需任何写入。
        self.skipped_queues = skipped_queues
        # 为 null 表示本次请求的全部队列都已经是目标形态，没有起工作流（幂等 no-op）。
        self.workflow_instance_id = workflow_instance_id
        # 工作空间id。
        self.workspace_id = workspace_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.accepted_queues is not None:
            result['acceptedQueues'] = self.accepted_queues

        if self.skipped_queues is not None:
            result['skippedQueues'] = self.skipped_queues

        if self.workflow_instance_id is not None:
            result['workflowInstanceId'] = self.workflow_instance_id

        if self.workspace_id is not None:
            result['workspaceId'] = self.workspace_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('acceptedQueues') is not None:
            self.accepted_queues = m.get('acceptedQueues')

        if m.get('skippedQueues') is not None:
            self.skipped_queues = m.get('skippedQueues')

        if m.get('workflowInstanceId') is not None:
            self.workflow_instance_id = m.get('workflowInstanceId')

        if m.get('workspaceId') is not None:
            self.workspace_id = m.get('workspaceId')

        return self

