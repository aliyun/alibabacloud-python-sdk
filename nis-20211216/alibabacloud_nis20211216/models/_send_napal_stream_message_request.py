# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict, List, Any

from alibabacloud_nis20211216 import models as main_models
from darabonba.model import DaraModel

class SendNapalStreamMessageRequest(DaraModel):
    def __init__(
        self,
        configuration: main_models.SendNapalStreamMessageRequestConfiguration = None,
        message: main_models.SendNapalStreamMessageRequestMessage = None,
        metadata: Dict[str, str] = None,
    ):
        # The request configuration object.
        self.configuration = configuration
        # The message body object that contains user input and conversation context information.
        self.message = message
        # The additional request information.
        self.metadata = metadata

    def validate(self):
        if self.configuration:
            self.configuration.validate()
        if self.message:
            self.message.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.configuration is not None:
            result['Configuration'] = self.configuration.to_map()

        if self.message is not None:
            result['Message'] = self.message.to_map()

        if self.metadata is not None:
            result['Metadata'] = self.metadata

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Configuration') is not None:
            temp_model = main_models.SendNapalStreamMessageRequestConfiguration()
            self.configuration = temp_model.from_map(m.get('Configuration'))

        if m.get('Message') is not None:
            temp_model = main_models.SendNapalStreamMessageRequestMessage()
            self.message = temp_model.from_map(m.get('Message'))

        if m.get('Metadata') is not None:
            self.metadata = m.get('Metadata')

        return self

class SendNapalStreamMessageRequestMessage(DaraModel):
    def __init__(
        self,
        context_id: str = None,
        extensions: List[str] = None,
        message_id: str = None,
        metadata: Dict[str, Any] = None,
        parts: List[main_models.SendNapalStreamMessageRequestMessageParts] = None,
        reference_task_ids: List[str] = None,
        role: str = None,
        task_id: str = None,
    ):
        # The conversation context ID. Do not specify this parameter for the first conversation. The server creates a new conversation. For multi-turn conversations, specify the contextId from the previous response to maintain context continuity.
        self.context_id = context_id
        # The list of extension information.
        self.extensions = extensions
        # The message ID. If not specified, the server automatically generates one.
        self.message_id = message_id
        # The extended metadata used to pass additional context information.
        self.metadata = metadata
        # The list of message content parts. Multiple parts are supported.
        self.parts = parts
        # The list of referenced historical task IDs used for context association.
        self.reference_task_ids = reference_task_ids
        # The message role.
        self.role = role
        # The task ID. Specify the ID of the previous task for follow-up conversations.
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
                temp_model = main_models.SendNapalStreamMessageRequestMessageParts()
                self.parts.append(temp_model.from_map(k1))

        if m.get('ReferenceTaskIds') is not None:
            self.reference_task_ids = m.get('ReferenceTaskIds')

        if m.get('Role') is not None:
            self.role = m.get('Role')

        if m.get('TaskId') is not None:
            self.task_id = m.get('TaskId')

        return self

class SendNapalStreamMessageRequestMessageParts(DaraModel):
    def __init__(
        self,
        data: Any = None,
        filename: str = None,
        media_type: str = None,
        raw: str = None,
        text: str = None,
        url: str = None,
    ):
        # The structured data used to pass JSON-formatted structured content.
        self.data = data
        # The file name.
        self.filename = filename
        # The media type.
        self.media_type = media_type
        # The raw content used to pass non-text data.
        self.raw = raw
        # The text content. The natural language instruction entered by the user, such as a diagnostic request or question consultation.
        self.text = text
        # The file URL used to pass file-type content.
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

class SendNapalStreamMessageRequestConfiguration(DaraModel):
    def __init__(
        self,
        accepted_output_modes: List[str] = None,
        history_length: int = None,
        return_immediately: bool = None,
    ):
        # The accepted output modes. Default value: ["text/event-stream"], which indicates that SSE streaming responses are accepted.
        self.accepted_output_modes = accepted_output_modes
        # The history message length. Controls the number of historical messages carried during multi-turn conversations. Default value: 20.
        self.history_length = history_length
        # Specifies whether to return immediately. Valid values:
        # - false (default): Returns responses in streaming mode.
        # - true: Returns the task ID immediately and processes the request asynchronously.
        self.return_immediately = return_immediately

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.accepted_output_modes is not None:
            result['AcceptedOutputModes'] = self.accepted_output_modes

        if self.history_length is not None:
            result['HistoryLength'] = self.history_length

        if self.return_immediately is not None:
            result['ReturnImmediately'] = self.return_immediately

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AcceptedOutputModes') is not None:
            self.accepted_output_modes = m.get('AcceptedOutputModes')

        if m.get('HistoryLength') is not None:
            self.history_length = m.get('HistoryLength')

        if m.get('ReturnImmediately') is not None:
            self.return_immediately = m.get('ReturnImmediately')

        return self

