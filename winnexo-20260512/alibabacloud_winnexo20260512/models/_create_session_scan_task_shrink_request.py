# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateSessionScanTaskShrinkRequest(DaraModel):
    def __init__(
        self,
        agents_shrink: str = None,
        all_positions: bool = None,
        analysis_shrink: str = None,
        analysis_type: str = None,
        app_token: str = None,
        execution_mode: str = None,
        fixed_window_shrink: str = None,
        graph_name: str = None,
        include_collaboration: bool = None,
        max_retry_count: int = None,
        name: str = None,
        ops_user_code: str = None,
        ops_user_id: str = None,
        request_key: str = None,
        schedule_shrink: str = None,
        scope_shrink: str = None,
        start_immediately: bool = None,
        tenant_id: str = None,
    ):
        # The technical names of the positions. An empty array indicates no restrictions on positions.
        self.agents_shrink = agents_shrink
        # Specifies whether to select all positions. Default value: true when no positions are specified.
        self.all_positions = all_positions
        # The analysis configuration. Required for custom analysis. Disabled for semantic optimization.
        self.analysis_shrink = analysis_shrink
        # The analysis type. Valid values:
        # - SEMANTIC: Semantic optimization.
        # - CUSTOM_ANALYSIS: Custom analysis.
        # 
        # This parameter is required.
        self.analysis_type = analysis_type
        # The platform application token issued by the console. If specified, the task is executed as the user identified by opsUserId or opsUserCode.
        self.app_token = app_token
        # The execution mode. Valid values:
        # - MANUAL: Manual.
        # - SCHEDULED: Scheduled.
        # 
        # This parameter is required.
        self.execution_mode = execution_mode
        # The fixed time window. Required for manual tasks. The interval between the start and end time must be greater than zero and no more than 30 days.
        self.fixed_window_shrink = fixed_window_shrink
        # The technical name of the graph associated with the analysis.
        self.graph_name = graph_name
        # Specifies whether to include collaboration groups. Default value: true when no positions are specified.
        self.include_collaboration = include_collaboration
        # The number of additional retries after an execution failure. Valid values: 1 to 5. Default value: 1.
        self.max_retry_count = max_retry_count
        # The task name. The name must be 1 to 30 characters in length after leading and trailing spaces are removed.
        # 
        # This parameter is required.
        self.name = name
        # The proxy user identifier that corresponds to the identifier configured in the application credential, such as winnexo_uid, source_uid, or a user attribute code. Specify either this parameter or opsUserId. If both are specified, opsUserId takes precedence.
        self.ops_user_code = ops_user_code
        # The proxy user identifier that corresponds to the identifier configured in the application credential, such as winnexo_uid, source_uid, or a user attribute code. Specify either this parameter or opsUserCode. If both are specified, opsUserId takes precedence.
        self.ops_user_id = ops_user_id
        # The idempotency key for the same submission. Must be 1 to 128 characters in length. Use the original value for retries and a new value for new operations.
        # 
        # This parameter is required.
        self.request_key = request_key
        # The scheduling plan required for scheduled nodes. Scheduling is based on UTC+8.
        self.schedule_shrink = schedule_shrink
        # The session scope. The union of personal and workspace scopes. At least one scope must be enabled.
        # 
        # This parameter is required.
        self.scope_shrink = scope_shrink
        # Specifies whether to submit the task for immediate first execution after creation. Default value: false. Can only be enabled for manual tasks.
        self.start_immediately = start_immediately
        # The tenant ID. This is a common parameter. If not specified, the default tenant of the caller is used.
        self.tenant_id = tenant_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.agents_shrink is not None:
            result['agents'] = self.agents_shrink

        if self.all_positions is not None:
            result['allPositions'] = self.all_positions

        if self.analysis_shrink is not None:
            result['analysis'] = self.analysis_shrink

        if self.analysis_type is not None:
            result['analysisType'] = self.analysis_type

        if self.app_token is not None:
            result['appToken'] = self.app_token

        if self.execution_mode is not None:
            result['executionMode'] = self.execution_mode

        if self.fixed_window_shrink is not None:
            result['fixedWindow'] = self.fixed_window_shrink

        if self.graph_name is not None:
            result['graphName'] = self.graph_name

        if self.include_collaboration is not None:
            result['includeCollaboration'] = self.include_collaboration

        if self.max_retry_count is not None:
            result['maxRetryCount'] = self.max_retry_count

        if self.name is not None:
            result['name'] = self.name

        if self.ops_user_code is not None:
            result['opsUserCode'] = self.ops_user_code

        if self.ops_user_id is not None:
            result['opsUserId'] = self.ops_user_id

        if self.request_key is not None:
            result['requestKey'] = self.request_key

        if self.schedule_shrink is not None:
            result['schedule'] = self.schedule_shrink

        if self.scope_shrink is not None:
            result['scope'] = self.scope_shrink

        if self.start_immediately is not None:
            result['startImmediately'] = self.start_immediately

        if self.tenant_id is not None:
            result['tenantId'] = self.tenant_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('agents') is not None:
            self.agents_shrink = m.get('agents')

        if m.get('allPositions') is not None:
            self.all_positions = m.get('allPositions')

        if m.get('analysis') is not None:
            self.analysis_shrink = m.get('analysis')

        if m.get('analysisType') is not None:
            self.analysis_type = m.get('analysisType')

        if m.get('appToken') is not None:
            self.app_token = m.get('appToken')

        if m.get('executionMode') is not None:
            self.execution_mode = m.get('executionMode')

        if m.get('fixedWindow') is not None:
            self.fixed_window_shrink = m.get('fixedWindow')

        if m.get('graphName') is not None:
            self.graph_name = m.get('graphName')

        if m.get('includeCollaboration') is not None:
            self.include_collaboration = m.get('includeCollaboration')

        if m.get('maxRetryCount') is not None:
            self.max_retry_count = m.get('maxRetryCount')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('opsUserCode') is not None:
            self.ops_user_code = m.get('opsUserCode')

        if m.get('opsUserId') is not None:
            self.ops_user_id = m.get('opsUserId')

        if m.get('requestKey') is not None:
            self.request_key = m.get('requestKey')

        if m.get('schedule') is not None:
            self.schedule_shrink = m.get('schedule')

        if m.get('scope') is not None:
            self.scope_shrink = m.get('scope')

        if m.get('startImmediately') is not None:
            self.start_immediately = m.get('startImmediately')

        if m.get('tenantId') is not None:
            self.tenant_id = m.get('tenantId')

        return self

