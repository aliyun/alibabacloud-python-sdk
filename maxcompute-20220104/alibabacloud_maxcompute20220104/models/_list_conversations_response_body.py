# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_maxcompute20220104 import models as main_models
from darabonba.model import DaraModel

class ListConversationsResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.ListConversationsResponseBodyData = None,
        error_code: str = None,
        error_msg: str = None,
        http_code: int = None,
        request_id: str = None,
    ):
        # The session list and pagination information.
        self.data = data
        # The error code. This field is not returned if the call is successful. If the call fails, a specific error code is returned to help identify the cause of the error.
        self.error_code = error_code
        # The error message. This field is not returned if the call is successful. If the call fails, a human-readable error description is returned.
        self.error_msg = error_msg
        # The business status code. This field is not returned if the call is successful. If the call fails, the corresponding HTTP error code is returned, such as 400, 403, 404, or 500.
        self.http_code = http_code
        # The request ID, which uniquely identifies the request. You can use this ID for troubleshooting and log correlation.
        self.request_id = request_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data is not None:
            result['data'] = self.data.to_map()

        if self.error_code is not None:
            result['errorCode'] = self.error_code

        if self.error_msg is not None:
            result['errorMsg'] = self.error_msg

        if self.http_code is not None:
            result['httpCode'] = self.http_code

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('data') is not None:
            temp_model = main_models.ListConversationsResponseBodyData()
            self.data = temp_model.from_map(m.get('data'))

        if m.get('errorCode') is not None:
            self.error_code = m.get('errorCode')

        if m.get('errorMsg') is not None:
            self.error_msg = m.get('errorMsg')

        if m.get('httpCode') is not None:
            self.http_code = m.get('httpCode')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

class ListConversationsResponseBodyData(DaraModel):
    def __init__(
        self,
        conversations: List[main_models.ListConversationsResponseBodyDataConversations] = None,
        max_results: int = None,
        next_token: str = None,
    ):
        # The list of sessions.
        self.conversations = conversations
        # The maximum number of entries returned in the current request.
        self.max_results = max_results
        # The pagination token for the next page. An empty string indicates that no more data is available.
        self.next_token = next_token

    def validate(self):
        if self.conversations:
            for v1 in self.conversations:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['conversations'] = []
        if self.conversations is not None:
            for k1 in self.conversations:
                result['conversations'].append(k1.to_map() if k1 else None)

        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.conversations = []
        if m.get('conversations') is not None:
            for k1 in m.get('conversations'):
                temp_model = main_models.ListConversationsResponseBodyDataConversations()
                self.conversations.append(temp_model.from_map(k1))

        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        return self

class ListConversationsResponseBodyDataConversations(DaraModel):
    def __init__(
        self,
        agent_type: str = None,
        conversation_id: str = None,
        created_at: str = None,
        last_message_preview: str = None,
        message_count: int = None,
        metadata: main_models.ListConversationsResponseBodyDataConversationsMetadata = None,
        status: str = None,
        title: str = None,
        updated_at: str = None,
    ):
        # The agent type to which the session belongs. Valid values: MaxAgent (MaxCompute intelligent assistant) and DataAgent (data analytics agent).
        self.agent_type = agent_type
        # The session ID. You can use this ID to query message history and artifacts, or to initiate a conversation.
        self.conversation_id = conversation_id
        # The time when the session was created. The time is displayed in UTC and follows the RFC 3339 format, such as 2026-08-27T08:53:38.000Z.
        self.created_at = created_at
        # The preview text of the most recent message.
        self.last_message_preview = last_message_preview
        # The total number of messages in the session.
        self.message_count = message_count
        # The session metadata.
        self.metadata = metadata
        # The session status. Valid values: active (active) and archived (archived).
        self.status = status
        # The session title.
        self.title = title
        # The time when the session was last updated. The time is displayed in UTC and follows the RFC 3339 format, such as 2026-08-27T08:53:38.000Z.
        self.updated_at = updated_at

    def validate(self):
        if self.metadata:
            self.metadata.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.agent_type is not None:
            result['agentType'] = self.agent_type

        if self.conversation_id is not None:
            result['conversationId'] = self.conversation_id

        if self.created_at is not None:
            result['createdAt'] = self.created_at

        if self.last_message_preview is not None:
            result['lastMessagePreview'] = self.last_message_preview

        if self.message_count is not None:
            result['messageCount'] = self.message_count

        if self.metadata is not None:
            result['metadata'] = self.metadata.to_map()

        if self.status is not None:
            result['status'] = self.status

        if self.title is not None:
            result['title'] = self.title

        if self.updated_at is not None:
            result['updatedAt'] = self.updated_at

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('agentType') is not None:
            self.agent_type = m.get('agentType')

        if m.get('conversationId') is not None:
            self.conversation_id = m.get('conversationId')

        if m.get('createdAt') is not None:
            self.created_at = m.get('createdAt')

        if m.get('lastMessagePreview') is not None:
            self.last_message_preview = m.get('lastMessagePreview')

        if m.get('messageCount') is not None:
            self.message_count = m.get('messageCount')

        if m.get('metadata') is not None:
            temp_model = main_models.ListConversationsResponseBodyDataConversationsMetadata()
            self.metadata = temp_model.from_map(m.get('metadata'))

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('title') is not None:
            self.title = m.get('title')

        if m.get('updatedAt') is not None:
            self.updated_at = m.get('updatedAt')

        return self

class ListConversationsResponseBodyDataConversationsMetadata(DaraModel):
    def __init__(
        self,
        project_name: str = None,
    ):
        # The name of the MaxCompute project associated with the session.
        self.project_name = project_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.project_name is not None:
            result['projectName'] = self.project_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('projectName') is not None:
            self.project_name = m.get('projectName')

        return self

