# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Any, Dict

from alibabacloud_ats20261111 import models as main_models
from darabonba.model import DaraModel

class GetTestObjectCaseResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.GetTestObjectCaseResponseBodyData = None,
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
            temp_model = main_models.GetTestObjectCaseResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class GetTestObjectCaseResponseBodyData(DaraModel):
    def __init__(
        self,
        case_ref: main_models.GetTestObjectCaseResponseBodyDataCaseRef = None,
        content: main_models.GetTestObjectCaseResponseBodyDataContent = None,
        description: str = None,
        design_features: List[main_models.GetTestObjectCaseResponseBodyDataDesignFeatures] = None,
        enabled: bool = None,
        name: str = None,
        priority: str = None,
        type: str = None,
    ):
        # 该固定用例版本的已验证引用。
        # 
        # This parameter is required.
        self.case_ref = case_ref
        # This parameter is required.
        self.content = content
        # This parameter is required.
        self.description = description
        # 该固定版本已记录的功能设计关联，空数组表示无可见关联。
        # 
        # This parameter is required.
        self.design_features = design_features
        # This parameter is required.
        self.enabled = enabled
        # This parameter is required.
        self.name = name
        # This parameter is required.
        self.priority = priority
        # This parameter is required.
        self.type = type

    def validate(self):
        if self.case_ref:
            self.case_ref.validate()
        if self.content:
            self.content.validate()
        if self.design_features:
            for v1 in self.design_features:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.case_ref is not None:
            result['CaseRef'] = self.case_ref.to_map()

        if self.content is not None:
            result['Content'] = self.content.to_map()

        if self.description is not None:
            result['Description'] = self.description

        result['DesignFeatures'] = []
        if self.design_features is not None:
            for k1 in self.design_features:
                result['DesignFeatures'].append(k1.to_map() if k1 else None)

        if self.enabled is not None:
            result['Enabled'] = self.enabled

        if self.name is not None:
            result['Name'] = self.name

        if self.priority is not None:
            result['Priority'] = self.priority

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CaseRef') is not None:
            temp_model = main_models.GetTestObjectCaseResponseBodyDataCaseRef()
            self.case_ref = temp_model.from_map(m.get('CaseRef'))

        if m.get('Content') is not None:
            temp_model = main_models.GetTestObjectCaseResponseBodyDataContent()
            self.content = temp_model.from_map(m.get('Content'))

        if m.get('Description') is not None:
            self.description = m.get('Description')

        self.design_features = []
        if m.get('DesignFeatures') is not None:
            for k1 in m.get('DesignFeatures'):
                temp_model = main_models.GetTestObjectCaseResponseBodyDataDesignFeatures()
                self.design_features.append(temp_model.from_map(k1))

        if m.get('Enabled') is not None:
            self.enabled = m.get('Enabled')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Priority') is not None:
            self.priority = m.get('Priority')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

class GetTestObjectCaseResponseBodyDataDesignFeatures(DaraModel):
    def __init__(
        self,
        current_module_id: str = None,
        feature_id: str = None,
        relation_source: str = None,
    ):
        # 功能目前所在的模块，归档时省略。
        self.current_module_id = current_module_id
        # 功能目录中的真实功能 UUID。
        # 
        # This parameter is required.
        self.feature_id = feature_id
        # 用例版本与功能的显式关联来源。
        # 
        # This parameter is required.
        self.relation_source = relation_source

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.current_module_id is not None:
            result['CurrentModuleId'] = self.current_module_id

        if self.feature_id is not None:
            result['FeatureId'] = self.feature_id

        if self.relation_source is not None:
            result['RelationSource'] = self.relation_source

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CurrentModuleId') is not None:
            self.current_module_id = m.get('CurrentModuleId')

        if m.get('FeatureId') is not None:
            self.feature_id = m.get('FeatureId')

        if m.get('RelationSource') is not None:
            self.relation_source = m.get('RelationSource')

        return self

class GetTestObjectCaseResponseBodyDataContent(DaraModel):
    def __init__(
        self,
        expect: Any = None,
        input: Any = None,
        parameters: Dict[str, Any] = None,
        script_refs: List[str] = None,
        steps: List[Dict[str, Any]] = None,
        unit_tests: List[Dict[str, Any]] = None,
    ):
        self.expect = expect
        self.input = input
        # This parameter is required.
        self.parameters = parameters
        # 用例正文内的相对脚本引用。
        # 
        # This parameter is required.
        self.script_refs = script_refs
        # This parameter is required.
        self.steps = steps
        # This parameter is required.
        self.unit_tests = unit_tests

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.expect is not None:
            result['Expect'] = self.expect

        if self.input is not None:
            result['Input'] = self.input

        if self.parameters is not None:
            result['Parameters'] = self.parameters

        if self.script_refs is not None:
            result['ScriptRefs'] = self.script_refs

        if self.steps is not None:
            result['Steps'] = self.steps

        if self.unit_tests is not None:
            result['UnitTests'] = self.unit_tests

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Expect') is not None:
            self.expect = m.get('Expect')

        if m.get('Input') is not None:
            self.input = m.get('Input')

        if m.get('Parameters') is not None:
            self.parameters = m.get('Parameters')

        if m.get('ScriptRefs') is not None:
            self.script_refs = m.get('ScriptRefs')

        if m.get('Steps') is not None:
            self.steps = m.get('Steps')

        if m.get('UnitTests') is not None:
            self.unit_tests = m.get('UnitTests')

        return self

class GetTestObjectCaseResponseBodyDataCaseRef(DaraModel):
    def __init__(
        self,
        case_id: int = None,
        case_version: int = None,
        content_digest: str = None,
        git_commit: str = None,
        git_path: str = None,
        workspace_id: str = None,
    ):
        # 对象管理用例的数值 ID。
        # 
        # This parameter is required.
        self.case_id = case_id
        # 不可变用例版本号。
        # 
        # This parameter is required.
        self.case_version = case_version
        # 该用例版本的 SHA-256 内容摘要。
        # 
        # This parameter is required.
        self.content_digest = content_digest
        # 保存用例正文的固定 Git 提交。
        # 
        # This parameter is required.
        self.git_commit = git_commit
        # This parameter is required.
        self.git_path = git_path
        # 已授权工作空间 UUID。
        # 
        # This parameter is required.
        self.workspace_id = workspace_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.case_id is not None:
            result['CaseId'] = self.case_id

        if self.case_version is not None:
            result['CaseVersion'] = self.case_version

        if self.content_digest is not None:
            result['ContentDigest'] = self.content_digest

        if self.git_commit is not None:
            result['GitCommit'] = self.git_commit

        if self.git_path is not None:
            result['GitPath'] = self.git_path

        if self.workspace_id is not None:
            result['WorkspaceId'] = self.workspace_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CaseId') is not None:
            self.case_id = m.get('CaseId')

        if m.get('CaseVersion') is not None:
            self.case_version = m.get('CaseVersion')

        if m.get('ContentDigest') is not None:
            self.content_digest = m.get('ContentDigest')

        if m.get('GitCommit') is not None:
            self.git_commit = m.get('GitCommit')

        if m.get('GitPath') is not None:
            self.git_path = m.get('GitPath')

        if m.get('WorkspaceId') is not None:
            self.workspace_id = m.get('WorkspaceId')

        return self

