# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Any, Dict

from alibabacloud_rdsai20250507 import models as main_models
from darabonba.model import DaraModel

class GetMessagesResponseBody(DaraModel):
    def __init__(
        self,
        data: List[main_models.GetMessagesResponseBodyData] = None,
        has_more: bool = None,
        limit: int = None,
        request_id: str = None,
    ):
        # The query results.
        self.data = data
        # Indicates whether there is a next page.
        self.has_more = has_more
        # The maximum number of query results.
        self.limit = limit
        # The request ID.
        self.request_id = request_id

    def validate(self):
        if self.data:
            for v1 in self.data:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Data'] = []
        if self.data is not None:
            for k1 in self.data:
                result['Data'].append(k1.to_map() if k1 else None)

        if self.has_more is not None:
            result['HasMore'] = self.has_more

        if self.limit is not None:
            result['Limit'] = self.limit

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.data = []
        if m.get('Data') is not None:
            for k1 in m.get('Data'):
                temp_model = main_models.GetMessagesResponseBodyData()
                self.data.append(temp_model.from_map(k1))

        if m.get('HasMore') is not None:
            self.has_more = m.get('HasMore')

        if m.get('Limit') is not None:
            self.limit = m.get('Limit')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class GetMessagesResponseBodyData(DaraModel):
    def __init__(
        self,
        answer: str = None,
        conversation_id: str = None,
        created_at: str = None,
        events: List[main_models.GetMessagesResponseBodyDataEvents] = None,
        feedback: str = None,
        generation_finished_at: str = None,
        generation_started_at: str = None,
        generation_status: str = None,
        id: str = None,
        last_sent_entry_id: str = None,
        message_files: List[main_models.GetMessagesResponseBodyDataMessageFiles] = None,
        query: str = None,
        retriever_resources: List[Any] = None,
        stream_key: str = None,
    ):
        # The reply.
        self.answer = answer
        # The conversation ID.
        self.conversation_id = conversation_id
        # The time when the message was created. The value is a UNIX timestamp in seconds.
        self.created_at = created_at
        # The list of events.
        self.events = events
        # The feedback.
        self.feedback = feedback
        # The time when the message generation was completed. The value is a UNIX timestamp in seconds. This field is empty if the generation is not complete.
        self.generation_finished_at = generation_finished_at
        # The time when the message started to be generated. The value is a UNIX timestamp in seconds.
        self.generation_started_at = generation_started_at
        # The message generation status. For example, completed indicates that the generation is complete.
        self.generation_status = generation_status
        # The message ID.
        self.id = id
        # The ID of the last sent streaming event. You can use this ID to identify the output progress.
        self.last_sent_entry_id = last_sent_entry_id
        # The list of attachments associated with this message.
        self.message_files = message_files
        # The query statement.
        self.query = query
        # The retrieved resources.
        self.retriever_resources = retriever_resources
        # The streaming output ID used during message generation. This field can be empty.
        self.stream_key = stream_key

    def validate(self):
        if self.events:
            for v1 in self.events:
                 if v1:
                    v1.validate()
        if self.message_files:
            for v1 in self.message_files:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.answer is not None:
            result['Answer'] = self.answer

        if self.conversation_id is not None:
            result['ConversationId'] = self.conversation_id

        if self.created_at is not None:
            result['CreatedAt'] = self.created_at

        result['Events'] = []
        if self.events is not None:
            for k1 in self.events:
                result['Events'].append(k1.to_map() if k1 else None)

        if self.feedback is not None:
            result['Feedback'] = self.feedback

        if self.generation_finished_at is not None:
            result['GenerationFinishedAt'] = self.generation_finished_at

        if self.generation_started_at is not None:
            result['GenerationStartedAt'] = self.generation_started_at

        if self.generation_status is not None:
            result['GenerationStatus'] = self.generation_status

        if self.id is not None:
            result['Id'] = self.id

        if self.last_sent_entry_id is not None:
            result['LastSentEntryId'] = self.last_sent_entry_id

        result['MessageFiles'] = []
        if self.message_files is not None:
            for k1 in self.message_files:
                result['MessageFiles'].append(k1.to_map() if k1 else None)

        if self.query is not None:
            result['Query'] = self.query

        if self.retriever_resources is not None:
            result['RetrieverResources'] = self.retriever_resources

        if self.stream_key is not None:
            result['StreamKey'] = self.stream_key

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Answer') is not None:
            self.answer = m.get('Answer')

        if m.get('ConversationId') is not None:
            self.conversation_id = m.get('ConversationId')

        if m.get('CreatedAt') is not None:
            self.created_at = m.get('CreatedAt')

        self.events = []
        if m.get('Events') is not None:
            for k1 in m.get('Events'):
                temp_model = main_models.GetMessagesResponseBodyDataEvents()
                self.events.append(temp_model.from_map(k1))

        if m.get('Feedback') is not None:
            self.feedback = m.get('Feedback')

        if m.get('GenerationFinishedAt') is not None:
            self.generation_finished_at = m.get('GenerationFinishedAt')

        if m.get('GenerationStartedAt') is not None:
            self.generation_started_at = m.get('GenerationStartedAt')

        if m.get('GenerationStatus') is not None:
            self.generation_status = m.get('GenerationStatus')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('LastSentEntryId') is not None:
            self.last_sent_entry_id = m.get('LastSentEntryId')

        self.message_files = []
        if m.get('MessageFiles') is not None:
            for k1 in m.get('MessageFiles'):
                temp_model = main_models.GetMessagesResponseBodyDataMessageFiles()
                self.message_files.append(temp_model.from_map(k1))

        if m.get('Query') is not None:
            self.query = m.get('Query')

        if m.get('RetrieverResources') is not None:
            self.retriever_resources = m.get('RetrieverResources')

        if m.get('StreamKey') is not None:
            self.stream_key = m.get('StreamKey')

        return self

class GetMessagesResponseBodyDataMessageFiles(DaraModel):
    def __init__(
        self,
        id: str = None,
        preview_url: str = None,
        type: str = None,
        upload_file_id: str = None,
    ):
        # The ID of the message attachment record.
        self.id = id
        # The link used to preview the attachment.
        self.preview_url = preview_url
        # The attachment type. For example, image indicates an image.
        self.type = type
        # The uploaded file ID.
        self.upload_file_id = upload_file_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.id is not None:
            result['Id'] = self.id

        if self.preview_url is not None:
            result['PreviewUrl'] = self.preview_url

        if self.type is not None:
            result['Type'] = self.type

        if self.upload_file_id is not None:
            result['UploadFileId'] = self.upload_file_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('PreviewUrl') is not None:
            self.preview_url = m.get('PreviewUrl')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        if m.get('UploadFileId') is not None:
            self.upload_file_id = m.get('UploadFileId')

        return self

class GetMessagesResponseBodyDataEvents(DaraModel):
    def __init__(
        self,
        approval_status: str = None,
        call_id: str = None,
        conversation_id: str = None,
        description: str = None,
        message_id: str = None,
        round_id: str = None,
        tool_arguments: Dict[str, Any] = None,
        tool_name: str = None,
        answer: str = None,
        event: str = None,
    ):
        # The tool invocation approval status.
        self.approval_status = approval_status
        # The tool invocation ID.
        self.call_id = call_id
        # The conversation ID.
        self.conversation_id = conversation_id
        # The tool invocation description.
        self.description = description
        # The message ID.
        self.message_id = message_id
        # The tool approval round ID.
        self.round_id = round_id
        # The tool invocation parameters.
        self.tool_arguments = tool_arguments
        # The tool name.
        self.tool_name = tool_name
        # The content carried by the event. The content varies based on the event type.
        self.answer = answer
        # The event type. For example, thinking indicates a thinking event.
        self.event = event

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.approval_status is not None:
            result['ApprovalStatus'] = self.approval_status

        if self.call_id is not None:
            result['CallId'] = self.call_id

        if self.conversation_id is not None:
            result['ConversationId'] = self.conversation_id

        if self.description is not None:
            result['Description'] = self.description

        if self.message_id is not None:
            result['MessageId'] = self.message_id

        if self.round_id is not None:
            result['RoundId'] = self.round_id

        if self.tool_arguments is not None:
            result['ToolArguments'] = self.tool_arguments

        if self.tool_name is not None:
            result['ToolName'] = self.tool_name

        if self.answer is not None:
            result['answer'] = self.answer

        if self.event is not None:
            result['event'] = self.event

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ApprovalStatus') is not None:
            self.approval_status = m.get('ApprovalStatus')

        if m.get('CallId') is not None:
            self.call_id = m.get('CallId')

        if m.get('ConversationId') is not None:
            self.conversation_id = m.get('ConversationId')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('MessageId') is not None:
            self.message_id = m.get('MessageId')

        if m.get('RoundId') is not None:
            self.round_id = m.get('RoundId')

        if m.get('ToolArguments') is not None:
            self.tool_arguments = m.get('ToolArguments')

        if m.get('ToolName') is not None:
            self.tool_name = m.get('ToolName')

        if m.get('answer') is not None:
            self.answer = m.get('answer')

        if m.get('event') is not None:
            self.event = m.get('event')

        return self

