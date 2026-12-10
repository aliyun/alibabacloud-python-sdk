# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_ats20261111 import models as main_models
from darabonba.model import DaraModel

class ListTestObjectFeaturesResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.ListTestObjectFeaturesResponseBodyData = None,
        request_id: str = None,
    ):
        # This parameter is required.
        self.data = data
        # This parameter is required.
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
            result['Data'] = self.data.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Data') is not None:
            temp_model = main_models.ListTestObjectFeaturesResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class ListTestObjectFeaturesResponseBodyData(DaraModel):
    def __init__(
        self,
        catalog_revision: int = None,
        feature_map_status: str = None,
        has_more: bool = None,
        items: List[main_models.ListTestObjectFeaturesResponseBodyDataItems] = None,
        max_results: int = None,
        modules: List[main_models.ListTestObjectFeaturesResponseBodyDataModules] = None,
        next_token: str = None,
    ):
        # This parameter is required.
        self.catalog_revision = catalog_revision
        # missing 表示对象尚无地图。current、stale、invalidated 表示已有地图的来源状态；empty、rebuild_required、unknown 分别表示空地图、需要重建、无法核验。
        # 
        # This parameter is required.
        self.feature_map_status = feature_map_status
        # This parameter is required.
        self.has_more = has_more
        # This parameter is required.
        self.items = items
        # 本页最多返回的条数，默认 20。
        # 
        # This parameter is required.
        self.max_results = max_results
        # This parameter is required.
        self.modules = modules
        # 同一 Action 和筛选条件下上一页返回的游标。
        self.next_token = next_token

    def validate(self):
        if self.items:
            for v1 in self.items:
                 if v1:
                    v1.validate()
        if self.modules:
            for v1 in self.modules:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.catalog_revision is not None:
            result['CatalogRevision'] = self.catalog_revision

        if self.feature_map_status is not None:
            result['FeatureMapStatus'] = self.feature_map_status

        if self.has_more is not None:
            result['HasMore'] = self.has_more

        result['Items'] = []
        if self.items is not None:
            for k1 in self.items:
                result['Items'].append(k1.to_map() if k1 else None)

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        result['Modules'] = []
        if self.modules is not None:
            for k1 in self.modules:
                result['Modules'].append(k1.to_map() if k1 else None)

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CatalogRevision') is not None:
            self.catalog_revision = m.get('CatalogRevision')

        if m.get('FeatureMapStatus') is not None:
            self.feature_map_status = m.get('FeatureMapStatus')

        if m.get('HasMore') is not None:
            self.has_more = m.get('HasMore')

        self.items = []
        if m.get('Items') is not None:
            for k1 in m.get('Items'):
                temp_model = main_models.ListTestObjectFeaturesResponseBodyDataItems()
                self.items.append(temp_model.from_map(k1))

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        self.modules = []
        if m.get('Modules') is not None:
            for k1 in m.get('Modules'):
                temp_model = main_models.ListTestObjectFeaturesResponseBodyDataModules()
                self.modules.append(temp_model.from_map(k1))

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        return self

class ListTestObjectFeaturesResponseBodyDataModules(DaraModel):
    def __init__(
        self,
        id: str = None,
        name: str = None,
        parent_module_id: str = None,
        position: int = None,
    ):
        # This parameter is required.
        self.id = id
        # This parameter is required.
        self.name = name
        self.parent_module_id = parent_module_id
        # This parameter is required.
        self.position = position

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.id is not None:
            result['Id'] = self.id

        if self.name is not None:
            result['Name'] = self.name

        if self.parent_module_id is not None:
            result['ParentModuleId'] = self.parent_module_id

        if self.position is not None:
            result['Position'] = self.position

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('ParentModuleId') is not None:
            self.parent_module_id = m.get('ParentModuleId')

        if m.get('Position') is not None:
            self.position = m.get('Position')

        return self

class ListTestObjectFeaturesResponseBodyDataItems(DaraModel):
    def __init__(
        self,
        description: str = None,
        id: str = None,
        module_id: str = None,
        name: str = None,
        position: int = None,
        revision: int = None,
        target_scope: main_models.ListTestObjectFeaturesResponseBodyDataItemsTargetScope = None,
    ):
        self.description = description
        # This parameter is required.
        self.id = id
        # 功能目录中的模块 UUID。
        # 
        # This parameter is required.
        self.module_id = module_id
        # This parameter is required.
        self.name = name
        # This parameter is required.
        self.position = position
        # This parameter is required.
        self.revision = revision
        # 当前对象目标类型下的功能适用范围。
        # 
        # This parameter is required.
        self.target_scope = target_scope

    def validate(self):
        if self.target_scope:
            self.target_scope.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.description is not None:
            result['Description'] = self.description

        if self.id is not None:
            result['Id'] = self.id

        if self.module_id is not None:
            result['ModuleId'] = self.module_id

        if self.name is not None:
            result['Name'] = self.name

        if self.position is not None:
            result['Position'] = self.position

        if self.revision is not None:
            result['Revision'] = self.revision

        if self.target_scope is not None:
            result['TargetScope'] = self.target_scope.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('ModuleId') is not None:
            self.module_id = m.get('ModuleId')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Position') is not None:
            self.position = m.get('Position')

        if m.get('Revision') is not None:
            self.revision = m.get('Revision')

        if m.get('TargetScope') is not None:
            temp_model = main_models.ListTestObjectFeaturesResponseBodyDataItemsTargetScope()
            self.target_scope = temp_model.from_map(m.get('TargetScope'))

        return self

class ListTestObjectFeaturesResponseBodyDataItemsTargetScope(DaraModel):
    def __init__(
        self,
        apis: List[main_models.ListTestObjectFeaturesResponseBodyDataItemsTargetScopeApis] = None,
        config_ids: List[str] = None,
        scenarios: List[main_models.ListTestObjectFeaturesResponseBodyDataItemsTargetScopeScenarios] = None,
        target_ids: List[str] = None,
    ):
        self.apis = apis
        self.config_ids = config_ids
        self.scenarios = scenarios
        self.target_ids = target_ids

    def validate(self):
        if self.apis:
            for v1 in self.apis:
                 if v1:
                    v1.validate()
        if self.scenarios:
            for v1 in self.scenarios:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Apis'] = []
        if self.apis is not None:
            for k1 in self.apis:
                result['Apis'].append(k1.to_map() if k1 else None)

        if self.config_ids is not None:
            result['ConfigIds'] = self.config_ids

        result['Scenarios'] = []
        if self.scenarios is not None:
            for k1 in self.scenarios:
                result['Scenarios'].append(k1.to_map() if k1 else None)

        if self.target_ids is not None:
            result['TargetIds'] = self.target_ids

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.apis = []
        if m.get('Apis') is not None:
            for k1 in m.get('Apis'):
                temp_model = main_models.ListTestObjectFeaturesResponseBodyDataItemsTargetScopeApis()
                self.apis.append(temp_model.from_map(k1))

        if m.get('ConfigIds') is not None:
            self.config_ids = m.get('ConfigIds')

        self.scenarios = []
        if m.get('Scenarios') is not None:
            for k1 in m.get('Scenarios'):
                temp_model = main_models.ListTestObjectFeaturesResponseBodyDataItemsTargetScopeScenarios()
                self.scenarios.append(temp_model.from_map(k1))

        if m.get('TargetIds') is not None:
            self.target_ids = m.get('TargetIds')

        return self

class ListTestObjectFeaturesResponseBodyDataItemsTargetScopeScenarios(DaraModel):
    def __init__(
        self,
        constraints: List[str] = None,
        expected: str = None,
        id: str = None,
        name: str = None,
        operations: List[main_models.ListTestObjectFeaturesResponseBodyDataItemsTargetScopeScenariosOperations] = None,
        required_assertions: List[str] = None,
    ):
        self.constraints = constraints
        self.expected = expected
        # This parameter is required.
        self.id = id
        # This parameter is required.
        self.name = name
        self.operations = operations
        self.required_assertions = required_assertions

    def validate(self):
        if self.operations:
            for v1 in self.operations:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.constraints is not None:
            result['Constraints'] = self.constraints

        if self.expected is not None:
            result['Expected'] = self.expected

        if self.id is not None:
            result['Id'] = self.id

        if self.name is not None:
            result['Name'] = self.name

        result['Operations'] = []
        if self.operations is not None:
            for k1 in self.operations:
                result['Operations'].append(k1.to_map() if k1 else None)

        if self.required_assertions is not None:
            result['RequiredAssertions'] = self.required_assertions

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Constraints') is not None:
            self.constraints = m.get('Constraints')

        if m.get('Expected') is not None:
            self.expected = m.get('Expected')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        self.operations = []
        if m.get('Operations') is not None:
            for k1 in m.get('Operations'):
                temp_model = main_models.ListTestObjectFeaturesResponseBodyDataItemsTargetScopeScenariosOperations()
                self.operations.append(temp_model.from_map(k1))

        if m.get('RequiredAssertions') is not None:
            self.required_assertions = m.get('RequiredAssertions')

        return self

class ListTestObjectFeaturesResponseBodyDataItemsTargetScopeScenariosOperations(DaraModel):
    def __init__(
        self,
        access_config_key: str = None,
        config_id: str = None,
        documented_only: bool = None,
        method: str = None,
        operation_id: str = None,
        path: str = None,
        target_id: str = None,
    ):
        self.access_config_key = access_config_key
        self.config_id = config_id
        self.documented_only = documented_only
        # This parameter is required.
        self.method = method
        self.operation_id = operation_id
        # This parameter is required.
        self.path = path
        # 对象下活动测试目标 UUID。
        self.target_id = target_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.access_config_key is not None:
            result['AccessConfigKey'] = self.access_config_key

        if self.config_id is not None:
            result['ConfigId'] = self.config_id

        if self.documented_only is not None:
            result['DocumentedOnly'] = self.documented_only

        if self.method is not None:
            result['Method'] = self.method

        if self.operation_id is not None:
            result['OperationId'] = self.operation_id

        if self.path is not None:
            result['Path'] = self.path

        if self.target_id is not None:
            result['TargetId'] = self.target_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccessConfigKey') is not None:
            self.access_config_key = m.get('AccessConfigKey')

        if m.get('ConfigId') is not None:
            self.config_id = m.get('ConfigId')

        if m.get('DocumentedOnly') is not None:
            self.documented_only = m.get('DocumentedOnly')

        if m.get('Method') is not None:
            self.method = m.get('Method')

        if m.get('OperationId') is not None:
            self.operation_id = m.get('OperationId')

        if m.get('Path') is not None:
            self.path = m.get('Path')

        if m.get('TargetId') is not None:
            self.target_id = m.get('TargetId')

        return self

class ListTestObjectFeaturesResponseBodyDataItemsTargetScopeApis(DaraModel):
    def __init__(
        self,
        access_config_key: str = None,
        config_id: str = None,
        documented_only: bool = None,
        method: str = None,
        operation_id: str = None,
        path: str = None,
        target_id: str = None,
    ):
        self.access_config_key = access_config_key
        self.config_id = config_id
        self.documented_only = documented_only
        # This parameter is required.
        self.method = method
        self.operation_id = operation_id
        # This parameter is required.
        self.path = path
        # 对象下活动测试目标 UUID。
        self.target_id = target_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.access_config_key is not None:
            result['AccessConfigKey'] = self.access_config_key

        if self.config_id is not None:
            result['ConfigId'] = self.config_id

        if self.documented_only is not None:
            result['DocumentedOnly'] = self.documented_only

        if self.method is not None:
            result['Method'] = self.method

        if self.operation_id is not None:
            result['OperationId'] = self.operation_id

        if self.path is not None:
            result['Path'] = self.path

        if self.target_id is not None:
            result['TargetId'] = self.target_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccessConfigKey') is not None:
            self.access_config_key = m.get('AccessConfigKey')

        if m.get('ConfigId') is not None:
            self.config_id = m.get('ConfigId')

        if m.get('DocumentedOnly') is not None:
            self.documented_only = m.get('DocumentedOnly')

        if m.get('Method') is not None:
            self.method = m.get('Method')

        if m.get('OperationId') is not None:
            self.operation_id = m.get('OperationId')

        if m.get('Path') is not None:
            self.path = m.get('Path')

        if m.get('TargetId') is not None:
            self.target_id = m.get('TargetId')

        return self

