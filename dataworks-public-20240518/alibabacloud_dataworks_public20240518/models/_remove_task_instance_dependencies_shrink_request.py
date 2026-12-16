# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class RemoveTaskInstanceDependenciesShrinkRequest(DaraModel):
    def __init__(
        self,
        comment: str = None,
        id: int = None,
        upstream_task_instance_ids_shrink: str = None,
    ):
        # The comment.
        self.comment = comment
        # The ID of the downstream task instance from which you want to remove upstream dependencies. You can obtain the ID from PagingInfo.TaskInstances[].Id in the response of [ListTaskInstances](https://api.aliyun.com/document/dataworks-public/2024-05-18/ListTaskInstances).
        # 
        # This parameter is required.
        self.id = id
        # The IDs of the upstream task instances from which you want to remove dependencies. You can specify up to 100 IDs at a time. You can obtain the IDs from PagingInfo.UpstreamTaskInstances[].TaskInstance.Id in the response of [ListUpstreamTaskInstances](https://api.aliyun.com/document/dataworks-public/2024-05-18/ListUpstreamTaskInstances).
        self.upstream_task_instance_ids_shrink = upstream_task_instance_ids_shrink

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.comment is not None:
            result['Comment'] = self.comment

        if self.id is not None:
            result['Id'] = self.id

        if self.upstream_task_instance_ids_shrink is not None:
            result['UpstreamTaskInstanceIds'] = self.upstream_task_instance_ids_shrink

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Comment') is not None:
            self.comment = m.get('Comment')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('UpstreamTaskInstanceIds') is not None:
            self.upstream_task_instance_ids_shrink = m.get('UpstreamTaskInstanceIds')

        return self

