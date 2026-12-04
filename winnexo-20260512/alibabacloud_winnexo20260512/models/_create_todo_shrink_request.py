# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateTodoShrinkRequest(DaraModel):
    def __init__(
        self,
        app_token: str = None,
        assignee_user_ids_shrink: str = None,
        collaboration_group_id: str = None,
        ops_user_code: str = None,
        ops_user_id: str = None,
        priority: str = None,
        questions_shrink: str = None,
        source_context_shrink: str = None,
        source_type: str = None,
        tenant_id: str = None,
        title: str = None,
    ):
        # The platform application token issued by the console. If specified, the operation is performed as the user specified by opsUserId or opsUserCode.
        self.app_token = app_token
        # The list of platform user IDs of the assignees. You can specify 1 to 100 IDs. Duplicate IDs are removed.
        # 
        # This parameter is required.
        self.assignee_user_ids_shrink = assignee_user_ids_shrink
        # The ID of the collaboration workspace. This parameter is optional.
        self.collaboration_group_id = collaboration_group_id
        # The proxy user code, which is unique within the tenant. This parameter is used only when the application credential is configured as source_uid.
        self.ops_user_code = ops_user_code
        # The proxy user ID, which is the WINNEXO platform user ID. This parameter is used only when the application credential is configured as winnexo_uid.
        self.ops_user_id = ops_user_id
        # The priority.
        self.priority = priority
        # The list of questions. You can specify 1 to N questions.
        # 
        # This parameter is required.
        self.questions_shrink = questions_shrink
        # The source context. The value is passed through and stored in the database as-is without verification.
        # 
        # This parameter is required.
        self.source_context_shrink = source_context_shrink
        # The source of the to-do item. Only OPEN_API is supported.
        # 
        # This parameter is required.
        self.source_type = source_type
        # The tenant ID. This is a common parameter. If not specified, the default tenant of the caller is used.
        self.tenant_id = tenant_id
        # The title of the to-do item. The title can be up to 200 characters in length.
        # 
        # This parameter is required.
        self.title = title

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.app_token is not None:
            result['appToken'] = self.app_token

        if self.assignee_user_ids_shrink is not None:
            result['assigneeUserIds'] = self.assignee_user_ids_shrink

        if self.collaboration_group_id is not None:
            result['collaborationGroupId'] = self.collaboration_group_id

        if self.ops_user_code is not None:
            result['opsUserCode'] = self.ops_user_code

        if self.ops_user_id is not None:
            result['opsUserId'] = self.ops_user_id

        if self.priority is not None:
            result['priority'] = self.priority

        if self.questions_shrink is not None:
            result['questions'] = self.questions_shrink

        if self.source_context_shrink is not None:
            result['sourceContext'] = self.source_context_shrink

        if self.source_type is not None:
            result['sourceType'] = self.source_type

        if self.tenant_id is not None:
            result['tenantId'] = self.tenant_id

        if self.title is not None:
            result['title'] = self.title

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('appToken') is not None:
            self.app_token = m.get('appToken')

        if m.get('assigneeUserIds') is not None:
            self.assignee_user_ids_shrink = m.get('assigneeUserIds')

        if m.get('collaborationGroupId') is not None:
            self.collaboration_group_id = m.get('collaborationGroupId')

        if m.get('opsUserCode') is not None:
            self.ops_user_code = m.get('opsUserCode')

        if m.get('opsUserId') is not None:
            self.ops_user_id = m.get('opsUserId')

        if m.get('priority') is not None:
            self.priority = m.get('priority')

        if m.get('questions') is not None:
            self.questions_shrink = m.get('questions')

        if m.get('sourceContext') is not None:
            self.source_context_shrink = m.get('sourceContext')

        if m.get('sourceType') is not None:
            self.source_type = m.get('sourceType')

        if m.get('tenantId') is not None:
            self.tenant_id = m.get('tenantId')

        if m.get('title') is not None:
            self.title = m.get('title')

        return self

