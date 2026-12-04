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
        # 调用失败时返回的业务错误码。
        self.code = code
        # 本次查询的 Winnexo 会话 ID。
        self.conversation_id = conversation_id
        # 分页时返回。true 表示还有更早一页，即使当前页消息数组为空也可继续翻页。
        self.has_more = has_more
        # 调用失败时返回的错误说明。
        self.message = message
        # 不传分页参数时返回完整可见历史。分页时返回当前页，页内按时间线正序排列。当页可见消息为空时仍可能有更早的数据，请以 hasMore 为准。
        self.messages = messages
        # 分页时返回。将该值作为下一次查询的 cursor，以读取同一会话更早一页。最后一页为空。
        self.next_cursor = next_cursor
        # 本次 API 请求的标识，用于排查调用问题。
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
        # 站内原始消息正文。助手消息可能是包含问数过程、工具调用和最终回答的 JSON 字符串。
        self.content = content
        # 是否在此消息之后清空过模型会话上下文。
        self.context_cleared = context_cleared
        # 智能排查会话的分段标记。carried_context 表示从原会话带入的历史上下文，diagnosis 表示本次排查产生的消息。
        self.diagnosis_segment = diagnosis_segment
        # 当前会话继承历史的直接来源。
        self.fork_source = fork_source
        # 是否为分享续聊时复制的历史消息。
        self.from_share = from_share
        # 消息 ID。
        self.id = id
        # 此消息是否为继承历史中的最后一条消息。
        self.is_fork_boundary = is_fork_boundary
        # 消息扩展信息。用户消息的 segments 和 context_items 可携带用于历史回显的引用与批注。
        self.metadata = metadata
        # 消息对象类型。
        self.object = object
        # 消息在会话中的角色。
        self.role = role
        # 对应助手轮次的用量摘要。
        self.round_usage = round_usage
        # 消息发送者的头像地址。没有头像时为空。
        self.sender_avatar = sender_avatar
        # 消息发送者的标识。
        self.sender_id = sender_id
        # 消息发送者的展示名。
        self.sender_name = sender_name
        # 发送者类别。user 表示用户，assistant 表示助手，system 表示系统，unknown 表示未知。
        self.sender_type = sender_type
        # 分享来源用户的展示名。
        self.share_user_name = share_user_name
        # 消息处理状态。completed 表示消息已处理完成。
        self.status = status
        # 消息处理链路的追踪 ID。未记录时为空。
        self.trace_id = trace_id
        # 消息更新时间，使用 Unix 时间戳，单位为秒。
        self.update_at = update_at
        # 当前用户对消息的反馈类型。LIKE 表示点赞，DISLIKE 表示点踩，CANCEL 表示取消反馈。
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
        # 用量统计状态。pending 表示统计中，ready 表示已就绪，unavailable 表示不可用。
        self.status = status
        # 本轮消耗的 Credit 数量，以十进制字符串返回。
        self.total_credit_cost = total_credit_cost
        # 本轮使用的模型标识列表。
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
        # 来源对象是否仍存在且可被当前调用方访问。
        self.available = available
        # 继承来源对象的 ID。
        self.id = id
        # 继承来源对象的标题。未记录时为空。
        self.title = title
        # 继承来源类型，可为会话、任务执行或技能输出。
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

