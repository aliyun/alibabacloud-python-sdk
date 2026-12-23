# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateSessionScanTaskShrinkRequest(DaraModel):
    def __init__(
        self,
        agents_shrink: str = None,
        all_positions: bool = None,
        analysis_shrink: str = None,
        analysis_type: str = None,
        app_token: str = None,
        confirm_scope_change: bool = None,
        definition_id: str = None,
        execution_mode: str = None,
        fixed_window_shrink: str = None,
        graph_name: str = None,
        include_collaboration: bool = None,
        max_retry_count: int = None,
        name: str = None,
        ops_user_code: str = None,
        ops_user_id: str = None,
        scope_shrink: str = None,
        tenant_id: str = None,
        version: int = None,
    ):
        # The technical names of the positions. If an empty array is passed, all positions are included by default.
        self.agents_shrink = agents_shrink
        # Specifies whether to select all positions. Default value: true when no positions are specified.
        self.all_positions = all_positions
        # The analysis configuration required for custom analysis. This parameter is disabled for semantic optimization.
        self.analysis_shrink = analysis_shrink
        # The analysis type. Valid values: SEMANTIC for semantic optimization and CUSTOM_ANALYSIS for custom analysis.
        # 
        # This parameter is required.
        self.analysis_type = analysis_type
        # The platform application token issued by the console. If specified, the task is executed as the user identified by opsUserId or opsUserCode.
        self.app_token = app_token
        # Specifies whether to confirm the upgrade of the data extraction criteria for historical scans. Default value: false. This feature is enabled only after confirmation.
        self.confirm_scope_change = confirm_scope_change
        # The ID of the task definition, which is returned by the create or list task operation. The value is a positive integer in text format.
        # 
        # This parameter is required.
        self.definition_id = definition_id
        # The execution mode. Only manual tasks can be updated. Set the value to MANUAL.
        # 
        # This parameter is required.
        self.execution_mode = execution_mode
        # The fixed time window required for manual tasks. The interval between the start time and end time must be greater than zero and no more than 30 days.
        # 
        # This parameter is required.
        self.fixed_window_shrink = fixed_window_shrink
        # The technical name of the graph associated with the analysis.
        self.graph_name = graph_name
        # Specifies whether to include collaboration groups. Default value: true when no positions are specified.
        self.include_collaboration = include_collaboration
        # The number of additional retries after an execution failure. Valid values: 1 to 5. Default value: 1.
        self.max_retry_count = max_retry_count
        # The name of the task. The name must be 1 to 30 characters in length after leading and trailing spaces are removed.
        # 
        # This parameter is required.
        self.name = name
        # The identifier value of the proxy user, which corresponds to the identifier configured in the application credentials, such as winnexo_uid, source_uid, or user attribute code. Specify either this parameter or opsUserId. If both are specified, opsUserId takes precedence.
        self.ops_user_code = ops_user_code
        # The identifier value of the proxy user, which corresponds to the identifier configured in the application credentials, such as winnexo_uid, source_uid, or user attribute code. Specify either this parameter or opsUserCode. If both are specified, opsUserId takes precedence.
        self.ops_user_id = ops_user_id
        # The session scope. The union of personal and workspace scopes. At least one scope must be enabled.
        # 
        # This parameter is required.
        self.scope_shrink = scope_shrink
        # The tenant ID. This is a common parameter. If not specified, the default tenant of the caller is used.
        self.tenant_id = tenant_id
        # The current version of the task. When updating, pass the version number returned by the most recent query.
        # 
        # This parameter is required.
        self.version = version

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

        if self.confirm_scope_change is not None:
            result['confirmScopeChange'] = self.confirm_scope_change

        if self.definition_id is not None:
            result['definitionId'] = self.definition_id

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

        if self.scope_shrink is not None:
            result['scope'] = self.scope_shrink

        if self.tenant_id is not None:
            result['tenantId'] = self.tenant_id

        if self.version is not None:
            result['version'] = self.version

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

        if m.get('confirmScopeChange') is not None:
            self.confirm_scope_change = m.get('confirmScopeChange')

        if m.get('definitionId') is not None:
            self.definition_id = m.get('definitionId')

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

        if m.get('scope') is not None:
            self.scope_shrink = m.get('scope')

        if m.get('tenantId') is not None:
            self.tenant_id = m.get('tenantId')

        if m.get('version') is not None:
            self.version = m.get('version')

        return self

