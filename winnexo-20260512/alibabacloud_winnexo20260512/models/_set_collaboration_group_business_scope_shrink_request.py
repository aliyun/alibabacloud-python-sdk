# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SetCollaborationGroupBusinessScopeShrinkRequest(DaraModel):
    def __init__(
        self,
        app_token: str = None,
        collaboration_group_id: str = None,
        core_attribute_names_shrink: str = None,
        core_object_ids_shrink: str = None,
        core_object_type: str = None,
        direct_analysis_views_shrink: str = None,
        direct_relations_shrink: str = None,
        expected_scope_version: int = None,
        graph_name: str = None,
        indirect_relations_shrink: str = None,
        ops_user_code: str = None,
        ops_user_id: str = None,
        scope_mode: str = None,
        tenant_id: str = None,
    ):
        # The platform application token issued by the console. When using the application proxy identity, specify the proxied user through opsUserId or opsUserCode based on the application configuration.
        self.app_token = app_token
        # The ID of the collaboration space, such as cg_123456.
        # 
        # This parameter is required.
        self.collaboration_group_id = collaboration_group_id
        # The whitelist of technical names for the attributes of the core object.
        # 
        # This parameter is required.
        self.core_attribute_names_shrink = core_attribute_names_shrink
        # For the specified mode, pass 1 to 200 distinct core object IDs. For the ALL mode, pass an empty array or omit this parameter.
        self.core_object_ids_shrink = core_object_ids_shrink
        # The technical name of the core object type for the business scope.
        # 
        # This parameter is required.
        self.core_object_type = core_object_type
        # The directly associated analysis views. If omitted, this is processed as an empty list.
        self.direct_analysis_views_shrink = direct_analysis_views_shrink
        # The direct association configurations. If omitted, this is processed as an empty list.
        self.direct_relations_shrink = direct_relations_shrink
        # The current scope version. Pass 0 for the initial setup.
        # 
        # This parameter is required.
        self.expected_scope_version = expected_scope_version
        # The technical name of the published semantic graph.
        # 
        # This parameter is required.
        self.graph_name = graph_name
        # The indirect association configurations. If omitted, this is processed as an empty list.
        self.indirect_relations_shrink = indirect_relations_shrink
        # The user code of the proxied user within the tenant. Used only when the application is configured to proxy by external user code.
        self.ops_user_code = ops_user_code
        # The WinNexo platform user ID of the proxied user. Used only when the application is configured to proxy by platform user ID.
        self.ops_user_id = ops_user_id
        # The scope mode. Valid values:
        # - SPECIFIED: specified objects.
        # - ALL: all objects dynamically selected.
        # 
        # This parameter is required.
        self.scope_mode = scope_mode
        # The ID of the target tenant. The caller must have access permissions for the target tenant. If omitted, the valid tenant is resolved based on existing identity rules.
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

        if self.core_attribute_names_shrink is not None:
            result['coreAttributeNames'] = self.core_attribute_names_shrink

        if self.core_object_ids_shrink is not None:
            result['coreObjectIds'] = self.core_object_ids_shrink

        if self.core_object_type is not None:
            result['coreObjectType'] = self.core_object_type

        if self.direct_analysis_views_shrink is not None:
            result['directAnalysisViews'] = self.direct_analysis_views_shrink

        if self.direct_relations_shrink is not None:
            result['directRelations'] = self.direct_relations_shrink

        if self.expected_scope_version is not None:
            result['expectedScopeVersion'] = self.expected_scope_version

        if self.graph_name is not None:
            result['graphName'] = self.graph_name

        if self.indirect_relations_shrink is not None:
            result['indirectRelations'] = self.indirect_relations_shrink

        if self.ops_user_code is not None:
            result['opsUserCode'] = self.ops_user_code

        if self.ops_user_id is not None:
            result['opsUserId'] = self.ops_user_id

        if self.scope_mode is not None:
            result['scopeMode'] = self.scope_mode

        if self.tenant_id is not None:
            result['tenantId'] = self.tenant_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('appToken') is not None:
            self.app_token = m.get('appToken')

        if m.get('collaborationGroupId') is not None:
            self.collaboration_group_id = m.get('collaborationGroupId')

        if m.get('coreAttributeNames') is not None:
            self.core_attribute_names_shrink = m.get('coreAttributeNames')

        if m.get('coreObjectIds') is not None:
            self.core_object_ids_shrink = m.get('coreObjectIds')

        if m.get('coreObjectType') is not None:
            self.core_object_type = m.get('coreObjectType')

        if m.get('directAnalysisViews') is not None:
            self.direct_analysis_views_shrink = m.get('directAnalysisViews')

        if m.get('directRelations') is not None:
            self.direct_relations_shrink = m.get('directRelations')

        if m.get('expectedScopeVersion') is not None:
            self.expected_scope_version = m.get('expectedScopeVersion')

        if m.get('graphName') is not None:
            self.graph_name = m.get('graphName')

        if m.get('indirectRelations') is not None:
            self.indirect_relations_shrink = m.get('indirectRelations')

        if m.get('opsUserCode') is not None:
            self.ops_user_code = m.get('opsUserCode')

        if m.get('opsUserId') is not None:
            self.ops_user_id = m.get('opsUserId')

        if m.get('scopeMode') is not None:
            self.scope_mode = m.get('scopeMode')

        if m.get('tenantId') is not None:
            self.tenant_id = m.get('tenantId')

        return self

