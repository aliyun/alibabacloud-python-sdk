# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GenerateRdGlobalOnceTaskRequest(DaraModel):
    def __init__(
        self,
        param: str = None,
        task_name: str = None,
        task_type: str = None,
    ):
        # The task parameters. This parameter is required. Specify a JSON string that is passed through as the context. The keys vary based on the TaskName parameter. If TaskName is set to **RefreshAssets**, the key is AssetType, which specifies the asset type. Valid values of AssetType: ecs, cloud_product, container_image, and cloud_k8s. Default value: ecs. If TaskName is set to **CreateOrUpdateAssetGroup**, the keys are GroupName and Uuids. If TaskName is set to **DeleteGroup**, the key is GroupName. If TaskName is set to **ModifyAssetImportant**, the keys are UuidList and ImportantCode. If TaskName is set to **ModifyTagWithUuid**, the keys are TagList, TagId, Target, UuidList, and MachineTypes. If TaskName is set to **DeleteTagWithUuid**, the keys are TagName and UuidList. If TaskName is set to **ModifyPushAllTask**, the keys are Tasks and Uuids. If TaskName is set to other values, the keys are taskType, taskName, source, and param. If taskType is empty, the parameter is discarded. The semantics of each key are the same as those of the parameters with the same names in public API operations.
        # 
        # This parameter is required.
        self.param = param
        # The node name. This parameter is required. The node is dispatched to member accounts and executed based on this name. Valid values: **RefreshAssets** (asset synchronization), **CreateOrUpdateAssetGroup** (creates or updates an asset group), **DeleteGroup** (deletes a group), **ModifyAssetImportant** (modifies the importance level of an asset), **ModifyTagWithUuid** (modifies an asset label), **DeleteTagWithUuid** (deletes an asset label), and **ModifyPushAllTask** (dispatches a plugin node). If you specify other values, the pass-through branch is used. In this case, the Param parameter must be a JSON string that contains taskType, taskName, source, and param. The request is then forwarded as a one-time node to the member accounts.
        # 
        # This parameter is required.
        self.task_name = task_name
        # The task type. This parameter is required. Only **RESOURCE_DIRECTORY_JOB** is supported, which specifies a global task for a resource directory. If you specify other values, the IllegalParam error is returned.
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
        if self.param is not None:
            result['Param'] = self.param

        if self.task_name is not None:
            result['TaskName'] = self.task_name

        if self.task_type is not None:
            result['TaskType'] = self.task_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Param') is not None:
            self.param = m.get('Param')

        if m.get('TaskName') is not None:
            self.task_name = m.get('TaskName')

        if m.get('TaskType') is not None:
            self.task_type = m.get('TaskType')

        return self

