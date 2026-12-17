# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetRdGlobalOnceTaskResultInfoRequest(DaraModel):
    def __init__(
        self,
        task_name: str = None,
        task_type: str = None,
    ):
        # The task name. This is the task name passed when the global task is initiated and is used to match the most recent root task record. Valid values:
        # - **RefreshAssets**: Synchronize assets.
        # - **CreateOrUpdateAssetGroup**: Create or update an asset group.
        # - **DeleteGroup**: Delete a group.
        # - **ModifyAssetImportant**: Modify asset importance.
        # - **ModifyTagWithUuid**: Modify asset tags.
        # - **DeleteTagWithUuid**: Delete asset tags.
        # - **ModifyPushAllTask**: Deliver a plug-in task.
        # Other names are passed through as one-time task names.
        # 
        # This parameter is required.
        self.task_name = task_name
        # The task type. Only **RESOURCE_DIRECTORY_JOB** (global task for a resource directory) is supported. Other values return an invalid parameter error.
        # 
        # This parameter is required.
        self.task_type = task_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.task_name is not None:
            result['TaskName'] = self.task_name

        if self.task_type is not None:
            result['TaskType'] = self.task_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('TaskName') is not None:
            self.task_name = m.get('TaskName')

        if m.get('TaskType') is not None:
            self.task_type = m.get('TaskType')

        return self

