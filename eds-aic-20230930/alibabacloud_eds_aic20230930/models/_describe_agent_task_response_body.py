# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_eds_aic20230930 import models as main_models
from darabonba.model import DaraModel

class DescribeAgentTaskResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        count: int = None,
        message: str = None,
        request_id: str = None,
        tasks: List[main_models.DescribeAgentTaskResponseBodyTasks] = None,
    ):
        # The API status code.
        self.code = code
        # The number of tasks.
        self.count = count
        # The response message.
        self.message = message
        # The request ID.
        self.request_id = request_id
        # The list of tasks.
        self.tasks = tasks

    def validate(self):
        if self.tasks:
            for v1 in self.tasks:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        if self.count is not None:
            result['Count'] = self.count

        if self.message is not None:
            result['Message'] = self.message

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        result['Tasks'] = []
        if self.tasks is not None:
            for k1 in self.tasks:
                result['Tasks'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Count') is not None:
            self.count = m.get('Count')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        self.tasks = []
        if m.get('Tasks') is not None:
            for k1 in m.get('Tasks'):
                temp_model = main_models.DescribeAgentTaskResponseBodyTasks()
                self.tasks.append(temp_model.from_map(k1))

        return self

class DescribeAgentTaskResponseBodyTasks(DaraModel):
    def __init__(
        self,
        agent_id: str = None,
        artifact_count: int = None,
        artifacts: List[main_models.DescribeAgentTaskResponseBodyTasksArtifacts] = None,
        current_status: str = None,
        digest_source: str = None,
        failed_reason: str = None,
        input_files: List[main_models.DescribeAgentTaskResponseBodyTasksInputFiles] = None,
        instance_id: str = None,
        reason: str = None,
        running_at: str = None,
        steps: str = None,
        task_digest: str = None,
        task_duration: str = None,
        task_id: str = None,
        task_result: str = None,
        user_prompt: str = None,
    ):
        # The ID of the custom agent bound to the task. An empty string is returned if no binding record exists for existing tasks.
        self.agent_id = agent_id
        # The number of task artifacts.
        self.artifact_count = artifact_count
        # The list of uploaded task artifacts.
        self.artifacts = artifacts
        # The current status of the task. Valid values:
        # 
        # - PENDING: The task is being created.
        # 
        # - RUNNING: The task is running.
        # 
        # - COMPLETED: The task is completed.
        # 
        # - FAILED: The task failed.
        # 
        # - TIMEOUT: The task execution timed out.
        self.current_status = current_status
        # The source of the digest. Valid values:
        # 
        # - PROMPT_AUTO: Automatically generated.
        # 
        # - RESULT_AUTO: Refined from the result.
        # 
        # - USER: Edited by the user.
        self.digest_source = digest_source
        # The reason for the task failure. This field is empty if the task succeeds. It exposes task_info.failed_reason to display failure details to users. Supported only in version 2612W1.
        self.failed_reason = failed_reason
        # The list of task attachments. This list persists after a page refresh. The control plane stores stable references and returns freshly signed download URLs with the attachment role when this field is returned. This field is an empty array if no attachments exist. Supported only in version 2612W1.
        self.input_files = input_files
        # The ID of the mobile node.
        self.instance_id = instance_id
        # The reason for the task status.
        self.reason = reason
        # The time when the task was created, in ISO 8601 format.
        self.running_at = running_at
        # The number of executed steps.
        self.steps = steps
        # The digest text of the task, with a maximum of 25 characters.
        self.task_digest = task_digest
        # The time consumed by the task. This field is returned only when CurrentStatus is FAILED or COMPLETED.
        self.task_duration = task_duration
        # The globally unique task ID.
        self.task_id = task_id
        # The task result (desired state) of the node. This field is returned only when CurrentStatus is COMPLETED or FAILED.
        self.task_result = task_result
        # The user instruction in natural language based on which the agent performs operations.
        self.user_prompt = user_prompt

    def validate(self):
        if self.artifacts:
            for v1 in self.artifacts:
                 if v1:
                    v1.validate()
        if self.input_files:
            for v1 in self.input_files:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.agent_id is not None:
            result['AgentId'] = self.agent_id

        if self.artifact_count is not None:
            result['ArtifactCount'] = self.artifact_count

        result['Artifacts'] = []
        if self.artifacts is not None:
            for k1 in self.artifacts:
                result['Artifacts'].append(k1.to_map() if k1 else None)

        if self.current_status is not None:
            result['CurrentStatus'] = self.current_status

        if self.digest_source is not None:
            result['DigestSource'] = self.digest_source

        if self.failed_reason is not None:
            result['FailedReason'] = self.failed_reason

        result['InputFiles'] = []
        if self.input_files is not None:
            for k1 in self.input_files:
                result['InputFiles'].append(k1.to_map() if k1 else None)

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.reason is not None:
            result['Reason'] = self.reason

        if self.running_at is not None:
            result['RunningAt'] = self.running_at

        if self.steps is not None:
            result['Steps'] = self.steps

        if self.task_digest is not None:
            result['TaskDigest'] = self.task_digest

        if self.task_duration is not None:
            result['TaskDuration'] = self.task_duration

        if self.task_id is not None:
            result['TaskId'] = self.task_id

        if self.task_result is not None:
            result['TaskResult'] = self.task_result

        if self.user_prompt is not None:
            result['UserPrompt'] = self.user_prompt

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AgentId') is not None:
            self.agent_id = m.get('AgentId')

        if m.get('ArtifactCount') is not None:
            self.artifact_count = m.get('ArtifactCount')

        self.artifacts = []
        if m.get('Artifacts') is not None:
            for k1 in m.get('Artifacts'):
                temp_model = main_models.DescribeAgentTaskResponseBodyTasksArtifacts()
                self.artifacts.append(temp_model.from_map(k1))

        if m.get('CurrentStatus') is not None:
            self.current_status = m.get('CurrentStatus')

        if m.get('DigestSource') is not None:
            self.digest_source = m.get('DigestSource')

        if m.get('FailedReason') is not None:
            self.failed_reason = m.get('FailedReason')

        self.input_files = []
        if m.get('InputFiles') is not None:
            for k1 in m.get('InputFiles'):
                temp_model = main_models.DescribeAgentTaskResponseBodyTasksInputFiles()
                self.input_files.append(temp_model.from_map(k1))

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('Reason') is not None:
            self.reason = m.get('Reason')

        if m.get('RunningAt') is not None:
            self.running_at = m.get('RunningAt')

        if m.get('Steps') is not None:
            self.steps = m.get('Steps')

        if m.get('TaskDigest') is not None:
            self.task_digest = m.get('TaskDigest')

        if m.get('TaskDuration') is not None:
            self.task_duration = m.get('TaskDuration')

        if m.get('TaskId') is not None:
            self.task_id = m.get('TaskId')

        if m.get('TaskResult') is not None:
            self.task_result = m.get('TaskResult')

        if m.get('UserPrompt') is not None:
            self.user_prompt = m.get('UserPrompt')

        return self

class DescribeAgentTaskResponseBodyTasksInputFiles(DaraModel):
    def __init__(
        self,
        bucket: str = None,
        download_url: str = None,
        name: str = None,
        object_key: str = None,
        source_type: str = None,
        type: str = None,
        uri: str = None,
    ):
        # The name of the OSS bucket. This field is not returned for device attachments.
        self.bucket = bucket
        # The freshly signed OSS GET download URL with an expiration time, issued by the control plane. This field is not returned for device attachments or when the signing process fails.
        self.download_url = download_url
        # The display name of the attachment. It is provided by the frontend or derived by the control plane from the last segment of the address.
        self.name = name
        # The key of the OSS object (the pure key after URL decoding). This field is not returned for device attachments.
        self.object_key = object_key
        # The source type of the attachment. Valid values: OSS, CLOUD_PHONE_LOCAL, and OSSFS_MOUNT.
        self.source_type = source_type
        # The ownership type of the attachment. Valid values: platform (attachments uploaded and managed by the platform, where DownloadUrl is issued by the system) and user (attachments provided by the caller, echoed as-is without DownloadUrl).
        self.type = type
        # The address of the attachment. For OSS destinations, it returns oss://bucket/objectKey. For CLOUD_PHONE_LOCAL or OSSFS_MOUNT destinations, it returns the absolute path on the device.
        self.uri = uri

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.bucket is not None:
            result['Bucket'] = self.bucket

        if self.download_url is not None:
            result['DownloadUrl'] = self.download_url

        if self.name is not None:
            result['Name'] = self.name

        if self.object_key is not None:
            result['ObjectKey'] = self.object_key

        if self.source_type is not None:
            result['SourceType'] = self.source_type

        if self.type is not None:
            result['Type'] = self.type

        if self.uri is not None:
            result['Uri'] = self.uri

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Bucket') is not None:
            self.bucket = m.get('Bucket')

        if m.get('DownloadUrl') is not None:
            self.download_url = m.get('DownloadUrl')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('ObjectKey') is not None:
            self.object_key = m.get('ObjectKey')

        if m.get('SourceType') is not None:
            self.source_type = m.get('SourceType')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        if m.get('Uri') is not None:
            self.uri = m.get('Uri')

        return self

class DescribeAgentTaskResponseBodyTasksArtifacts(DaraModel):
    def __init__(
        self,
        content_type: str = None,
        download_url: str = None,
        name: str = None,
        size: int = None,
        storage_type: str = None,
        updated_time: str = None,
        uri: str = None,
    ):
        # The MIME type.
        self.content_type = content_type
        # The OSS presigned download URL.
        self.download_url = download_url
        # The name of the file.
        self.name = name
        # The size of the file, in bytes.
        self.size = size
        # The destination type of the artifact. Valid values: OSS, CLOUD_PHONE_LOCAL, and OSSFS_MOUNT. This field helps the frontend distinguish downloadable OSS artifacts from local or ossfs artifacts that only return device paths. Supported only in version 2612W1.
        self.storage_type = storage_type
        # The time when the artifact was uploaded, in ISO 8601 format.
        self.updated_time = updated_time
        # The actual address of the artifact. For OSS destinations, it returns the full OSS URI (oss://bucket/key). For CLOUD_PHONE_LOCAL or OSSFS_MOUNT destinations, it returns the absolute file path on the device and does not return DownloadUrl. Supported only in version 2612W1.
        self.uri = uri

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.content_type is not None:
            result['ContentType'] = self.content_type

        if self.download_url is not None:
            result['DownloadUrl'] = self.download_url

        if self.name is not None:
            result['Name'] = self.name

        if self.size is not None:
            result['Size'] = self.size

        if self.storage_type is not None:
            result['StorageType'] = self.storage_type

        if self.updated_time is not None:
            result['UpdatedTime'] = self.updated_time

        if self.uri is not None:
            result['Uri'] = self.uri

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ContentType') is not None:
            self.content_type = m.get('ContentType')

        if m.get('DownloadUrl') is not None:
            self.download_url = m.get('DownloadUrl')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Size') is not None:
            self.size = m.get('Size')

        if m.get('StorageType') is not None:
            self.storage_type = m.get('StorageType')

        if m.get('UpdatedTime') is not None:
            self.updated_time = m.get('UpdatedTime')

        if m.get('Uri') is not None:
            self.uri = m.get('Uri')

        return self

