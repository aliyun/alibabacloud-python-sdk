# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class QuerySourceUsageSummaryShrinkRequest(DaraModel):
    def __init__(
        self,
        app_token: str = None,
        collaboration_group_id: str = None,
        end_time: str = None,
        event_type: str = None,
        knowledge_base_ids_shrink: str = None,
        ops_user_code: str = None,
        ops_user_id: str = None,
        scope_type: str = None,
        source_ids_shrink: str = None,
        source_name: str = None,
        start_time: str = None,
        tenant_id: str = None,
    ):
        # The platform application token issued by the console. If specified, the request is executed as the user identified by opsUserId or opsUserCode.
        self.app_token = app_token
        # The ID of the collaboration group to which the resource belongs, such as cg_101. If specified, a group workspace task is created, and the caller must be a valid group member. If left empty, a personal task is created.
        self.collaboration_group_id = collaboration_group_id
        # The actual end timestamp of the live stream, in milliseconds.
        # 
        # This parameter is required.
        self.end_time = end_time
        # The event type.
        self.event_type = event_type
        # The IDs of the knowledge base folders.
        self.knowledge_base_ids_shrink = knowledge_base_ids_shrink
        # The proxy user identifier that corresponds to the identifier configured in the application credentials, such as winnexo_uid, source_uid, or user attribute code. Specify either this parameter or opsUserId. If both are specified, opsUserId takes precedence.
        self.ops_user_code = ops_user_code
        # The proxy user identifier that corresponds to the identifier configured in the application credentials, such as winnexo_uid, source_uid, or user attribute code. Specify either this parameter or opsUserCode. If both are specified, opsUserId takes precedence.
        self.ops_user_id = ops_user_id
        # The role scope type. Valid values:
        # - **ALL_VISIBLE**: All members.
        # - **PART_VISIBLE**: Partial members.
        # 
        # This parameter is required.
        self.scope_type = scope_type
        # The source IDs.
        self.source_ids_shrink = source_ids_shrink
        # The resume channel source.
        self.source_name = source_name
        # The start time of the query. The value is a UNIX timestamp in seconds.
        # 
        # This parameter is required.
        self.start_time = start_time
        # The tenant ID. This is a common parameter. For winnexo-cli, explicitly pass this parameter by using --tenant-id.
        self.tenant_id = tenant_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.app_token is not None:
            result['appToken'] = self.app_token

        if self.collaboration_group_id is not None:
            result['collaborationGroupId'] = self.collaboration_group_id

        if self.end_time is not None:
            result['endTime'] = self.end_time

        if self.event_type is not None:
            result['eventType'] = self.event_type

        if self.knowledge_base_ids_shrink is not None:
            result['knowledgeBaseIds'] = self.knowledge_base_ids_shrink

        if self.ops_user_code is not None:
            result['opsUserCode'] = self.ops_user_code

        if self.ops_user_id is not None:
            result['opsUserId'] = self.ops_user_id

        if self.scope_type is not None:
            result['scopeType'] = self.scope_type

        if self.source_ids_shrink is not None:
            result['sourceIds'] = self.source_ids_shrink

        if self.source_name is not None:
            result['sourceName'] = self.source_name

        if self.start_time is not None:
            result['startTime'] = self.start_time

        if self.tenant_id is not None:
            result['tenantId'] = self.tenant_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('appToken') is not None:
            self.app_token = m.get('appToken')

        if m.get('collaborationGroupId') is not None:
            self.collaboration_group_id = m.get('collaborationGroupId')

        if m.get('endTime') is not None:
            self.end_time = m.get('endTime')

        if m.get('eventType') is not None:
            self.event_type = m.get('eventType')

        if m.get('knowledgeBaseIds') is not None:
            self.knowledge_base_ids_shrink = m.get('knowledgeBaseIds')

        if m.get('opsUserCode') is not None:
            self.ops_user_code = m.get('opsUserCode')

        if m.get('opsUserId') is not None:
            self.ops_user_id = m.get('opsUserId')

        if m.get('scopeType') is not None:
            self.scope_type = m.get('scopeType')

        if m.get('sourceIds') is not None:
            self.source_ids_shrink = m.get('sourceIds')

        if m.get('sourceName') is not None:
            self.source_name = m.get('sourceName')

        if m.get('startTime') is not None:
            self.start_time = m.get('startTime')

        if m.get('tenantId') is not None:
            self.tenant_id = m.get('tenantId')

        return self

