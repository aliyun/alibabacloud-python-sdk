# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Any, Dict

from alibabacloud_nis20211216 import models as main_models
from darabonba.model import DaraModel

class SendNapalStreamMessageResponseBody(DaraModel):
    def __init__(
        self,
        message: main_models.SendNapalStreamMessageResponseBodyMessage = None,
        request_id: str = None,
        task: main_models.SendNapalStreamMessageResponseBodyTask = None,
        task_artifact_update: main_models.SendNapalStreamMessageResponseBodyTaskArtifactUpdate = None,
        task_status_update: main_models.SendNapalStreamMessageResponseBodyTaskStatusUpdate = None,
    ):
        # This field is mutually exclusive with Task, TaskStatusUpdate, and TaskArtifactUpdate. When this field is returned, no task is created, and the stream closes after sending one Message. This field is currently not returned by this operation and is reserved for protocol compatibility.
        self.message = message
        # The request ID.
        self.request_id = request_id
        # The task information.
        self.task = task
        # The task artifact update object.
        self.task_artifact_update = task_artifact_update
        # The task status update object.
        self.task_status_update = task_status_update

    def validate(self):
        if self.message:
            self.message.validate()
        if self.task:
            self.task.validate()
        if self.task_artifact_update:
            self.task_artifact_update.validate()
        if self.task_status_update:
            self.task_status_update.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.message is not None:
            result['Message'] = self.message.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.task is not None:
            result['Task'] = self.task.to_map()

        if self.task_artifact_update is not None:
            result['TaskArtifactUpdate'] = self.task_artifact_update.to_map()

        if self.task_status_update is not None:
            result['TaskStatusUpdate'] = self.task_status_update.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Message') is not None:
            temp_model = main_models.SendNapalStreamMessageResponseBodyMessage()
            self.message = temp_model.from_map(m.get('Message'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Task') is not None:
            temp_model = main_models.SendNapalStreamMessageResponseBodyTask()
            self.task = temp_model.from_map(m.get('Task'))

        if m.get('TaskArtifactUpdate') is not None:
            temp_model = main_models.SendNapalStreamMessageResponseBodyTaskArtifactUpdate()
            self.task_artifact_update = temp_model.from_map(m.get('TaskArtifactUpdate'))

        if m.get('TaskStatusUpdate') is not None:
            temp_model = main_models.SendNapalStreamMessageResponseBodyTaskStatusUpdate()
            self.task_status_update = temp_model.from_map(m.get('TaskStatusUpdate'))

        return self

class SendNapalStreamMessageResponseBodyTaskStatusUpdate(DaraModel):
    def __init__(
        self,
        context_id: str = None,
        final: bool = None,
        metadata: main_models.SendNapalStreamMessageResponseBodyTaskStatusUpdateMetadata = None,
        status: main_models.SendNapalStreamMessageResponseBodyTaskStatusUpdateStatus = None,
        task_id: str = None,
    ):
        # The conversation context ID.
        self.context_id = context_id
        # Indicates whether this is a desired state event. A value of true indicates that the task has ended (completed or failed) and no more events will be pushed.
        self.final = final
        # The metadata object that contains step execution information.
        self.metadata = metadata
        # The task status object.
        self.status = status
        # The task ID.
        self.task_id = task_id

    def validate(self):
        if self.metadata:
            self.metadata.validate()
        if self.status:
            self.status.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.context_id is not None:
            result['ContextId'] = self.context_id

        if self.final is not None:
            result['Final'] = self.final

        if self.metadata is not None:
            result['Metadata'] = self.metadata.to_map()

        if self.status is not None:
            result['Status'] = self.status.to_map()

        if self.task_id is not None:
            result['TaskId'] = self.task_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ContextId') is not None:
            self.context_id = m.get('ContextId')

        if m.get('Final') is not None:
            self.final = m.get('Final')

        if m.get('Metadata') is not None:
            temp_model = main_models.SendNapalStreamMessageResponseBodyTaskStatusUpdateMetadata()
            self.metadata = temp_model.from_map(m.get('Metadata'))

        if m.get('Status') is not None:
            temp_model = main_models.SendNapalStreamMessageResponseBodyTaskStatusUpdateStatus()
            self.status = temp_model.from_map(m.get('Status'))

        if m.get('TaskId') is not None:
            self.task_id = m.get('TaskId')

        return self

class SendNapalStreamMessageResponseBodyTaskStatusUpdateStatus(DaraModel):
    def __init__(
        self,
        message: main_models.SendNapalStreamMessageResponseBodyTaskStatusUpdateStatusMessage = None,
        state: str = None,
        timestamp: str = None,
    ):
        # The message body object.
        self.message = message
        # The task status. Valid values: TASK_STATE_WORKING (running), TASK_STATE_COMPLETED (completed), TASK_STATE_FAILED (failed), TASK_STATE_CANCELED (canceled).
        self.state = state
        # The status timestamp in ISO 8601 format.
        self.timestamp = timestamp

    def validate(self):
        if self.message:
            self.message.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.message is not None:
            result['Message'] = self.message.to_map()

        if self.state is not None:
            result['State'] = self.state

        if self.timestamp is not None:
            result['Timestamp'] = self.timestamp

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Message') is not None:
            temp_model = main_models.SendNapalStreamMessageResponseBodyTaskStatusUpdateStatusMessage()
            self.message = temp_model.from_map(m.get('Message'))

        if m.get('State') is not None:
            self.state = m.get('State')

        if m.get('Timestamp') is not None:
            self.timestamp = m.get('Timestamp')

        return self

class SendNapalStreamMessageResponseBodyTaskStatusUpdateStatusMessage(DaraModel):
    def __init__(
        self,
        message_id: str = None,
        parts: List[main_models.SendNapalStreamMessageResponseBodyTaskStatusUpdateStatusMessageParts] = None,
        role: str = None,
    ):
        # The message ID.
        self.message_id = message_id
        # The list of message content parts.
        self.parts = parts
        # The message role.
        self.role = role

    def validate(self):
        if self.parts:
            for v1 in self.parts:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.message_id is not None:
            result['MessageId'] = self.message_id

        result['Parts'] = []
        if self.parts is not None:
            for k1 in self.parts:
                result['Parts'].append(k1.to_map() if k1 else None)

        if self.role is not None:
            result['Role'] = self.role

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('MessageId') is not None:
            self.message_id = m.get('MessageId')

        self.parts = []
        if m.get('Parts') is not None:
            for k1 in m.get('Parts'):
                temp_model = main_models.SendNapalStreamMessageResponseBodyTaskStatusUpdateStatusMessageParts()
                self.parts.append(temp_model.from_map(k1))

        if m.get('Role') is not None:
            self.role = m.get('Role')

        return self

class SendNapalStreamMessageResponseBodyTaskStatusUpdateStatusMessageParts(DaraModel):
    def __init__(
        self,
        data: Any = None,
        filename: str = None,
        media_type: str = None,
        raw: str = None,
        text: str = None,
        url: str = None,
    ):
        # Reserved field. This parameter is not returned by the current operation.
        self.data = data
        # Reserved field. This parameter is not returned by the current operation.
        self.filename = filename
        # Reserved field. This parameter is not returned by the current operation.
        self.media_type = media_type
        # Reserved field. This parameter is not returned by the current operation.
        self.raw = raw
        # The text content.
        self.text = text
        # Reserved field. This parameter is not returned by the current operation.
        self.url = url

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data is not None:
            result['Data'] = self.data

        if self.filename is not None:
            result['Filename'] = self.filename

        if self.media_type is not None:
            result['MediaType'] = self.media_type

        if self.raw is not None:
            result['Raw'] = self.raw

        if self.text is not None:
            result['Text'] = self.text

        if self.url is not None:
            result['Url'] = self.url

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Data') is not None:
            self.data = m.get('Data')

        if m.get('Filename') is not None:
            self.filename = m.get('Filename')

        if m.get('MediaType') is not None:
            self.media_type = m.get('MediaType')

        if m.get('Raw') is not None:
            self.raw = m.get('Raw')

        if m.get('Text') is not None:
            self.text = m.get('Text')

        if m.get('Url') is not None:
            self.url = m.get('Url')

        return self

class SendNapalStreamMessageResponseBodyTaskStatusUpdateMetadata(DaraModel):
    def __init__(
        self,
        step: main_models.SendNapalStreamMessageResponseBodyTaskStatusUpdateMetadataStep = None,
    ):
        # The step execution information.
        self.step = step

    def validate(self):
        if self.step:
            self.step.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.step is not None:
            result['Step'] = self.step.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Step') is not None:
            temp_model = main_models.SendNapalStreamMessageResponseBodyTaskStatusUpdateMetadataStep()
            self.step = temp_model.from_map(m.get('Step'))

        return self

class SendNapalStreamMessageResponseBodyTaskStatusUpdateMetadataStep(DaraModel):
    def __init__(
        self,
        cost_time: int = None,
        id: str = None,
        is_error: bool = None,
        name: str = None,
        params: Any = None,
        result: Any = None,
        retry_count: int = None,
        ui_content: str = None,
    ):
        # The execution duration of the step. Unit: milliseconds (ms).
        self.cost_time = cost_time
        # The unique identifier of the step.
        self.id = id
        # Indicates whether the step encountered an error during execution.
        self.is_error = is_error
        # The step name.
        self.name = name
        # The input parameters of the step.
        self.params = params
        # The execution result of the step.
        self.result = result
        # The number of retries.
        self.retry_count = retry_count
        # The frontend display content.
        self.ui_content = ui_content

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cost_time is not None:
            result['CostTime'] = self.cost_time

        if self.id is not None:
            result['Id'] = self.id

        if self.is_error is not None:
            result['IsError'] = self.is_error

        if self.name is not None:
            result['Name'] = self.name

        if self.params is not None:
            result['Params'] = self.params

        if self.result is not None:
            result['Result'] = self.result

        if self.retry_count is not None:
            result['RetryCount'] = self.retry_count

        if self.ui_content is not None:
            result['UiContent'] = self.ui_content

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CostTime') is not None:
            self.cost_time = m.get('CostTime')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('IsError') is not None:
            self.is_error = m.get('IsError')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Params') is not None:
            self.params = m.get('Params')

        if m.get('Result') is not None:
            self.result = m.get('Result')

        if m.get('RetryCount') is not None:
            self.retry_count = m.get('RetryCount')

        if m.get('UiContent') is not None:
            self.ui_content = m.get('UiContent')

        return self

class SendNapalStreamMessageResponseBodyTaskArtifactUpdate(DaraModel):
    def __init__(
        self,
        append: bool = None,
        artifact: main_models.SendNapalStreamMessageResponseBodyTaskArtifactUpdateArtifact = None,
        context_id: str = None,
        last_chunk: bool = None,
        task_id: str = None,
    ):
        # Specifies whether the content is appended. A value of `true` indicates that the Text in this update is appended to the end of the existing report content. A value of `false` indicates that the existing content is overwritten.
        self.append = append
        # The artifact object.
        self.artifact = artifact
        # The conversation context ID.
        self.context_id = context_id
        # Indicates whether this is the last chunk. A value of `true` indicates that the report content has been fully pushed and no more events will follow.
        self.last_chunk = last_chunk
        # The task ID.
        self.task_id = task_id

    def validate(self):
        if self.artifact:
            self.artifact.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.append is not None:
            result['Append'] = self.append

        if self.artifact is not None:
            result['Artifact'] = self.artifact.to_map()

        if self.context_id is not None:
            result['ContextId'] = self.context_id

        if self.last_chunk is not None:
            result['LastChunk'] = self.last_chunk

        if self.task_id is not None:
            result['TaskId'] = self.task_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Append') is not None:
            self.append = m.get('Append')

        if m.get('Artifact') is not None:
            temp_model = main_models.SendNapalStreamMessageResponseBodyTaskArtifactUpdateArtifact()
            self.artifact = temp_model.from_map(m.get('Artifact'))

        if m.get('ContextId') is not None:
            self.context_id = m.get('ContextId')

        if m.get('LastChunk') is not None:
            self.last_chunk = m.get('LastChunk')

        if m.get('TaskId') is not None:
            self.task_id = m.get('TaskId')

        return self

class SendNapalStreamMessageResponseBodyTaskArtifactUpdateArtifact(DaraModel):
    def __init__(
        self,
        artifact_id: str = None,
        description: str = None,
        extensions: List[str] = None,
        metadata: Dict[str, Any] = None,
        name: str = None,
        parts: List[main_models.SendNapalStreamMessageResponseBodyTaskArtifactUpdateArtifactParts] = None,
    ):
        # The unique identifier of the artifact.
        self.artifact_id = artifact_id
        # The description of the artifact.
        self.description = description
        # Reserved field. This parameter is not returned by the current operation.
        self.extensions = extensions
        # Reserved field. This parameter is not returned by the current operation.
        self.metadata = metadata
        # The name of the artifact.
        self.name = name
        # The list of content parts.
        self.parts = parts

    def validate(self):
        if self.parts:
            for v1 in self.parts:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.artifact_id is not None:
            result['ArtifactId'] = self.artifact_id

        if self.description is not None:
            result['Description'] = self.description

        if self.extensions is not None:
            result['Extensions'] = self.extensions

        if self.metadata is not None:
            result['Metadata'] = self.metadata

        if self.name is not None:
            result['Name'] = self.name

        result['Parts'] = []
        if self.parts is not None:
            for k1 in self.parts:
                result['Parts'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ArtifactId') is not None:
            self.artifact_id = m.get('ArtifactId')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('Extensions') is not None:
            self.extensions = m.get('Extensions')

        if m.get('Metadata') is not None:
            self.metadata = m.get('Metadata')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        self.parts = []
        if m.get('Parts') is not None:
            for k1 in m.get('Parts'):
                temp_model = main_models.SendNapalStreamMessageResponseBodyTaskArtifactUpdateArtifactParts()
                self.parts.append(temp_model.from_map(k1))

        return self

class SendNapalStreamMessageResponseBodyTaskArtifactUpdateArtifactParts(DaraModel):
    def __init__(
        self,
        data: Any = None,
        filename: str = None,
        media_type: str = None,
        metadata: main_models.SendNapalStreamMessageResponseBodyTaskArtifactUpdateArtifactPartsMetadata = None,
        raw: str = None,
        text: str = None,
        url: str = None,
    ):
        # Reserved field. This parameter is not returned by the current operation.
        self.data = data
        # Reserved field. This parameter is not returned by the current operation.
        self.filename = filename
        # Reserved field. This parameter is not returned by the current operation.
        self.media_type = media_type
        # Metadata
        self.metadata = metadata
        # Reserved field. This parameter is not returned by the current operation.
        self.raw = raw
        # The report text fragment.
        self.text = text
        # Reserved field. This parameter is not returned by the current operation.
        self.url = url

    def validate(self):
        if self.metadata:
            self.metadata.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data is not None:
            result['Data'] = self.data

        if self.filename is not None:
            result['Filename'] = self.filename

        if self.media_type is not None:
            result['MediaType'] = self.media_type

        if self.metadata is not None:
            result['Metadata'] = self.metadata.to_map()

        if self.raw is not None:
            result['Raw'] = self.raw

        if self.text is not None:
            result['Text'] = self.text

        if self.url is not None:
            result['Url'] = self.url

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Data') is not None:
            self.data = m.get('Data')

        if m.get('Filename') is not None:
            self.filename = m.get('Filename')

        if m.get('MediaType') is not None:
            self.media_type = m.get('MediaType')

        if m.get('Metadata') is not None:
            temp_model = main_models.SendNapalStreamMessageResponseBodyTaskArtifactUpdateArtifactPartsMetadata()
            self.metadata = temp_model.from_map(m.get('Metadata'))

        if m.get('Raw') is not None:
            self.raw = m.get('Raw')

        if m.get('Text') is not None:
            self.text = m.get('Text')

        if m.get('Url') is not None:
            self.url = m.get('Url')

        return self

class SendNapalStreamMessageResponseBodyTaskArtifactUpdateArtifactPartsMetadata(DaraModel):
    def __init__(
        self,
        thought: bool = None,
    ):
        # Indicates whether the content is a thinking process.
        self.thought = thought

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.thought is not None:
            result['Thought'] = self.thought

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Thought') is not None:
            self.thought = m.get('Thought')

        return self

class SendNapalStreamMessageResponseBodyTask(DaraModel):
    def __init__(
        self,
        artifacts: List[main_models.SendNapalStreamMessageResponseBodyTaskArtifacts] = None,
        context_id: str = None,
        history: List[main_models.SendNapalStreamMessageResponseBodyTaskHistory] = None,
        id: str = None,
        metadata: Dict[str, Any] = None,
        status: main_models.SendNapalStreamMessageResponseBodyTaskStatus = None,
    ):
        # The list of task artifacts.
        self.artifacts = artifacts
        # The conversation context ID. This ID is used to maintain context continuity across multi-turn conversations.
        self.context_id = context_id
        # The list of historical messages.
        self.history = history
        # The task ID.
        self.id = id
        # The extended metadata used to pass additional context information.
        self.metadata = metadata
        # The task status object.
        self.status = status

    def validate(self):
        if self.artifacts:
            for v1 in self.artifacts:
                 if v1:
                    v1.validate()
        if self.history:
            for v1 in self.history:
                 if v1:
                    v1.validate()
        if self.status:
            self.status.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Artifacts'] = []
        if self.artifacts is not None:
            for k1 in self.artifacts:
                result['Artifacts'].append(k1.to_map() if k1 else None)

        if self.context_id is not None:
            result['ContextId'] = self.context_id

        result['History'] = []
        if self.history is not None:
            for k1 in self.history:
                result['History'].append(k1.to_map() if k1 else None)

        if self.id is not None:
            result['Id'] = self.id

        if self.metadata is not None:
            result['Metadata'] = self.metadata

        if self.status is not None:
            result['Status'] = self.status.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.artifacts = []
        if m.get('Artifacts') is not None:
            for k1 in m.get('Artifacts'):
                temp_model = main_models.SendNapalStreamMessageResponseBodyTaskArtifacts()
                self.artifacts.append(temp_model.from_map(k1))

        if m.get('ContextId') is not None:
            self.context_id = m.get('ContextId')

        self.history = []
        if m.get('History') is not None:
            for k1 in m.get('History'):
                temp_model = main_models.SendNapalStreamMessageResponseBodyTaskHistory()
                self.history.append(temp_model.from_map(k1))

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('Metadata') is not None:
            self.metadata = m.get('Metadata')

        if m.get('Status') is not None:
            temp_model = main_models.SendNapalStreamMessageResponseBodyTaskStatus()
            self.status = temp_model.from_map(m.get('Status'))

        return self

class SendNapalStreamMessageResponseBodyTaskStatus(DaraModel):
    def __init__(
        self,
        message: main_models.SendNapalStreamMessageResponseBodyTaskStatusMessage = None,
        state: str = None,
        timestamp: str = None,
    ):
        # The message object defined by the A2A protocol. It contains the sender role, one or more content parts, and optional session and task context. When returned as a top-level field, it indicates a direct reply from the agent and is mutually exclusive with Task, TaskStatusUpdate, and TaskArtifactUpdate. The stream closes immediately after this field is returned. When returned as Status.Message, it represents a descriptive message associated with the task status. This operation currently does not return a top-level Message. This field is reserved for protocol compatibility only.
        self.message = message
        # The task status. Valid values:
        # - TASK_STATE_SUBMITTED: The task is submitted.
        # - TASK_STATE_WORKING: The task is being executed.
        # - TASK_STATE_COMPLETED: The task is completed.
        # - TASK_STATE_FAILED: The task has failed.
        self.state = state
        # The status timestamp in ISO 8601 format.
        self.timestamp = timestamp

    def validate(self):
        if self.message:
            self.message.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.message is not None:
            result['Message'] = self.message.to_map()

        if self.state is not None:
            result['State'] = self.state

        if self.timestamp is not None:
            result['Timestamp'] = self.timestamp

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Message') is not None:
            temp_model = main_models.SendNapalStreamMessageResponseBodyTaskStatusMessage()
            self.message = temp_model.from_map(m.get('Message'))

        if m.get('State') is not None:
            self.state = m.get('State')

        if m.get('Timestamp') is not None:
            self.timestamp = m.get('Timestamp')

        return self

class SendNapalStreamMessageResponseBodyTaskStatusMessage(DaraModel):
    def __init__(
        self,
        message_id: str = None,
        parts: List[main_models.SendNapalStreamMessageResponseBodyTaskStatusMessageParts] = None,
        role: str = None,
    ):
        # The message ID.
        self.message_id = message_id
        # The list of message content parts.
        self.parts = parts
        # The message role.
        self.role = role

    def validate(self):
        if self.parts:
            for v1 in self.parts:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.message_id is not None:
            result['MessageId'] = self.message_id

        result['Parts'] = []
        if self.parts is not None:
            for k1 in self.parts:
                result['Parts'].append(k1.to_map() if k1 else None)

        if self.role is not None:
            result['Role'] = self.role

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('MessageId') is not None:
            self.message_id = m.get('MessageId')

        self.parts = []
        if m.get('Parts') is not None:
            for k1 in m.get('Parts'):
                temp_model = main_models.SendNapalStreamMessageResponseBodyTaskStatusMessageParts()
                self.parts.append(temp_model.from_map(k1))

        if m.get('Role') is not None:
            self.role = m.get('Role')

        return self

class SendNapalStreamMessageResponseBodyTaskStatusMessageParts(DaraModel):
    def __init__(
        self,
        data: Any = None,
        filename: str = None,
        media_type: str = None,
        raw: str = None,
        text: str = None,
        url: str = None,
    ):
        # Reserved field. This parameter is not returned by the current operation.
        self.data = data
        # Reserved field. This parameter is not returned by the current operation.
        self.filename = filename
        # Reserved field. This parameter is not returned by the current operation.
        self.media_type = media_type
        # Reserved field. This parameter is not returned by the current operation.
        self.raw = raw
        # The text content. The natural language instruction entered by the user, such as a diagnostic request or question consultation.
        self.text = text
        # Reserved field. This parameter is not returned by the current operation.
        self.url = url

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data is not None:
            result['Data'] = self.data

        if self.filename is not None:
            result['Filename'] = self.filename

        if self.media_type is not None:
            result['MediaType'] = self.media_type

        if self.raw is not None:
            result['Raw'] = self.raw

        if self.text is not None:
            result['Text'] = self.text

        if self.url is not None:
            result['Url'] = self.url

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Data') is not None:
            self.data = m.get('Data')

        if m.get('Filename') is not None:
            self.filename = m.get('Filename')

        if m.get('MediaType') is not None:
            self.media_type = m.get('MediaType')

        if m.get('Raw') is not None:
            self.raw = m.get('Raw')

        if m.get('Text') is not None:
            self.text = m.get('Text')

        if m.get('Url') is not None:
            self.url = m.get('Url')

        return self

class SendNapalStreamMessageResponseBodyTaskHistory(DaraModel):
    def __init__(
        self,
        context_id: str = None,
        extensions: List[str] = None,
        message_id: str = None,
        metadata: Dict[str, Any] = None,
        parts: List[main_models.SendNapalStreamMessageResponseBodyTaskHistoryParts] = None,
        reference_task_ids: List[str] = None,
        role: str = None,
        task_id: str = None,
    ):
        # The conversation context ID.
        self.context_id = context_id
        # Reserved field. This parameter is not returned by the current operation.
        self.extensions = extensions
        # The message ID.
        self.message_id = message_id
        # Reserved field. This parameter is not returned by the current operation.
        self.metadata = metadata
        # The list of message content parts.
        self.parts = parts
        # Reserved field. This parameter is not returned by the current operation.
        self.reference_task_ids = reference_task_ids
        # The message role.
        self.role = role
        # The task ID.
        self.task_id = task_id

    def validate(self):
        if self.parts:
            for v1 in self.parts:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.context_id is not None:
            result['ContextId'] = self.context_id

        if self.extensions is not None:
            result['Extensions'] = self.extensions

        if self.message_id is not None:
            result['MessageId'] = self.message_id

        if self.metadata is not None:
            result['Metadata'] = self.metadata

        result['Parts'] = []
        if self.parts is not None:
            for k1 in self.parts:
                result['Parts'].append(k1.to_map() if k1 else None)

        if self.reference_task_ids is not None:
            result['ReferenceTaskIds'] = self.reference_task_ids

        if self.role is not None:
            result['Role'] = self.role

        if self.task_id is not None:
            result['TaskId'] = self.task_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ContextId') is not None:
            self.context_id = m.get('ContextId')

        if m.get('Extensions') is not None:
            self.extensions = m.get('Extensions')

        if m.get('MessageId') is not None:
            self.message_id = m.get('MessageId')

        if m.get('Metadata') is not None:
            self.metadata = m.get('Metadata')

        self.parts = []
        if m.get('Parts') is not None:
            for k1 in m.get('Parts'):
                temp_model = main_models.SendNapalStreamMessageResponseBodyTaskHistoryParts()
                self.parts.append(temp_model.from_map(k1))

        if m.get('ReferenceTaskIds') is not None:
            self.reference_task_ids = m.get('ReferenceTaskIds')

        if m.get('Role') is not None:
            self.role = m.get('Role')

        if m.get('TaskId') is not None:
            self.task_id = m.get('TaskId')

        return self

class SendNapalStreamMessageResponseBodyTaskHistoryParts(DaraModel):
    def __init__(
        self,
        data: Any = None,
        filename: str = None,
        media_type: str = None,
        raw: str = None,
        text: str = None,
        url: str = None,
    ):
        # Reserved field. This parameter is not returned by the current operation.
        self.data = data
        # Reserved field. This parameter is not returned by the current operation.
        self.filename = filename
        # Reserved field. This parameter is not returned by the current operation.
        self.media_type = media_type
        # Reserved field. This parameter is not returned by the current operation.
        self.raw = raw
        # The text content.
        self.text = text
        # Reserved field. This parameter is not returned by the current operation.
        self.url = url

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data is not None:
            result['Data'] = self.data

        if self.filename is not None:
            result['Filename'] = self.filename

        if self.media_type is not None:
            result['MediaType'] = self.media_type

        if self.raw is not None:
            result['Raw'] = self.raw

        if self.text is not None:
            result['Text'] = self.text

        if self.url is not None:
            result['Url'] = self.url

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Data') is not None:
            self.data = m.get('Data')

        if m.get('Filename') is not None:
            self.filename = m.get('Filename')

        if m.get('MediaType') is not None:
            self.media_type = m.get('MediaType')

        if m.get('Raw') is not None:
            self.raw = m.get('Raw')

        if m.get('Text') is not None:
            self.text = m.get('Text')

        if m.get('Url') is not None:
            self.url = m.get('Url')

        return self

class SendNapalStreamMessageResponseBodyTaskArtifacts(DaraModel):
    def __init__(
        self,
        artifact_id: str = None,
        description: str = None,
        extensions: List[str] = None,
        metadata: Dict[str, Any] = None,
        name: str = None,
        parts: List[main_models.SendNapalStreamMessageResponseBodyTaskArtifactsParts] = None,
    ):
        # The unique identifier of the artifact.
        self.artifact_id = artifact_id
        # The description of the artifact.
        self.description = description
        # Reserved field. This parameter is not returned by the current operation.
        self.extensions = extensions
        # Reserved field. This parameter is not returned by the current operation.
        self.metadata = metadata
        # The name of the artifact.
        self.name = name
        # The list of content parts.
        self.parts = parts

    def validate(self):
        if self.parts:
            for v1 in self.parts:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.artifact_id is not None:
            result['ArtifactId'] = self.artifact_id

        if self.description is not None:
            result['Description'] = self.description

        if self.extensions is not None:
            result['Extensions'] = self.extensions

        if self.metadata is not None:
            result['Metadata'] = self.metadata

        if self.name is not None:
            result['Name'] = self.name

        result['Parts'] = []
        if self.parts is not None:
            for k1 in self.parts:
                result['Parts'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ArtifactId') is not None:
            self.artifact_id = m.get('ArtifactId')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('Extensions') is not None:
            self.extensions = m.get('Extensions')

        if m.get('Metadata') is not None:
            self.metadata = m.get('Metadata')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        self.parts = []
        if m.get('Parts') is not None:
            for k1 in m.get('Parts'):
                temp_model = main_models.SendNapalStreamMessageResponseBodyTaskArtifactsParts()
                self.parts.append(temp_model.from_map(k1))

        return self

class SendNapalStreamMessageResponseBodyTaskArtifactsParts(DaraModel):
    def __init__(
        self,
        data: Any = None,
        filename: str = None,
        media_type: str = None,
        raw: str = None,
        text: str = None,
        url: str = None,
    ):
        # Reserved field. This parameter is not returned by the current operation.
        self.data = data
        # Reserved field. This parameter is not returned by the current operation.
        self.filename = filename
        # Reserved field. This parameter is not returned by the current operation.
        self.media_type = media_type
        # Reserved field. This parameter is not returned by the current operation.
        self.raw = raw
        # The report text fragment.
        self.text = text
        # Reserved field. This parameter is not returned by the current operation.
        self.url = url

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data is not None:
            result['Data'] = self.data

        if self.filename is not None:
            result['Filename'] = self.filename

        if self.media_type is not None:
            result['MediaType'] = self.media_type

        if self.raw is not None:
            result['Raw'] = self.raw

        if self.text is not None:
            result['Text'] = self.text

        if self.url is not None:
            result['Url'] = self.url

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Data') is not None:
            self.data = m.get('Data')

        if m.get('Filename') is not None:
            self.filename = m.get('Filename')

        if m.get('MediaType') is not None:
            self.media_type = m.get('MediaType')

        if m.get('Raw') is not None:
            self.raw = m.get('Raw')

        if m.get('Text') is not None:
            self.text = m.get('Text')

        if m.get('Url') is not None:
            self.url = m.get('Url')

        return self

class SendNapalStreamMessageResponseBodyMessage(DaraModel):
    def __init__(
        self,
        context_id: str = None,
        extensions: List[str] = None,
        message_id: str = None,
        metadata: Dict[str, Any] = None,
        parts: List[main_models.SendNapalStreamMessageResponseBodyMessageParts] = None,
        reference_task_ids: List[str] = None,
        role: str = None,
        task_id: str = None,
    ):
        # The conversation context ID.
        self.context_id = context_id
        # Reserved field. This parameter is not returned by the current operation.
        self.extensions = extensions
        # The message ID.
        self.message_id = message_id
        # Reserved field. This parameter is not returned by the current operation.
        self.metadata = metadata
        # The list of message content parts.
        self.parts = parts
        # Reserved field. This parameter is not returned by the current operation.
        self.reference_task_ids = reference_task_ids
        # The message role.
        self.role = role
        # Reserved field. A directly returned Message does not create a task, so this field is empty. This operation currently does not return a top-level Message.
        self.task_id = task_id

    def validate(self):
        if self.parts:
            for v1 in self.parts:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.context_id is not None:
            result['ContextId'] = self.context_id

        if self.extensions is not None:
            result['Extensions'] = self.extensions

        if self.message_id is not None:
            result['MessageId'] = self.message_id

        if self.metadata is not None:
            result['Metadata'] = self.metadata

        result['Parts'] = []
        if self.parts is not None:
            for k1 in self.parts:
                result['Parts'].append(k1.to_map() if k1 else None)

        if self.reference_task_ids is not None:
            result['ReferenceTaskIds'] = self.reference_task_ids

        if self.role is not None:
            result['Role'] = self.role

        if self.task_id is not None:
            result['TaskId'] = self.task_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ContextId') is not None:
            self.context_id = m.get('ContextId')

        if m.get('Extensions') is not None:
            self.extensions = m.get('Extensions')

        if m.get('MessageId') is not None:
            self.message_id = m.get('MessageId')

        if m.get('Metadata') is not None:
            self.metadata = m.get('Metadata')

        self.parts = []
        if m.get('Parts') is not None:
            for k1 in m.get('Parts'):
                temp_model = main_models.SendNapalStreamMessageResponseBodyMessageParts()
                self.parts.append(temp_model.from_map(k1))

        if m.get('ReferenceTaskIds') is not None:
            self.reference_task_ids = m.get('ReferenceTaskIds')

        if m.get('Role') is not None:
            self.role = m.get('Role')

        if m.get('TaskId') is not None:
            self.task_id = m.get('TaskId')

        return self

class SendNapalStreamMessageResponseBodyMessageParts(DaraModel):
    def __init__(
        self,
        data: Any = None,
        filename: str = None,
        media_type: str = None,
        raw: str = None,
        text: str = None,
        url: str = None,
    ):
        # Reserved field. This parameter is not returned by the current operation.
        self.data = data
        # Reserved field. This parameter is not returned by the current operation.
        self.filename = filename
        # Reserved field. This parameter is not returned by the current operation.
        self.media_type = media_type
        # Reserved field. This parameter is not returned by the current operation.
        self.raw = raw
        # The text content.
        self.text = text
        # Reserved field. This parameter is not returned by the current operation.
        self.url = url

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data is not None:
            result['Data'] = self.data

        if self.filename is not None:
            result['Filename'] = self.filename

        if self.media_type is not None:
            result['MediaType'] = self.media_type

        if self.raw is not None:
            result['Raw'] = self.raw

        if self.text is not None:
            result['Text'] = self.text

        if self.url is not None:
            result['Url'] = self.url

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Data') is not None:
            self.data = m.get('Data')

        if m.get('Filename') is not None:
            self.filename = m.get('Filename')

        if m.get('MediaType') is not None:
            self.media_type = m.get('MediaType')

        if m.get('Raw') is not None:
            self.raw = m.get('Raw')

        if m.get('Text') is not None:
            self.text = m.get('Text')

        if m.get('Url') is not None:
            self.url = m.get('Url')

        return self

