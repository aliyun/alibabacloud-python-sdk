# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Any

from alibabacloud_qwenb2bchat20261127 import models as main_models
from darabonba.model import DaraModel

class ChatResponseBody(DaraModel):
    def __init__(
        self,
        audio_frames: List[main_models.ChatResponseBodyAudioFrames] = None,
        communication: main_models.ChatResponseBodyCommunication = None,
        data: main_models.ChatResponseBodyData = None,
        error: main_models.ChatResponseBodyError = None,
        error_code: Any = None,
        error_msg: str = None,
        request_id: str = None,
    ):
        # After HTTP audio output is enabled, the complete JSON can return audio frames in audioFrames. When type is audio, data is Base64-encoded audio data, and last is a Boolean identifier for the final frame. When type is error, it may contain code, requestId, and message. It can be empty or omitted when no audio is available.
        self.audio_frames = audio_frames
        # The information used to correlate response frames with the original business request and session.
        self.communication = communication
        # The optional business object, with fields appearing based on the actual response. For single-frame HTTP audio responses, the data field may also be a Base64 string directly. For the complete structure of polymorphic audio, refer to the operation description. Clients must not assume that all fixed fields are always present.
        self.data = data
        # The optional error object. If it appears, treat the call as failed. During the preparation phase, an error HTTP status code and JSON can be returned. For identified business errors, HTTP 200 can be retained, and an error final frame can be used after the first SSE frame is submitted. Prioritize using the HTTP X-Request-Id for correlation.
        self.error = error
        # The optional string or numeric value. A value of 0 indicates a successful business response. Non-zero or failure codes are treated as errors. The absence of this field does not automatically indicate a failure. You must comprehensively evaluate the error, HTTP status, and stream end frame.
        self.error_code = error_code
        # The description corresponding to the top-level business status code in the response.
        self.error_msg = error_msg
        # The optional business request correlation ID at the top level of the response. The POP request ID is provided by the x-acs-request-id response header.
        self.request_id = request_id

    def validate(self):
        if self.audio_frames:
            for v1 in self.audio_frames:
                 if v1:
                    v1.validate()
        if self.communication:
            self.communication.validate()
        if self.data:
            self.data.validate()
        if self.error:
            self.error.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['audioFrames'] = []
        if self.audio_frames is not None:
            for k1 in self.audio_frames:
                result['audioFrames'].append(k1.to_map() if k1 else None)

        if self.communication is not None:
            result['communication'] = self.communication.to_map()

        if self.data is not None:
            result['data'] = self.data.to_map()

        if self.error is not None:
            result['error'] = self.error.to_map()

        if self.error_code is not None:
            result['errorCode'] = self.error_code

        if self.error_msg is not None:
            result['errorMsg'] = self.error_msg

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.audio_frames = []
        if m.get('audioFrames') is not None:
            for k1 in m.get('audioFrames'):
                temp_model = main_models.ChatResponseBodyAudioFrames()
                self.audio_frames.append(temp_model.from_map(k1))

        if m.get('communication') is not None:
            temp_model = main_models.ChatResponseBodyCommunication()
            self.communication = temp_model.from_map(m.get('communication'))

        if m.get('data') is not None:
            temp_model = main_models.ChatResponseBodyData()
            self.data = temp_model.from_map(m.get('data'))

        if m.get('error') is not None:
            temp_model = main_models.ChatResponseBodyError()
            self.error = temp_model.from_map(m.get('error'))

        if m.get('errorCode') is not None:
            self.error_code = m.get('errorCode')

        if m.get('errorMsg') is not None:
            self.error_msg = m.get('errorMsg')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

class ChatResponseBodyError(DaraModel):
    def __init__(
        self,
        code: Any = None,
        message: str = None,
        request_id: str = None,
    ):
        # The optional error code, which can be a string or a number, indicating the specific error type of the service or agent. Programs should make judgments based on the code and not rely on the full text of the message. A numeric business code of 500 does not necessarily mean that the HTTP status code is 500.
        self.code = code
        # The descriptive text of the business error.
        self.message = message
        # The business request correlation ID for failed calls, used for troubleshooting.
        self.request_id = request_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['code'] = self.code

        if self.message is not None:
            result['message'] = self.message

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

class ChatResponseBodyData(DaraModel):
    def __init__(
        self,
        debug: Any = None,
        extra_info: main_models.ChatResponseBodyDataExtraInfo = None,
        messages: List[main_models.ChatResponseBodyDataMessages] = None,
    ):
        # The optional business debugging information, which can be omitted or null. It may contain intentLabel in supported joint debugging scenarios. Read the specific structure and return timing based on the actual response.
        self.debug = debug
        # The optional extension information attached to the business response. inputResources is an array of processing results for the input resources in the current round. Elements may contain contentIndex, type, resourceId, url, and fileName. contentIndex is the zero-based index of the original message content array, and text blocks are also counted.
        self.extra_info = extra_info
        # The optional array that may contain multiple body, process, or card messages. The multi_load/iframe text is a cumulative snapshot, and the full text is not repeatedly concatenated for each frame. Do not always retrieve only messages[0].
        self.messages = messages

    def validate(self):
        if self.extra_info:
            self.extra_info.validate()
        if self.messages:
            for v1 in self.messages:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.debug is not None:
            result['debug'] = self.debug

        if self.extra_info is not None:
            result['extraInfo'] = self.extra_info.to_map()

        result['messages'] = []
        if self.messages is not None:
            for k1 in self.messages:
                result['messages'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('debug') is not None:
            self.debug = m.get('debug')

        if m.get('extraInfo') is not None:
            temp_model = main_models.ChatResponseBodyDataExtraInfo()
            self.extra_info = temp_model.from_map(m.get('extraInfo'))

        self.messages = []
        if m.get('messages') is not None:
            for k1 in m.get('messages'):
                temp_model = main_models.ChatResponseBodyDataMessages()
                self.messages.append(temp_model.from_map(k1))

        return self

class ChatResponseBodyDataMessages(DaraModel):
    def __init__(
        self,
        content: Any = None,
        meta_data: main_models.ChatResponseBodyDataMessagesMetaData = None,
        mime_type: str = None,
        status: str = None,
    ):
        # The optional polymorphic content, parsed based on the mimeType. The multi_load/iframe content is typically a cumulative text snapshot, and subsequent frames update the current content. Process and card messages are handled according to their respective types. Do not force cast any content to a string.
        self.content = content
        # The optional and extensible message metadata. Body messages can provide cards through multiLoad. Process messages can include sourceSeq, type, barTitle, and content based on the type, which are used to associate and display the corresponding content.
        self.meta_data = meta_data
        # The message type. Parse the body, progress, optional signals, and follow-up questions based on this value. For common types, refer to the integration guide.
        self.mime_type = mime_type
        # The optional message status, such as processing or complete. The complete status only ends the current message and does not replace the SSE event:complete. An HTTP 200 status code or a single message with the complete status is not sufficient to determine the success of the entire stream.
        self.status = status

    def validate(self):
        if self.meta_data:
            self.meta_data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.content is not None:
            result['content'] = self.content

        if self.meta_data is not None:
            result['metaData'] = self.meta_data.to_map()

        if self.mime_type is not None:
            result['mimeType'] = self.mime_type

        if self.status is not None:
            result['status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('content') is not None:
            self.content = m.get('content')

        if m.get('metaData') is not None:
            temp_model = main_models.ChatResponseBodyDataMessagesMetaData()
            self.meta_data = temp_model.from_map(m.get('metaData'))

        if m.get('mimeType') is not None:
            self.mime_type = m.get('mimeType')

        if m.get('status') is not None:
            self.status = m.get('status')

        return self

class ChatResponseBodyDataMessagesMetaData(DaraModel):
    def __init__(
        self,
        bar_title: str = None,
        content: Any = None,
        multi_load: List[main_models.ChatResponseBodyDataMessagesMetaDataMultiLoad] = None,
        source_seq: str = None,
        type: str = None,
    ):
        # The context title used to display the current process. For the processing status, refer to the status of the corresponding message.
        self.bar_title = bar_title
        # The data structure varies based on the module type. In bar/progress, the thinking process uses body, tools and completion prompts use title, and materials or images retrieved during the process use docs and images respectively. For complete keys and examples, refer to the integration guide.
        self.content = content
        # The list of structured content associated with the body, such as image and text cards, returned based on the message type.
        self.multi_load = multi_load
        # Associates updates of the same module based on the current request and sourceSeq. A new complete snapshot replaces the old snapshot.
        self.source_seq = source_seq
        # The process module type, such as bar_thinking, bar_tool, bar_think_finish, bar_ref_source_inline, or bar_image_inline. Select the display component based on the actual type.
        self.type = type

    def validate(self):
        if self.multi_load:
            for v1 in self.multi_load:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.bar_title is not None:
            result['barTitle'] = self.bar_title

        if self.content is not None:
            result['content'] = self.content

        result['multiLoad'] = []
        if self.multi_load is not None:
            for k1 in self.multi_load:
                result['multiLoad'].append(k1.to_map() if k1 else None)

        if self.source_seq is not None:
            result['sourceSeq'] = self.source_seq

        if self.type is not None:
            result['type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('barTitle') is not None:
            self.bar_title = m.get('barTitle')

        if m.get('content') is not None:
            self.content = m.get('content')

        self.multi_load = []
        if m.get('multiLoad') is not None:
            for k1 in m.get('multiLoad'):
                temp_model = main_models.ChatResponseBodyDataMessagesMetaDataMultiLoad()
                self.multi_load.append(temp_model.from_map(k1))

        if m.get('sourceSeq') is not None:
            self.source_seq = m.get('sourceSeq')

        if m.get('type') is not None:
            self.type = m.get('type')

        return self

class ChatResponseBodyDataMessagesMetaDataMultiLoad(DaraModel):
    def __init__(
        self,
        content: Any = None,
        source_seq: str = None,
        type: str = None,
    ):
        # The optional content, with a structure that varies based on the card type. Image and text cards may contain a list of resources.
        self.content = content
        # Associates with the card reference in the body. The same identifier represents the same card.
        self.source_seq = source_seq
        # Selects the card display component based on the type.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.content is not None:
            result['content'] = self.content

        if self.source_seq is not None:
            result['sourceSeq'] = self.source_seq

        if self.type is not None:
            result['type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('content') is not None:
            self.content = m.get('content')

        if m.get('sourceSeq') is not None:
            self.source_seq = m.get('sourceSeq')

        if m.get('type') is not None:
            self.type = m.get('type')

        return self

class ChatResponseBodyDataExtraInfo(DaraModel):
    def __init__(
        self,
        input_resources: List[main_models.ChatResponseBodyDataExtraInfoInputResources] = None,
    ):
        # Returned only when the response provides the processing results of the input resources in the current round.
        self.input_resources = input_resources

    def validate(self):
        if self.input_resources:
            for v1 in self.input_resources:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['inputResources'] = []
        if self.input_resources is not None:
            for k1 in self.input_resources:
                result['inputResources'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.input_resources = []
        if m.get('inputResources') is not None:
            for k1 in m.get('inputResources'):
                temp_model = main_models.ChatResponseBodyDataExtraInfoInputResources()
                self.input_resources.append(temp_model.from_map(k1))

        return self

class ChatResponseBodyDataExtraInfoInputResources(DaraModel):
    def __init__(
        self,
        content_index: int = None,
        file_name: str = None,
        resource_id: str = None,
        type: str = None,
        url: str = None,
    ):
        # The zero-based index, counted according to the original content array, including text blocks.
        self.content_index = content_index
        # Returned when a file name is available.
        self.file_name = file_name
        # The identifier of the input resource in the current round, used to associate the corresponding resource.
        self.resource_id = resource_id
        # The resource type corresponding to the original content block.
        self.type = type
        # The accessible URL of the input resource in the current round.
        self.url = url

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.content_index is not None:
            result['contentIndex'] = self.content_index

        if self.file_name is not None:
            result['fileName'] = self.file_name

        if self.resource_id is not None:
            result['resourceId'] = self.resource_id

        if self.type is not None:
            result['type'] = self.type

        if self.url is not None:
            result['url'] = self.url

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('contentIndex') is not None:
            self.content_index = m.get('contentIndex')

        if m.get('fileName') is not None:
            self.file_name = m.get('fileName')

        if m.get('resourceId') is not None:
            self.resource_id = m.get('resourceId')

        if m.get('type') is not None:
            self.type = m.get('type')

        if m.get('url') is not None:
            self.url = m.get('url')

        return self

class ChatResponseBodyCommunication(DaraModel):
    def __init__(
        self,
        request_id: str = None,
        response_id: int = None,
        session_id: str = None,
    ):
        # The ID of the business request to which the current response belongs. When returned, it is consistent with communication.requestId in the request.
        self.request_id = request_id
        # The optional integer that identifies the business response frame. It can be 0 for gateway multi-frame aggregation. It does not represent a sequence number that can sort all network frames, nor is it a session or request ID.
        self.response_id = response_id
        # The ID of the customer session to which the current response belongs.
        self.session_id = session_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.response_id is not None:
            result['responseId'] = self.response_id

        if self.session_id is not None:
            result['sessionId'] = self.session_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('responseId') is not None:
            self.response_id = m.get('responseId')

        if m.get('sessionId') is not None:
            self.session_id = m.get('sessionId')

        return self

class ChatResponseBodyAudioFrames(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: str = None,
        last: bool = None,
        message: str = None,
        request_id: str = None,
        type: str = None,
    ):
        # The error code that may be provided when audio processing fails.
        self.code = code
        # The Base64-encoded data of the audio frame. The value for the final frame can be an empty string.
        self.data = data
        # Specifies whether this is the last frame of the current audio stream.
        self.last = last
        # The error description returned based on the actual error when audio processing fails.
        self.message = message
        # The ID used to correlate audio errors with the current business request.
        self.request_id = request_id
        # The frame type. audio indicates an audio frame, and error indicates a processing failure.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['code'] = self.code

        if self.data is not None:
            result['data'] = self.data

        if self.last is not None:
            result['last'] = self.last

        if self.message is not None:
            result['message'] = self.message

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.type is not None:
            result['type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')

        if m.get('data') is not None:
            self.data = m.get('data')

        if m.get('last') is not None:
            self.last = m.get('last')

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('type') is not None:
            self.type = m.get('type')

        return self

