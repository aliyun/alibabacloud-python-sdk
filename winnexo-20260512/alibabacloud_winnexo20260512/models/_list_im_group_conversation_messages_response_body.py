# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict, Any

from alibabacloud_winnexo20260512 import models as main_models
from darabonba.model import DaraModel

class ListImGroupConversationMessagesResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        conversation_id: str = None,
        has_more: bool = None,
        message: str = None,
        messages: List[main_models.ListImGroupConversationMessagesResponseBodyMessages] = None,
        next_cursor: str = None,
        request_id: str = None,
    ):
        # The business error code returned when the call fails.
        self.code = code
        # The ID of the Winnexo conversation queried in this request.
        self.conversation_id = conversation_id
        # Returned during pagination. A value of true indicates that an older page exists. You can continue to paginate even if the message array on the current page is empty.
        self.has_more = has_more
        # The error message returned when the call fails.
        self.message = message
        # The visible message history. If no pagination parameters are passed, the complete visible history is returned. If pagination is used, the current page is returned, with entries sorted in chronological order. Even if the visible messages on the current page are empty, older data may still exist. Refer to the hasMore field to determine whether more data exists.
        self.messages = messages
        # Returned during pagination. Pass this value as the cursor in the next query to read the older page of the same conversation. This field is empty on the last page.
        self.next_cursor = next_cursor
        # The ID of the API request. Used to troubleshoot call issues.
        self.request_id = request_id

    def validate(self):
        if self.messages:
            for v1 in self.messages:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['code'] = self.code

        if self.conversation_id is not None:
            result['conversationId'] = self.conversation_id

        if self.has_more is not None:
            result['hasMore'] = self.has_more

        if self.message is not None:
            result['message'] = self.message

        result['messages'] = []
        if self.messages is not None:
            for k1 in self.messages:
                result['messages'].append(k1.to_map() if k1 else None)

        if self.next_cursor is not None:
            result['nextCursor'] = self.next_cursor

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')

        if m.get('conversationId') is not None:
            self.conversation_id = m.get('conversationId')

        if m.get('hasMore') is not None:
            self.has_more = m.get('hasMore')

        if m.get('message') is not None:
            self.message = m.get('message')

        self.messages = []
        if m.get('messages') is not None:
            for k1 in m.get('messages'):
                temp_model = main_models.ListImGroupConversationMessagesResponseBodyMessages()
                self.messages.append(temp_model.from_map(k1))

        if m.get('nextCursor') is not None:
            self.next_cursor = m.get('nextCursor')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

class ListImGroupConversationMessagesResponseBodyMessages(DaraModel):
    def __init__(
        self,
        content: str = None,
        context_cleared: bool = None,
        diagnosis_segment: str = None,
        fork_source: main_models.ListImGroupConversationMessagesResponseBodyMessagesForkSource = None,
        from_share: bool = None,
        id: str = None,
        is_fork_boundary: bool = None,
        metadata: Dict[str, Any] = None,
        object: str = None,
        role: str = None,
        round_usage: main_models.ListImGroupConversationMessagesResponseBodyMessagesRoundUsage = None,
        sender_avatar: str = None,
        sender_id: str = None,
        sender_name: str = None,
        sender_type: str = None,
        share_user_name: str = None,
        status: str = None,
        trace_id: str = None,
        update_at: int = None,
        user_feedback: str = None,
    ):
        # The original in-site message body. For assistant messages, this may be a JSON string containing the data querying procedure, tool invocation, and final answer.
        self.content = content
        # Specifies whether the model conversation context was cleared after this message.
        self.context_cleared = context_cleared
        # The segment marker for intelligent troubleshooting conversations. A value of carried_context indicates the historical context carried over from the original conversation, and diagnosis indicates the messages generated during this troubleshooting session.
        self.diagnosis_segment = diagnosis_segment
        # The direct source of the inherited history for the current conversation.
        self.fork_source = fork_source
        # Specifies whether the message is a historical message copied when continuing a shared conversation.
        self.from_share = from_share
        # The message ID.
        self.id = id
        # Specifies whether this message is the last message in the inherited history.
        self.is_fork_boundary = is_fork_boundary
        # The extended information of the message. The segments and context_items fields of user messages can carry references and annotations for history display.
        self.metadata = metadata
        # The message object type.
        self.object = object
        # The role of the message in the conversation.
        self.role = role
        # The usage summary for the corresponding assistant turn.
        self.round_usage = round_usage
        # The avatar URL of the message sender. Empty if no avatar is available.
        self.sender_avatar = sender_avatar
        # The identifier of the message sender.
        self.sender_id = sender_id
        # The display name of the message sender.
        self.sender_name = sender_name
        # The sender type. A value of user indicates a user, assistant indicates an assistant, system indicates the system, and unknown indicates an unknown sender.
        self.sender_type = sender_type
        # The display name of the user who shared the conversation.
        self.share_user_name = share_user_name
        # The processing status of the message. A value of completed indicates that the message has been processed.
        self.status = status
        # The trace ID of the message processing pipeline. Empty if not recorded.
        self.trace_id = trace_id
        # The update time of the message. The value is a UNIX timestamp in seconds.
        self.update_at = update_at
        # The feedback type of the current user on the message. A value of LIKE indicates a thumbs-up, DISLIKE indicates a thumbs-down, and CANCEL indicates canceled feedback.
        self.user_feedback = user_feedback

    def validate(self):
        if self.fork_source:
            self.fork_source.validate()
        if self.round_usage:
            self.round_usage.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.content is not None:
            result['content'] = self.content

        if self.context_cleared is not None:
            result['contextCleared'] = self.context_cleared

        if self.diagnosis_segment is not None:
            result['diagnosisSegment'] = self.diagnosis_segment

        if self.fork_source is not None:
            result['forkSource'] = self.fork_source.to_map()

        if self.from_share is not None:
            result['fromShare'] = self.from_share

        if self.id is not None:
            result['id'] = self.id

        if self.is_fork_boundary is not None:
            result['isForkBoundary'] = self.is_fork_boundary

        if self.metadata is not None:
            result['metadata'] = self.metadata

        if self.object is not None:
            result['object'] = self.object

        if self.role is not None:
            result['role'] = self.role

        if self.round_usage is not None:
            result['roundUsage'] = self.round_usage.to_map()

        if self.sender_avatar is not None:
            result['senderAvatar'] = self.sender_avatar

        if self.sender_id is not None:
            result['senderId'] = self.sender_id

        if self.sender_name is not None:
            result['senderName'] = self.sender_name

        if self.sender_type is not None:
            result['senderType'] = self.sender_type

        if self.share_user_name is not None:
            result['shareUserName'] = self.share_user_name

        if self.status is not None:
            result['status'] = self.status

        if self.trace_id is not None:
            result['traceId'] = self.trace_id

        if self.update_at is not None:
            result['updateAt'] = self.update_at

        if self.user_feedback is not None:
            result['userFeedback'] = self.user_feedback

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('content') is not None:
            self.content = m.get('content')

        if m.get('contextCleared') is not None:
            self.context_cleared = m.get('contextCleared')

        if m.get('diagnosisSegment') is not None:
            self.diagnosis_segment = m.get('diagnosisSegment')

        if m.get('forkSource') is not None:
            temp_model = main_models.ListImGroupConversationMessagesResponseBodyMessagesForkSource()
            self.fork_source = temp_model.from_map(m.get('forkSource'))

        if m.get('fromShare') is not None:
            self.from_share = m.get('fromShare')

        if m.get('id') is not None:
            self.id = m.get('id')

        if m.get('isForkBoundary') is not None:
            self.is_fork_boundary = m.get('isForkBoundary')

        if m.get('metadata') is not None:
            self.metadata = m.get('metadata')

        if m.get('object') is not None:
            self.object = m.get('object')

        if m.get('role') is not None:
            self.role = m.get('role')

        if m.get('roundUsage') is not None:
            temp_model = main_models.ListImGroupConversationMessagesResponseBodyMessagesRoundUsage()
            self.round_usage = temp_model.from_map(m.get('roundUsage'))

        if m.get('senderAvatar') is not None:
            self.sender_avatar = m.get('senderAvatar')

        if m.get('senderId') is not None:
            self.sender_id = m.get('senderId')

        if m.get('senderName') is not None:
            self.sender_name = m.get('senderName')

        if m.get('senderType') is not None:
            self.sender_type = m.get('senderType')

        if m.get('shareUserName') is not None:
            self.share_user_name = m.get('shareUserName')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('traceId') is not None:
            self.trace_id = m.get('traceId')

        if m.get('updateAt') is not None:
            self.update_at = m.get('updateAt')

        if m.get('userFeedback') is not None:
            self.user_feedback = m.get('userFeedback')

        return self

class ListImGroupConversationMessagesResponseBodyMessagesRoundUsage(DaraModel):
    def __init__(
        self,
        status: str = None,
        total_credit_cost: str = None,
        used_models: List[str] = None,
    ):
        # The usage statistics status. A value of pending indicates that statistics are being calculated, ready indicates that statistics are ready, and unavailable indicates that statistics are unavailable.
        self.status = status
        # The number of credits consumed in this turn, returned as a decimal string.
        self.total_credit_cost = total_credit_cost
        # The list of model identifiers used in this turn.
        self.used_models = used_models

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.status is not None:
            result['status'] = self.status

        if self.total_credit_cost is not None:
            result['totalCreditCost'] = self.total_credit_cost

        if self.used_models is not None:
            result['usedModels'] = self.used_models

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('totalCreditCost') is not None:
            self.total_credit_cost = m.get('totalCreditCost')

        if m.get('usedModels') is not None:
            self.used_models = m.get('usedModels')

        return self

class ListImGroupConversationMessagesResponseBodyMessagesForkSource(DaraModel):
    def __init__(
        self,
        available: bool = None,
        id: str = None,
        title: str = None,
        type: str = None,
    ):
        # Specifies whether the source object still exists and is accessible to the current caller.
        self.available = available
        # The ID of the inheritance source object.
        self.id = id
        # The title of the inheritance source object. Empty if not recorded.
        self.title = title
        # The type of the inheritance source, which can be a conversation, task execution, or skill output.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.available is not None:
            result['available'] = self.available

        if self.id is not None:
            result['id'] = self.id

        if self.title is not None:
            result['title'] = self.title

        if self.type is not None:
            result['type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('available') is not None:
            self.available = m.get('available')

        if m.get('id') is not None:
            self.id = m.get('id')

        if m.get('title') is not None:
            self.title = m.get('title')

        if m.get('type') is not None:
            self.type = m.get('type')

        return self

