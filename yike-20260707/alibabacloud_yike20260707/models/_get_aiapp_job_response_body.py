# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Any

from alibabacloud_yike20260707 import models as main_models
from darabonba.model import DaraModel

class GetAIAppJobResponseBody(DaraModel):
    def __init__(
        self,
        aiapp_job: main_models.GetAIAppJobResponseBodyAIAppJob = None,
        artifacts: List[main_models.GetAIAppJobResponseBodyArtifacts] = None,
        request_id: str = None,
    ):
        # The task information.
        self.aiapp_job = aiapp_job
        # The output artifacts.
        self.artifacts = artifacts
        # The request ID.
        self.request_id = request_id

    def validate(self):
        if self.aiapp_job:
            self.aiapp_job.validate()
        if self.artifacts:
            for v1 in self.artifacts:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.aiapp_job is not None:
            result['AIAppJob'] = self.aiapp_job.to_map()

        result['Artifacts'] = []
        if self.artifacts is not None:
            for k1 in self.artifacts:
                result['Artifacts'].append(k1.to_map() if k1 else None)

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AIAppJob') is not None:
            temp_model = main_models.GetAIAppJobResponseBodyAIAppJob()
            self.aiapp_job = temp_model.from_map(m.get('AIAppJob'))

        self.artifacts = []
        if m.get('Artifacts') is not None:
            for k1 in m.get('Artifacts'):
                temp_model = main_models.GetAIAppJobResponseBodyArtifacts()
                self.artifacts.append(temp_model.from_map(k1))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class GetAIAppJobResponseBodyArtifacts(DaraModel):
    def __init__(
        self,
        asset_id: str = None,
        name: str = None,
        status: str = None,
        type: str = None,
        url: str = None,
    ):
        # The artifact ID, which is the media asset ID obtained after registration.
        self.asset_id = asset_id
        # The artifact name.
        self.name = name
        # The artifact status.
        self.status = status
        # The asset type. Valid values: image, audio, video, document, and text.
        self.type = type
        # The artifact URL.
        self.url = url

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.asset_id is not None:
            result['AssetId'] = self.asset_id

        if self.name is not None:
            result['Name'] = self.name

        if self.status is not None:
            result['Status'] = self.status

        if self.type is not None:
            result['Type'] = self.type

        if self.url is not None:
            result['Url'] = self.url

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AssetId') is not None:
            self.asset_id = m.get('AssetId')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        if m.get('Url') is not None:
            self.url = m.get('Url')

        return self

class GetAIAppJobResponseBodyAIAppJob(DaraModel):
    def __init__(
        self,
        create_time: str = None,
        execution_scope: str = None,
        finish_time: str = None,
        job_id: str = None,
        node_results: str = None,
        node_runs: List[main_models.GetAIAppJobResponseBodyAIAppJobNodeRuns] = None,
        outputs: str = None,
        run_id: str = None,
        status: str = None,
        usage: str = None,
        user_data: str = None,
        version: str = None,
    ):
        # The creation time of the task.
        self.create_time = create_time
        # The execution scope.
        self.execution_scope = execution_scope
        # The end time of the task.
        self.finish_time = finish_time
        # The task ID.
        self.job_id = job_id
        # The node results of the workflow task. The content is in JSON format and varies based on the workflow configuration.
        self.node_results = node_results
        # The list of node run records. You can associate the records with nodes in the workflow by NodeId to view the execution status, outputs, and generated artifacts.
        self.node_runs = node_runs
        # The task outputs.
        self.outputs = outputs
        # The node run record identifier.
        self.run_id = run_id
        # The task status. Valid values:
        # - init: The task is created.
        # - running: The task is running.
        # - succeeded: The task execution succeeded.
        # - failed: The task execution failed.
        # - stopped: The task is stopped.
        self.status = status
        # The token consumption of the LLM nodes in the workflow.
        self.usage = usage
        # The custom information.
        self.user_data = user_data
        # The application version.
        self.version = version

    def validate(self):
        if self.node_runs:
            for v1 in self.node_runs:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.create_time is not None:
            result['CreateTime'] = self.create_time

        if self.execution_scope is not None:
            result['ExecutionScope'] = self.execution_scope

        if self.finish_time is not None:
            result['FinishTime'] = self.finish_time

        if self.job_id is not None:
            result['JobId'] = self.job_id

        if self.node_results is not None:
            result['NodeResults'] = self.node_results

        result['NodeRuns'] = []
        if self.node_runs is not None:
            for k1 in self.node_runs:
                result['NodeRuns'].append(k1.to_map() if k1 else None)

        if self.outputs is not None:
            result['Outputs'] = self.outputs

        if self.run_id is not None:
            result['RunId'] = self.run_id

        if self.status is not None:
            result['Status'] = self.status

        if self.usage is not None:
            result['Usage'] = self.usage

        if self.user_data is not None:
            result['UserData'] = self.user_data

        if self.version is not None:
            result['Version'] = self.version

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CreateTime') is not None:
            self.create_time = m.get('CreateTime')

        if m.get('ExecutionScope') is not None:
            self.execution_scope = m.get('ExecutionScope')

        if m.get('FinishTime') is not None:
            self.finish_time = m.get('FinishTime')

        if m.get('JobId') is not None:
            self.job_id = m.get('JobId')

        if m.get('NodeResults') is not None:
            self.node_results = m.get('NodeResults')

        self.node_runs = []
        if m.get('NodeRuns') is not None:
            for k1 in m.get('NodeRuns'):
                temp_model = main_models.GetAIAppJobResponseBodyAIAppJobNodeRuns()
                self.node_runs.append(temp_model.from_map(k1))

        if m.get('Outputs') is not None:
            self.outputs = m.get('Outputs')

        if m.get('RunId') is not None:
            self.run_id = m.get('RunId')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('Usage') is not None:
            self.usage = m.get('Usage')

        if m.get('UserData') is not None:
            self.user_data = m.get('UserData')

        if m.get('Version') is not None:
            self.version = m.get('Version')

        return self

class GetAIAppJobResponseBodyAIAppJobNodeRuns(DaraModel):
    def __init__(
        self,
        artifacts: List[main_models.GetAIAppJobResponseBodyAIAppJobNodeRunsArtifacts] = None,
        child_outputs: Any = None,
        child_status: str = None,
        child_task_id: str = None,
        error_message: str = None,
        node_id: str = None,
        node_type: str = None,
        node_version_id: str = None,
        outputs: Any = None,
        status: str = None,
    ):
        # The list of artifacts generated by the current node, including information such as the artifact name, type, and generation status.
        self.artifacts = artifacts
        # The original output object returned by the child workflow called by the current node. This field may be empty if the child workflow is not executed or no output is obtained.
        self.child_outputs = child_outputs
        # The child task status.
        self.child_status = child_status
        # The child task ID.
        self.child_task_id = child_task_id
        # The node error message.
        self.error_message = error_message
        # The business node ID.
        self.node_id = node_id
        # The run node type.
        self.node_type = node_type
        # The node version ID.
        self.node_version_id = node_version_id
        # The output data of the current node. The field names and types are determined by the output definition of the node.
        self.outputs = outputs
        # The node status.
        self.status = status

    def validate(self):
        if self.artifacts:
            for v1 in self.artifacts:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Artifacts'] = []
        if self.artifacts is not None:
            for k1 in self.artifacts:
                result['Artifacts'].append(k1.to_map() if k1 else None)

        if self.child_outputs is not None:
            result['ChildOutputs'] = self.child_outputs

        if self.child_status is not None:
            result['ChildStatus'] = self.child_status

        if self.child_task_id is not None:
            result['ChildTaskId'] = self.child_task_id

        if self.error_message is not None:
            result['ErrorMessage'] = self.error_message

        if self.node_id is not None:
            result['NodeId'] = self.node_id

        if self.node_type is not None:
            result['NodeType'] = self.node_type

        if self.node_version_id is not None:
            result['NodeVersionId'] = self.node_version_id

        if self.outputs is not None:
            result['Outputs'] = self.outputs

        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.artifacts = []
        if m.get('Artifacts') is not None:
            for k1 in m.get('Artifacts'):
                temp_model = main_models.GetAIAppJobResponseBodyAIAppJobNodeRunsArtifacts()
                self.artifacts.append(temp_model.from_map(k1))

        if m.get('ChildOutputs') is not None:
            self.child_outputs = m.get('ChildOutputs')

        if m.get('ChildStatus') is not None:
            self.child_status = m.get('ChildStatus')

        if m.get('ChildTaskId') is not None:
            self.child_task_id = m.get('ChildTaskId')

        if m.get('ErrorMessage') is not None:
            self.error_message = m.get('ErrorMessage')

        if m.get('NodeId') is not None:
            self.node_id = m.get('NodeId')

        if m.get('NodeType') is not None:
            self.node_type = m.get('NodeType')

        if m.get('NodeVersionId') is not None:
            self.node_version_id = m.get('NodeVersionId')

        if m.get('Outputs') is not None:
            self.outputs = m.get('Outputs')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

class GetAIAppJobResponseBodyAIAppJobNodeRunsArtifacts(DaraModel):
    def __init__(
        self,
        asset_id: str = None,
        description: str = None,
        name: str = None,
        status: str = None,
        type: str = None,
        url: str = None,
    ):
        # The artifact ID.
        self.asset_id = asset_id
        # The text content of the artifact.
        self.description = description
        # The artifact name.
        self.name = name
        # The artifact status.
        self.status = status
        # The asset type.
        self.type = type
        # The artifact URL.
        self.url = url

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.asset_id is not None:
            result['AssetId'] = self.asset_id

        if self.description is not None:
            result['Description'] = self.description

        if self.name is not None:
            result['Name'] = self.name

        if self.status is not None:
            result['Status'] = self.status

        if self.type is not None:
            result['Type'] = self.type

        if self.url is not None:
            result['Url'] = self.url

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AssetId') is not None:
            self.asset_id = m.get('AssetId')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        if m.get('Url') is not None:
            self.url = m.get('Url')

        return self

