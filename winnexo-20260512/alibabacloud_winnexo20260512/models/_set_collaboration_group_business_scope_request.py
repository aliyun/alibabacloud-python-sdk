# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_winnexo20260512 import models as main_models
from darabonba.model import DaraModel

class SetCollaborationGroupBusinessScopeRequest(DaraModel):
    def __init__(
        self,
        app_token: str = None,
        collaboration_group_id: str = None,
        core_attribute_names: List[str] = None,
        core_object_ids: List[str] = None,
        core_object_type: str = None,
        direct_analysis_views: List[main_models.SetCollaborationGroupBusinessScopeRequestDirectAnalysisViews] = None,
        direct_relations: List[main_models.SetCollaborationGroupBusinessScopeRequestDirectRelations] = None,
        expected_scope_version: int = None,
        graph_name: str = None,
        indirect_relations: List[main_models.SetCollaborationGroupBusinessScopeRequestIndirectRelations] = None,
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
        self.core_attribute_names = core_attribute_names
        # For the specified mode, pass 1 to 200 distinct core object IDs. For the ALL mode, pass an empty array or omit this parameter.
        self.core_object_ids = core_object_ids
        # The technical name of the core object type for the business scope.
        # 
        # This parameter is required.
        self.core_object_type = core_object_type
        # The directly associated analysis views. If omitted, this is processed as an empty list.
        self.direct_analysis_views = direct_analysis_views
        # The direct association configurations. If omitted, this is processed as an empty list.
        self.direct_relations = direct_relations
        # The current scope version. Pass 0 for the initial setup.
        # 
        # This parameter is required.
        self.expected_scope_version = expected_scope_version
        # The technical name of the published semantic graph.
        # 
        # This parameter is required.
        self.graph_name = graph_name
        # The indirect association configurations. If omitted, this is processed as an empty list.
        self.indirect_relations = indirect_relations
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
        if self.direct_analysis_views:
            for v1 in self.direct_analysis_views:
                 if v1:
                    v1.validate()
        if self.direct_relations:
            for v1 in self.direct_relations:
                 if v1:
                    v1.validate()
        if self.indirect_relations:
            for v1 in self.indirect_relations:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.app_token is not None:
            result['appToken'] = self.app_token

        if self.collaboration_group_id is not None:
            result['collaborationGroupId'] = self.collaboration_group_id

        if self.core_attribute_names is not None:
            result['coreAttributeNames'] = self.core_attribute_names

        if self.core_object_ids is not None:
            result['coreObjectIds'] = self.core_object_ids

        if self.core_object_type is not None:
            result['coreObjectType'] = self.core_object_type

        result['directAnalysisViews'] = []
        if self.direct_analysis_views is not None:
            for k1 in self.direct_analysis_views:
                result['directAnalysisViews'].append(k1.to_map() if k1 else None)

        result['directRelations'] = []
        if self.direct_relations is not None:
            for k1 in self.direct_relations:
                result['directRelations'].append(k1.to_map() if k1 else None)

        if self.expected_scope_version is not None:
            result['expectedScopeVersion'] = self.expected_scope_version

        if self.graph_name is not None:
            result['graphName'] = self.graph_name

        result['indirectRelations'] = []
        if self.indirect_relations is not None:
            for k1 in self.indirect_relations:
                result['indirectRelations'].append(k1.to_map() if k1 else None)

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
            self.core_attribute_names = m.get('coreAttributeNames')

        if m.get('coreObjectIds') is not None:
            self.core_object_ids = m.get('coreObjectIds')

        if m.get('coreObjectType') is not None:
            self.core_object_type = m.get('coreObjectType')

        self.direct_analysis_views = []
        if m.get('directAnalysisViews') is not None:
            for k1 in m.get('directAnalysisViews'):
                temp_model = main_models.SetCollaborationGroupBusinessScopeRequestDirectAnalysisViews()
                self.direct_analysis_views.append(temp_model.from_map(k1))

        self.direct_relations = []
        if m.get('directRelations') is not None:
            for k1 in m.get('directRelations'):
                temp_model = main_models.SetCollaborationGroupBusinessScopeRequestDirectRelations()
                self.direct_relations.append(temp_model.from_map(k1))

        if m.get('expectedScopeVersion') is not None:
            self.expected_scope_version = m.get('expectedScopeVersion')

        if m.get('graphName') is not None:
            self.graph_name = m.get('graphName')

        self.indirect_relations = []
        if m.get('indirectRelations') is not None:
            for k1 in m.get('indirectRelations'):
                temp_model = main_models.SetCollaborationGroupBusinessScopeRequestIndirectRelations()
                self.indirect_relations.append(temp_model.from_map(k1))

        if m.get('opsUserCode') is not None:
            self.ops_user_code = m.get('opsUserCode')

        if m.get('opsUserId') is not None:
            self.ops_user_id = m.get('opsUserId')

        if m.get('scopeMode') is not None:
            self.scope_mode = m.get('scopeMode')

        if m.get('tenantId') is not None:
            self.tenant_id = m.get('tenantId')

        return self

class SetCollaborationGroupBusinessScopeRequestIndirectRelations(DaraModel):
    def __init__(
        self,
        attribute_names: List[str] = None,
        relation_path: List[str] = None,
        target_object_type: str = None,
        via_object_type: str = None,
    ):
        # The technical names of the attributes that are allowed to be accessed for this target.
        # 
        # This parameter is required.
        self.attribute_names = attribute_names
        # The technical name of the two-hop relation starting from the core object and passing through an intermediate object.
        # 
        # This parameter is required.
        self.relation_path = relation_path
        # The technical name of the indirectly associated object type.
        self.target_object_type = target_object_type
        # The technical name of the intermediate object type that is selected for direct association.
        self.via_object_type = via_object_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.attribute_names is not None:
            result['attributeNames'] = self.attribute_names

        if self.relation_path is not None:
            result['relationPath'] = self.relation_path

        if self.target_object_type is not None:
            result['targetObjectType'] = self.target_object_type

        if self.via_object_type is not None:
            result['viaObjectType'] = self.via_object_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('attributeNames') is not None:
            self.attribute_names = m.get('attributeNames')

        if m.get('relationPath') is not None:
            self.relation_path = m.get('relationPath')

        if m.get('targetObjectType') is not None:
            self.target_object_type = m.get('targetObjectType')

        if m.get('viaObjectType') is not None:
            self.via_object_type = m.get('viaObjectType')

        return self

class SetCollaborationGroupBusinessScopeRequestDirectRelations(DaraModel):
    def __init__(
        self,
        attribute_names: List[str] = None,
        relation_path: List[str] = None,
        target_object_type: str = None,
    ):
        # The technical names of the attributes that are allowed to be accessed for this target.
        # 
        # This parameter is required.
        self.attribute_names = attribute_names
        # The technical name of the one-hop relation starting from the core object.
        # 
        # This parameter is required.
        self.relation_path = relation_path
        # The technical name of the directly associated object type.
        self.target_object_type = target_object_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.attribute_names is not None:
            result['attributeNames'] = self.attribute_names

        if self.relation_path is not None:
            result['relationPath'] = self.relation_path

        if self.target_object_type is not None:
            result['targetObjectType'] = self.target_object_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('attributeNames') is not None:
            self.attribute_names = m.get('attributeNames')

        if m.get('relationPath') is not None:
            self.relation_path = m.get('relationPath')

        if m.get('targetObjectType') is not None:
            self.target_object_type = m.get('targetObjectType')

        return self

class SetCollaborationGroupBusinessScopeRequestDirectAnalysisViews(DaraModel):
    def __init__(
        self,
        analysis_name: str = None,
        attribute_names: List[str] = None,
        relation_path: List[str] = None,
    ):
        # The technical name of the directly associated analysis view.
        self.analysis_name = analysis_name
        # The technical names of the attributes that are allowed to be accessed in this analysis view.
        # 
        # This parameter is required.
        self.attribute_names = attribute_names
        # The technical name of the one-hop relation path from the core object to the analysis view.
        # 
        # This parameter is required.
        self.relation_path = relation_path

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.analysis_name is not None:
            result['analysisName'] = self.analysis_name

        if self.attribute_names is not None:
            result['attributeNames'] = self.attribute_names

        if self.relation_path is not None:
            result['relationPath'] = self.relation_path

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('analysisName') is not None:
            self.analysis_name = m.get('analysisName')

        if m.get('attributeNames') is not None:
            self.attribute_names = m.get('attributeNames')

        if m.get('relationPath') is not None:
            self.relation_path = m.get('relationPath')

        return self

