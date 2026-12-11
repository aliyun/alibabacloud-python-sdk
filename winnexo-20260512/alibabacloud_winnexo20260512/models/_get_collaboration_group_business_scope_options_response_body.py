# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_winnexo20260512 import models as main_models
from darabonba.model import DaraModel

class GetCollaborationGroupBusinessScopeOptionsResponseBody(DaraModel):
    def __init__(
        self,
        attribute_options: List[main_models.GetCollaborationGroupBusinessScopeOptionsResponseBodyAttributeOptions] = None,
        code: str = None,
        direct_analysis_views: List[main_models.GetCollaborationGroupBusinessScopeOptionsResponseBodyDirectAnalysisViews] = None,
        direct_relations: List[main_models.GetCollaborationGroupBusinessScopeOptionsResponseBodyDirectRelations] = None,
        graphs: List[main_models.GetCollaborationGroupBusinessScopeOptionsResponseBodyGraphs] = None,
        indirect_relations: List[main_models.GetCollaborationGroupBusinessScopeOptionsResponseBodyIndirectRelations] = None,
        message: str = None,
        object_types: List[main_models.GetCollaborationGroupBusinessScopeOptionsResponseBodyObjectTypes] = None,
        request_id: str = None,
    ):
        # The attribute candidates for the core object, selected direct relations, two-hop relations, and analysis views.
        self.attribute_options = attribute_options
        # The business execution status code. The value is 200 if the call is successful.
        self.code = code
        # The analysis view candidates directly related to the core object.
        self.direct_analysis_views = direct_analysis_views
        # The one-level direct relation candidates of the core object.
        self.direct_relations = direct_relations
        # The graphs that can be configured by the current administrator.
        self.graphs = graphs
        # The two-hop candidates of the selected direct relations that can be further expanded.
        self.indirect_relations = indirect_relations
        # The business result description. It contains the error message if the call fails.
        self.message = message
        # The candidates that can be used as core object types.
        self.object_types = object_types
        # The tracking ID of the request.
        self.request_id = request_id

    def validate(self):
        if self.attribute_options:
            for v1 in self.attribute_options:
                 if v1:
                    v1.validate()
        if self.direct_analysis_views:
            for v1 in self.direct_analysis_views:
                 if v1:
                    v1.validate()
        if self.direct_relations:
            for v1 in self.direct_relations:
                 if v1:
                    v1.validate()
        if self.graphs:
            for v1 in self.graphs:
                 if v1:
                    v1.validate()
        if self.indirect_relations:
            for v1 in self.indirect_relations:
                 if v1:
                    v1.validate()
        if self.object_types:
            for v1 in self.object_types:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['attributeOptions'] = []
        if self.attribute_options is not None:
            for k1 in self.attribute_options:
                result['attributeOptions'].append(k1.to_map() if k1 else None)

        if self.code is not None:
            result['code'] = self.code

        result['directAnalysisViews'] = []
        if self.direct_analysis_views is not None:
            for k1 in self.direct_analysis_views:
                result['directAnalysisViews'].append(k1.to_map() if k1 else None)

        result['directRelations'] = []
        if self.direct_relations is not None:
            for k1 in self.direct_relations:
                result['directRelations'].append(k1.to_map() if k1 else None)

        result['graphs'] = []
        if self.graphs is not None:
            for k1 in self.graphs:
                result['graphs'].append(k1.to_map() if k1 else None)

        result['indirectRelations'] = []
        if self.indirect_relations is not None:
            for k1 in self.indirect_relations:
                result['indirectRelations'].append(k1.to_map() if k1 else None)

        if self.message is not None:
            result['message'] = self.message

        result['objectTypes'] = []
        if self.object_types is not None:
            for k1 in self.object_types:
                result['objectTypes'].append(k1.to_map() if k1 else None)

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.attribute_options = []
        if m.get('attributeOptions') is not None:
            for k1 in m.get('attributeOptions'):
                temp_model = main_models.GetCollaborationGroupBusinessScopeOptionsResponseBodyAttributeOptions()
                self.attribute_options.append(temp_model.from_map(k1))

        if m.get('code') is not None:
            self.code = m.get('code')

        self.direct_analysis_views = []
        if m.get('directAnalysisViews') is not None:
            for k1 in m.get('directAnalysisViews'):
                temp_model = main_models.GetCollaborationGroupBusinessScopeOptionsResponseBodyDirectAnalysisViews()
                self.direct_analysis_views.append(temp_model.from_map(k1))

        self.direct_relations = []
        if m.get('directRelations') is not None:
            for k1 in m.get('directRelations'):
                temp_model = main_models.GetCollaborationGroupBusinessScopeOptionsResponseBodyDirectRelations()
                self.direct_relations.append(temp_model.from_map(k1))

        self.graphs = []
        if m.get('graphs') is not None:
            for k1 in m.get('graphs'):
                temp_model = main_models.GetCollaborationGroupBusinessScopeOptionsResponseBodyGraphs()
                self.graphs.append(temp_model.from_map(k1))

        self.indirect_relations = []
        if m.get('indirectRelations') is not None:
            for k1 in m.get('indirectRelations'):
                temp_model = main_models.GetCollaborationGroupBusinessScopeOptionsResponseBodyIndirectRelations()
                self.indirect_relations.append(temp_model.from_map(k1))

        if m.get('message') is not None:
            self.message = m.get('message')

        self.object_types = []
        if m.get('objectTypes') is not None:
            for k1 in m.get('objectTypes'):
                temp_model = main_models.GetCollaborationGroupBusinessScopeOptionsResponseBodyObjectTypes()
                self.object_types.append(temp_model.from_map(k1))

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

class GetCollaborationGroupBusinessScopeOptionsResponseBodyObjectTypes(DaraModel):
    def __init__(
        self,
        all_disabled_reason: str = None,
        can_select_all: bool = None,
        display_name: str = None,
        name: str = None,
    ):
        # The prompt when all data cannot be selected. The value is null if all data can be selected.
        self.all_disabled_reason = all_disabled_reason
        # Specifies whether you have permissions on all data of the object type.
        self.can_select_all = can_select_all
        # The display name of the object type.
        self.display_name = display_name
        # The technical name of the object type.
        self.name = name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.all_disabled_reason is not None:
            result['allDisabledReason'] = self.all_disabled_reason

        if self.can_select_all is not None:
            result['canSelectAll'] = self.can_select_all

        if self.display_name is not None:
            result['displayName'] = self.display_name

        if self.name is not None:
            result['name'] = self.name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('allDisabledReason') is not None:
            self.all_disabled_reason = m.get('allDisabledReason')

        if m.get('canSelectAll') is not None:
            self.can_select_all = m.get('canSelectAll')

        if m.get('displayName') is not None:
            self.display_name = m.get('displayName')

        if m.get('name') is not None:
            self.name = m.get('name')

        return self

class GetCollaborationGroupBusinessScopeOptionsResponseBodyIndirectRelations(DaraModel):
    def __init__(
        self,
        display_name: str = None,
        relation_path: List[str] = None,
        target_object_type: str = None,
        via_object_type: str = None,
    ):
        # The display name of the relation.
        self.display_name = display_name
        # The technical name path of the two-hop relation starting from the core object.
        self.relation_path = relation_path
        # The technical name of the related object type.
        self.target_object_type = target_object_type
        # The selected direct relation object type that the two-hop path passes through.
        self.via_object_type = via_object_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.display_name is not None:
            result['displayName'] = self.display_name

        if self.relation_path is not None:
            result['relationPath'] = self.relation_path

        if self.target_object_type is not None:
            result['targetObjectType'] = self.target_object_type

        if self.via_object_type is not None:
            result['viaObjectType'] = self.via_object_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('displayName') is not None:
            self.display_name = m.get('displayName')

        if m.get('relationPath') is not None:
            self.relation_path = m.get('relationPath')

        if m.get('targetObjectType') is not None:
            self.target_object_type = m.get('targetObjectType')

        if m.get('viaObjectType') is not None:
            self.via_object_type = m.get('viaObjectType')

        return self

class GetCollaborationGroupBusinessScopeOptionsResponseBodyGraphs(DaraModel):
    def __init__(
        self,
        display_name: str = None,
        graph_name: str = None,
    ):
        # The display name of the graph.
        self.display_name = display_name
        # The technical name of the graph.
        self.graph_name = graph_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.display_name is not None:
            result['displayName'] = self.display_name

        if self.graph_name is not None:
            result['graphName'] = self.graph_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('displayName') is not None:
            self.display_name = m.get('displayName')

        if m.get('graphName') is not None:
            self.graph_name = m.get('graphName')

        return self

class GetCollaborationGroupBusinessScopeOptionsResponseBodyDirectRelations(DaraModel):
    def __init__(
        self,
        display_name: str = None,
        relation_path: List[str] = None,
        target_object_type: str = None,
    ):
        # The display name of the relation.
        self.display_name = display_name
        # The technical name path of the one-hop relation starting from the core object.
        self.relation_path = relation_path
        # The technical name of the related object type.
        self.target_object_type = target_object_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.display_name is not None:
            result['displayName'] = self.display_name

        if self.relation_path is not None:
            result['relationPath'] = self.relation_path

        if self.target_object_type is not None:
            result['targetObjectType'] = self.target_object_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('displayName') is not None:
            self.display_name = m.get('displayName')

        if m.get('relationPath') is not None:
            self.relation_path = m.get('relationPath')

        if m.get('targetObjectType') is not None:
            self.target_object_type = m.get('targetObjectType')

        return self

class GetCollaborationGroupBusinessScopeOptionsResponseBodyDirectAnalysisViews(DaraModel):
    def __init__(
        self,
        analysis_name: str = None,
        display_name: str = None,
        relation_path: List[str] = None,
    ):
        # The technical name of the analysis view.
        self.analysis_name = analysis_name
        # The display name of the analysis view.
        self.display_name = display_name
        # The technical name path of the relation from the core object to the analysis view.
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

        if self.display_name is not None:
            result['displayName'] = self.display_name

        if self.relation_path is not None:
            result['relationPath'] = self.relation_path

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('analysisName') is not None:
            self.analysis_name = m.get('analysisName')

        if m.get('displayName') is not None:
            self.display_name = m.get('displayName')

        if m.get('relationPath') is not None:
            self.relation_path = m.get('relationPath')

        return self

class GetCollaborationGroupBusinessScopeOptionsResponseBodyAttributeOptions(DaraModel):
    def __init__(
        self,
        attributes: List[main_models.GetCollaborationGroupBusinessScopeOptionsResponseBodyAttributeOptionsAttributes] = None,
        forbidden_count: int = None,
        selected_attribute_names: List[str] = None,
        selected_count: int = None,
        target_display_name: str = None,
        target_kind: str = None,
        target_name: str = None,
        total_count: int = None,
    ):
        # The attribute candidates for the target.
        self.attributes = attributes
        # The number of attributes for which you do not have read permissions.
        self.forbidden_count = forbidden_count
        # The default selected attributes. If a configuration is saved, this is the whitelist. If no configuration is saved, this includes all readable attributes.
        self.selected_attribute_names = selected_attribute_names
        # The number of selected attributes.
        self.selected_count = selected_count
        # The display name of the target.
        self.target_display_name = target_display_name
        # The target type. Valid values: object_type and analysis.
        self.target_kind = target_kind
        # The technical name of the target.
        self.target_name = target_name
        # The total number of attributes.
        self.total_count = total_count

    def validate(self):
        if self.attributes:
            for v1 in self.attributes:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['attributes'] = []
        if self.attributes is not None:
            for k1 in self.attributes:
                result['attributes'].append(k1.to_map() if k1 else None)

        if self.forbidden_count is not None:
            result['forbiddenCount'] = self.forbidden_count

        if self.selected_attribute_names is not None:
            result['selectedAttributeNames'] = self.selected_attribute_names

        if self.selected_count is not None:
            result['selectedCount'] = self.selected_count

        if self.target_display_name is not None:
            result['targetDisplayName'] = self.target_display_name

        if self.target_kind is not None:
            result['targetKind'] = self.target_kind

        if self.target_name is not None:
            result['targetName'] = self.target_name

        if self.total_count is not None:
            result['totalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.attributes = []
        if m.get('attributes') is not None:
            for k1 in m.get('attributes'):
                temp_model = main_models.GetCollaborationGroupBusinessScopeOptionsResponseBodyAttributeOptionsAttributes()
                self.attributes.append(temp_model.from_map(k1))

        if m.get('forbiddenCount') is not None:
            self.forbidden_count = m.get('forbiddenCount')

        if m.get('selectedAttributeNames') is not None:
            self.selected_attribute_names = m.get('selectedAttributeNames')

        if m.get('selectedCount') is not None:
            self.selected_count = m.get('selectedCount')

        if m.get('targetDisplayName') is not None:
            self.target_display_name = m.get('targetDisplayName')

        if m.get('targetKind') is not None:
            self.target_kind = m.get('targetKind')

        if m.get('targetName') is not None:
            self.target_name = m.get('targetName')

        if m.get('totalCount') is not None:
            self.total_count = m.get('totalCount')

        return self

class GetCollaborationGroupBusinessScopeOptionsResponseBodyAttributeOptionsAttributes(DaraModel):
    def __init__(
        self,
        disabled_reason: str = None,
        display_name: str = None,
        name: str = None,
        readable: bool = None,
    ):
        # The reason why the attribute cannot be selected. The value is null if the attribute is readable.
        self.disabled_reason = disabled_reason
        # The display name of the attribute.
        self.display_name = display_name
        # The technical name of the attribute.
        self.name = name
        # Specifies whether the current administrator has read permissions on the attribute.
        self.readable = readable

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.disabled_reason is not None:
            result['disabledReason'] = self.disabled_reason

        if self.display_name is not None:
            result['displayName'] = self.display_name

        if self.name is not None:
            result['name'] = self.name

        if self.readable is not None:
            result['readable'] = self.readable

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('disabledReason') is not None:
            self.disabled_reason = m.get('disabledReason')

        if m.get('displayName') is not None:
            self.display_name = m.get('displayName')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('readable') is not None:
            self.readable = m.get('readable')

        return self

