# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetCollaborationGroupBusinessScopeOptionsShrinkRequest(DaraModel):
    def __init__(
        self,
        app_token: str = None,
        collaboration_group_id: str = None,
        core_object_type: str = None,
        direct_relations_shrink: str = None,
        graph_name: str = None,
        include_attribute_options: bool = None,
        ops_user_code: str = None,
        ops_user_id: str = None,
        tenant_id: str = None,
    ):
        # The platform application token issued by the console. If specified, the operation is executed as the user identified by opsUserId or opsUserCode.
        self.app_token = app_token
        # The ID of the collaboration space, such as cg_123456.
        # 
        # This parameter is required.
        self.collaboration_group_id = collaboration_group_id
        # The technical name of the core object type for the business scope. If omitted, only core object type candidates are returned.
        self.core_object_type = core_object_type
        # The selected direct relations. After submission, the two-hop candidates that can be further expanded and the corresponding attribute whitelist are returned.
        self.direct_relations_shrink = direct_relations_shrink
        # The technical name of the published semantic graph. If omitted, only configurable graphs are returned.
        self.graph_name = graph_name
        # Specifies whether to return the attribute candidates for the core object, selected relations, and analysis views at the same time. Default value: true.
        self.include_attribute_options = include_attribute_options
        # The identifier value of the proxy user, which corresponds to the identifier configured in the application credentials (winnexo_uid, source_uid, or user attribute code). Pass either this parameter or opsUserId. If both are passed, opsUserId takes precedence.
        self.ops_user_code = ops_user_code
        # The identifier value of the proxy user, which corresponds to the identifier configured in the application credentials (winnexo_uid, source_uid, or user attribute code). Pass either this parameter or opsUserCode. If both are passed, opsUserId takes precedence.
        self.ops_user_id = ops_user_id
        # The tenant ID. This is a common parameter. If not specified, the default tenant of the caller is used.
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

        if self.core_object_type is not None:
            result['coreObjectType'] = self.core_object_type

        if self.direct_relations_shrink is not None:
            result['directRelations'] = self.direct_relations_shrink

        if self.graph_name is not None:
            result['graphName'] = self.graph_name

        if self.include_attribute_options is not None:
            result['includeAttributeOptions'] = self.include_attribute_options

        if self.ops_user_code is not None:
            result['opsUserCode'] = self.ops_user_code

        if self.ops_user_id is not None:
            result['opsUserId'] = self.ops_user_id

        if self.tenant_id is not None:
            result['tenantId'] = self.tenant_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('appToken') is not None:
            self.app_token = m.get('appToken')

        if m.get('collaborationGroupId') is not None:
            self.collaboration_group_id = m.get('collaborationGroupId')

        if m.get('coreObjectType') is not None:
            self.core_object_type = m.get('coreObjectType')

        if m.get('directRelations') is not None:
            self.direct_relations_shrink = m.get('directRelations')

        if m.get('graphName') is not None:
            self.graph_name = m.get('graphName')

        if m.get('includeAttributeOptions') is not None:
            self.include_attribute_options = m.get('includeAttributeOptions')

        if m.get('opsUserCode') is not None:
            self.ops_user_code = m.get('opsUserCode')

        if m.get('opsUserId') is not None:
            self.ops_user_id = m.get('opsUserId')

        if m.get('tenantId') is not None:
            self.tenant_id = m.get('tenantId')

        return self

