# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict, Any

from alibabacloud_ats20261111 import models as main_models
from darabonba.model import DaraModel

class GetTestObjectResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.GetTestObjectResponseBodyData = None,
        request_id: str = None,
    ):
        # 本次操作返回的业务数据，字段含义见下级参数。
        # 
        # This parameter is required.
        self.data = data
        # 请求的唯一标识，可用于定位本次调用。
        # 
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
            temp_model = main_models.GetTestObjectResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class GetTestObjectResponseBodyData(DaraModel):
    def __init__(
        self,
        access_configs: List[main_models.GetTestObjectResponseBodyDataAccessConfigs] = None,
        capabilities: main_models.GetTestObjectResponseBodyDataCapabilities = None,
        description: str = None,
        digest: str = None,
        execution_target_ref: main_models.GetTestObjectResponseBodyDataExecutionTargetRef = None,
        knowledge_refs: List[main_models.GetTestObjectResponseBodyDataKnowledgeRefs] = None,
        name: str = None,
        revision: str = None,
        test_object_ref: main_models.GetTestObjectResponseBodyDataTestObjectRef = None,
        test_scope: Dict[str, Any] = None,
    ):
        # 测试对象在不同环境下的接入配置。
        self.access_configs = access_configs
        # 当前对象或工作空间支持的操作能力。
        # 
        # This parameter is required.
        self.capabilities = capabilities
        # 对该条目内容或用途的说明。
        self.description = description
        # 引用内容的摘要，用于核对所引用的版本。
        # 
        # This parameter is required.
        self.digest = digest
        # 执行测试时使用的目标对象引用。
        self.execution_target_ref = execution_target_ref
        # 关联知识库中的文件或目录引用。
        self.knowledge_refs = knowledge_refs
        # 名称。
        # 
        # This parameter is required.
        self.name = name
        # 修订版本。
        # 
        # This parameter is required.
        self.revision = revision
        # 测试对象引用。可从 ListTestObjects 获取。查询当前对象时使用类型和 ID，引用智能体快照时同时提供版本和摘要。
        # 
        # This parameter is required.
        self.test_object_ref = test_object_ref
        # 本次测试覆盖的功能或对象范围。
        self.test_scope = test_scope

    def validate(self):
        if self.access_configs:
            for v1 in self.access_configs:
                 if v1:
                    v1.validate()
        if self.capabilities:
            self.capabilities.validate()
        if self.execution_target_ref:
            self.execution_target_ref.validate()
        if self.knowledge_refs:
            for v1 in self.knowledge_refs:
                 if v1:
                    v1.validate()
        if self.test_object_ref:
            self.test_object_ref.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['AccessConfigs'] = []
        if self.access_configs is not None:
            for k1 in self.access_configs:
                result['AccessConfigs'].append(k1.to_map() if k1 else None)

        if self.capabilities is not None:
            result['Capabilities'] = self.capabilities.to_map()

        if self.description is not None:
            result['Description'] = self.description

        if self.digest is not None:
            result['Digest'] = self.digest

        if self.execution_target_ref is not None:
            result['ExecutionTargetRef'] = self.execution_target_ref.to_map()

        result['KnowledgeRefs'] = []
        if self.knowledge_refs is not None:
            for k1 in self.knowledge_refs:
                result['KnowledgeRefs'].append(k1.to_map() if k1 else None)

        if self.name is not None:
            result['Name'] = self.name

        if self.revision is not None:
            result['Revision'] = self.revision

        if self.test_object_ref is not None:
            result['TestObjectRef'] = self.test_object_ref.to_map()

        if self.test_scope is not None:
            result['TestScope'] = self.test_scope

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.access_configs = []
        if m.get('AccessConfigs') is not None:
            for k1 in m.get('AccessConfigs'):
                temp_model = main_models.GetTestObjectResponseBodyDataAccessConfigs()
                self.access_configs.append(temp_model.from_map(k1))

        if m.get('Capabilities') is not None:
            temp_model = main_models.GetTestObjectResponseBodyDataCapabilities()
            self.capabilities = temp_model.from_map(m.get('Capabilities'))

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('Digest') is not None:
            self.digest = m.get('Digest')

        if m.get('ExecutionTargetRef') is not None:
            temp_model = main_models.GetTestObjectResponseBodyDataExecutionTargetRef()
            self.execution_target_ref = temp_model.from_map(m.get('ExecutionTargetRef'))

        self.knowledge_refs = []
        if m.get('KnowledgeRefs') is not None:
            for k1 in m.get('KnowledgeRefs'):
                temp_model = main_models.GetTestObjectResponseBodyDataKnowledgeRefs()
                self.knowledge_refs.append(temp_model.from_map(k1))

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Revision') is not None:
            self.revision = m.get('Revision')

        if m.get('TestObjectRef') is not None:
            temp_model = main_models.GetTestObjectResponseBodyDataTestObjectRef()
            self.test_object_ref = temp_model.from_map(m.get('TestObjectRef'))

        if m.get('TestScope') is not None:
            self.test_scope = m.get('TestScope')

        return self

class GetTestObjectResponseBodyDataTestObjectRef(DaraModel):
    def __init__(
        self,
        digest: str = None,
        id: str = None,
        object_type: str = None,
        ref_type: str = None,
        revision: int = None,
    ):
        # 固定智能体快照的 SHA-256 摘要，须与 Revision 匹配。引用当前对象时省略。
        self.digest = digest
        # 目标对象的 ID，可从 ListTestObjects 返回的同一引用中取得。
        # 
        # This parameter is required.
        self.id = id
        # 测试对象所属类型，用于区分 Web 应用、服务、智能体或技能。
        # 
        # This parameter is required.
        self.object_type = object_type
        # 测试对象引用类型。current_object 表示当前对象，agent_snapshot 表示指定版本的智能体快照。
        # 
        # This parameter is required.
        self.ref_type = ref_type
        # 固定智能体快照的版本号。引用当前对象时省略。
        self.revision = revision

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.digest is not None:
            result['Digest'] = self.digest

        if self.id is not None:
            result['Id'] = self.id

        if self.object_type is not None:
            result['ObjectType'] = self.object_type

        if self.ref_type is not None:
            result['RefType'] = self.ref_type

        if self.revision is not None:
            result['Revision'] = self.revision

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Digest') is not None:
            self.digest = m.get('Digest')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('ObjectType') is not None:
            self.object_type = m.get('ObjectType')

        if m.get('RefType') is not None:
            self.ref_type = m.get('RefType')

        if m.get('Revision') is not None:
            self.revision = m.get('Revision')

        return self

class GetTestObjectResponseBodyDataKnowledgeRefs(DaraModel):
    def __init__(
        self,
        directory_path: str = None,
        file_id: str = None,
        knowledge_base_id: str = None,
    ):
        # 相对于知识库根目录的路径。
        self.directory_path = directory_path
        # 文件 ID。
        self.file_id = file_id
        # 知识库 ID。
        # 
        # This parameter is required.
        self.knowledge_base_id = knowledge_base_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.directory_path is not None:
            result['DirectoryPath'] = self.directory_path

        if self.file_id is not None:
            result['FileId'] = self.file_id

        if self.knowledge_base_id is not None:
            result['KnowledgeBaseId'] = self.knowledge_base_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DirectoryPath') is not None:
            self.directory_path = m.get('DirectoryPath')

        if m.get('FileId') is not None:
            self.file_id = m.get('FileId')

        if m.get('KnowledgeBaseId') is not None:
            self.knowledge_base_id = m.get('KnowledgeBaseId')

        return self

class GetTestObjectResponseBodyDataExecutionTargetRef(DaraModel):
    def __init__(
        self,
        digest: str = None,
        id: str = None,
        object_type: str = None,
        ref_type: str = None,
        revision: int = None,
    ):
        # 固定智能体快照的 SHA-256 摘要，须与 Revision 匹配。引用当前对象时省略。
        self.digest = digest
        # 目标对象的 ID，可从 ListTestObjects 返回的同一引用中取得。
        # 
        # This parameter is required.
        self.id = id
        # 测试对象所属类型，用于区分 Web 应用、服务、智能体或技能。
        # 
        # This parameter is required.
        self.object_type = object_type
        # 测试对象引用类型。current_object 表示当前对象，agent_snapshot 表示指定版本的智能体快照。
        # 
        # This parameter is required.
        self.ref_type = ref_type
        # 固定智能体快照的版本号。引用当前对象时省略。
        self.revision = revision

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.digest is not None:
            result['Digest'] = self.digest

        if self.id is not None:
            result['Id'] = self.id

        if self.object_type is not None:
            result['ObjectType'] = self.object_type

        if self.ref_type is not None:
            result['RefType'] = self.ref_type

        if self.revision is not None:
            result['Revision'] = self.revision

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Digest') is not None:
            self.digest = m.get('Digest')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('ObjectType') is not None:
            self.object_type = m.get('ObjectType')

        if m.get('RefType') is not None:
            self.ref_type = m.get('RefType')

        if m.get('Revision') is not None:
            self.revision = m.get('Revision')

        return self

class GetTestObjectResponseBodyDataCapabilities(DaraModel):
    def __init__(
        self,
        object_type: str = None,
        supports_case_generation: bool = None,
        supports_conversation_testing: bool = None,
        supports_structured_testing: bool = None,
    ):
        # 测试对象所属类型，用于区分 Web 应用、服务、智能体或技能。
        # 
        # This parameter is required.
        self.object_type = object_type
        # 是否支持基于该对象生成测试用例。
        # 
        # This parameter is required.
        self.supports_case_generation = supports_case_generation
        # 是否支持通过对话发起测试。
        # 
        # This parameter is required.
        self.supports_conversation_testing = supports_conversation_testing
        # 是否支持使用结构化测试任务。
        # 
        # This parameter is required.
        self.supports_structured_testing = supports_structured_testing

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.object_type is not None:
            result['ObjectType'] = self.object_type

        if self.supports_case_generation is not None:
            result['SupportsCaseGeneration'] = self.supports_case_generation

        if self.supports_conversation_testing is not None:
            result['SupportsConversationTesting'] = self.supports_conversation_testing

        if self.supports_structured_testing is not None:
            result['SupportsStructuredTesting'] = self.supports_structured_testing

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ObjectType') is not None:
            self.object_type = m.get('ObjectType')

        if m.get('SupportsCaseGeneration') is not None:
            self.supports_case_generation = m.get('SupportsCaseGeneration')

        if m.get('SupportsConversationTesting') is not None:
            self.supports_conversation_testing = m.get('SupportsConversationTesting')

        if m.get('SupportsStructuredTesting') is not None:
            self.supports_structured_testing = m.get('SupportsStructuredTesting')

        return self

class GetTestObjectResponseBodyDataAccessConfigs(DaraModel):
    def __init__(
        self,
        auth_type: str = None,
        environment: str = None,
        has_credential_refs: bool = None,
        key: str = None,
        method: str = None,
        name: str = None,
    ):
        # 认证类型。
        # 
        # This parameter is required.
        self.auth_type = auth_type
        # 环境。
        # 
        # This parameter is required.
        self.environment = environment
        # 是否配置了凭证引用。此字段仅返回布尔值。
        # 
        # This parameter is required.
        self.has_credential_refs = has_credential_refs
        # 键。
        # 
        # This parameter is required.
        self.key = key
        # 方式。
        # 
        # This parameter is required.
        self.method = method
        # 名称。
        # 
        # This parameter is required.
        self.name = name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.auth_type is not None:
            result['AuthType'] = self.auth_type

        if self.environment is not None:
            result['Environment'] = self.environment

        if self.has_credential_refs is not None:
            result['HasCredentialRefs'] = self.has_credential_refs

        if self.key is not None:
            result['Key'] = self.key

        if self.method is not None:
            result['Method'] = self.method

        if self.name is not None:
            result['Name'] = self.name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AuthType') is not None:
            self.auth_type = m.get('AuthType')

        if m.get('Environment') is not None:
            self.environment = m.get('Environment')

        if m.get('HasCredentialRefs') is not None:
            self.has_credential_refs = m.get('HasCredentialRefs')

        if m.get('Key') is not None:
            self.key = m.get('Key')

        if m.get('Method') is not None:
            self.method = m.get('Method')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        return self

