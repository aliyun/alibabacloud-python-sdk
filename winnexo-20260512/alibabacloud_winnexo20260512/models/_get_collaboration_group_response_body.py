# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_winnexo20260512 import models as main_models
from darabonba.model import DaraModel

class GetCollaborationGroupResponseBody(DaraModel):
    def __init__(
        self,
        agent_names: List[str] = None,
        business_scope: main_models.GetCollaborationGroupResponseBodyBusinessScope = None,
        code: str = None,
        collaboration_group_id: str = None,
        goal: str = None,
        message: str = None,
        name: str = None,
        request_id: str = None,
        scope_version: int = None,
        version: int = None,
    ):
        # The complete list of technical names of digital workers in the current workspace.
        self.agent_names = agent_names
        # The visible business scope configuration. This value is null if the scope is not configured.
        self.business_scope = business_scope
        # The business status code. A string value of 200 is returned upon success. For failures, use the error code to identify the cause.
        self.code = code
        # The ID of the collaboration workspace, such as cg_123456.
        self.collaboration_group_id = collaboration_group_id
        # The goal of the current workspace. This value is empty if the goal is not set.
        self.goal = goal
        # The description of the business execution result. In case of failure, it includes a description to help the caller locate the cause.
        self.message = message
        # The name of the current workspace.
        self.name = name
        # The tracking ID of the request, which is used to troubleshoot call issues.
        self.request_id = request_id
        # The current version of the scope configuration. The value is 0 if the scope is not configured.
        self.scope_version = scope_version
        # The optimistic lock version of the workspace main table.
        self.version = version

    def validate(self):
        if self.business_scope:
            self.business_scope.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.agent_names is not None:
            result['agentNames'] = self.agent_names

        if self.business_scope is not None:
            result['businessScope'] = self.business_scope.to_map()

        if self.code is not None:
            result['code'] = self.code

        if self.collaboration_group_id is not None:
            result['collaborationGroupId'] = self.collaboration_group_id

        if self.goal is not None:
            result['goal'] = self.goal

        if self.message is not None:
            result['message'] = self.message

        if self.name is not None:
            result['name'] = self.name

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.scope_version is not None:
            result['scopeVersion'] = self.scope_version

        if self.version is not None:
            result['version'] = self.version

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('agentNames') is not None:
            self.agent_names = m.get('agentNames')

        if m.get('businessScope') is not None:
            temp_model = main_models.GetCollaborationGroupResponseBodyBusinessScope()
            self.business_scope = temp_model.from_map(m.get('businessScope'))

        if m.get('code') is not None:
            self.code = m.get('code')

        if m.get('collaborationGroupId') is not None:
            self.collaboration_group_id = m.get('collaborationGroupId')

        if m.get('goal') is not None:
            self.goal = m.get('goal')

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('scopeVersion') is not None:
            self.scope_version = m.get('scopeVersion')

        if m.get('version') is not None:
            self.version = m.get('version')

        return self

class GetCollaborationGroupResponseBodyBusinessScope(DaraModel):
    def __init__(
        self,
        core_attribute_names: List[str] = None,
        core_object_ids: List[str] = None,
        core_object_type: str = None,
        direct_analysis_views: List[main_models.GetCollaborationGroupResponseBodyBusinessScopeDirectAnalysisViews] = None,
        direct_relations: List[main_models.GetCollaborationGroupResponseBodyBusinessScopeDirectRelations] = None,
        graph_name: str = None,
        indirect_relations: List[main_models.GetCollaborationGroupResponseBodyBusinessScopeIndirectRelations] = None,
        is_complete: bool = None,
        mapping_status: str = None,
        scope_mode: str = None,
    ):
        # The whitelist of technical names for the attributes of the core object.
        self.core_attribute_names = core_attribute_names
        # In SPECIFIED mode, pass 1 to 200 distinct core object IDs. In ALL mode, pass an empty array or omit this parameter.
        self.core_object_ids = core_object_ids
        # The technical name of the core object type for the business scope.
        self.core_object_type = core_object_type
        # The directly associated analysis views. If omitted, it is treated as an empty list.
        self.direct_analysis_views = direct_analysis_views
        # The direct association configuration. If omitted, it is treated as an empty list.
        self.direct_relations = direct_relations
        # The technical name of the published semantic graph.
        self.graph_name = graph_name
        # The indirect association configuration. If omitted, it is treated as an empty list.
        self.indirect_relations = indirect_relations
        # Indicates whether the scope can be fully read back. This can be used to construct a full save request.
        self.is_complete = is_complete
        # The permission mapping status of the current configuration.
        self.mapping_status = mapping_status
        # The scope mode. SPECIFIED indicates specified objects, and ALL indicates dynamically selecting all objects.
        self.scope_mode = scope_mode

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

        if self.graph_name is not None:
            result['graphName'] = self.graph_name

        result['indirectRelations'] = []
        if self.indirect_relations is not None:
            for k1 in self.indirect_relations:
                result['indirectRelations'].append(k1.to_map() if k1 else None)

        if self.is_complete is not None:
            result['isComplete'] = self.is_complete

        if self.mapping_status is not None:
            result['mappingStatus'] = self.mapping_status

        if self.scope_mode is not None:
            result['scopeMode'] = self.scope_mode

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('coreAttributeNames') is not None:
            self.core_attribute_names = m.get('coreAttributeNames')

        if m.get('coreObjectIds') is not None:
            self.core_object_ids = m.get('coreObjectIds')

        if m.get('coreObjectType') is not None:
            self.core_object_type = m.get('coreObjectType')

        self.direct_analysis_views = []
        if m.get('directAnalysisViews') is not None:
            for k1 in m.get('directAnalysisViews'):
                temp_model = main_models.GetCollaborationGroupResponseBodyBusinessScopeDirectAnalysisViews()
                self.direct_analysis_views.append(temp_model.from_map(k1))

        self.direct_relations = []
        if m.get('directRelations') is not None:
            for k1 in m.get('directRelations'):
                temp_model = main_models.GetCollaborationGroupResponseBodyBusinessScopeDirectRelations()
                self.direct_relations.append(temp_model.from_map(k1))

        if m.get('graphName') is not None:
            self.graph_name = m.get('graphName')

        self.indirect_relations = []
        if m.get('indirectRelations') is not None:
            for k1 in m.get('indirectRelations'):
                temp_model = main_models.GetCollaborationGroupResponseBodyBusinessScopeIndirectRelations()
                self.indirect_relations.append(temp_model.from_map(k1))

        if m.get('isComplete') is not None:
            self.is_complete = m.get('isComplete')

        if m.get('mappingStatus') is not None:
            self.mapping_status = m.get('mappingStatus')

        if m.get('scopeMode') is not None:
            self.scope_mode = m.get('scopeMode')

        return self

class GetCollaborationGroupResponseBodyBusinessScopeIndirectRelations(DaraModel):
    def __init__(
        self,
        attribute_names: List[str] = None,
        relation_path: List[str] = None,
        target_object_type: str = None,
        via_object_type: str = None,
    ):
        # The technical names of the attributes that are allowed to be accessed for this target.
        self.attribute_names = attribute_names
        # The technical name of the two-hop relationship starting from the core object and passing through an intermediate object.
        self.relation_path = relation_path
        # The technical name of the indirectly associated object type.
        self.target_object_type = target_object_type
        # The technical name of the intermediate object type that has been selected for direct association.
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

class GetCollaborationGroupResponseBodyBusinessScopeDirectRelations(DaraModel):
    def __init__(
        self,
        attribute_names: List[str] = None,
        relation_path: List[str] = None,
        target_object_type: str = None,
    ):
        # The technical names of the attributes that are allowed to be accessed for this target.
        self.attribute_names = attribute_names
        # The technical name of the one-hop relationship starting from the core object.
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

class GetCollaborationGroupResponseBodyBusinessScopeDirectAnalysisViews(DaraModel):
    def __init__(
        self,
        analysis_name: str = None,
        attribute_names: List[str] = None,
        relation_path: List[str] = None,
    ):
        # The technical name of the directly associated analysis view.
        self.analysis_name = analysis_name
        # The technical names of the attributes that are allowed to be accessed in this analysis view.
        self.attribute_names = attribute_names
        # The technical name of the one-hop relationship from the core object to the analysis view.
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

