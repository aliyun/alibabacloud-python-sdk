# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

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
        coverage: main_models.GetTestObjectResponseBodyDataCoverage = None,
        description: str = None,
        digest: str = None,
        execution_target_ref: main_models.GetTestObjectResponseBodyDataExecutionTargetRef = None,
        feature_catalog_revision: int = None,
        knowledge_refs: List[main_models.GetTestObjectResponseBodyDataKnowledgeRefs] = None,
        latest_test: main_models.GetTestObjectResponseBodyDataLatestTest = None,
        name: str = None,
        revision: str = None,
        test_object_ref: main_models.GetTestObjectResponseBodyDataTestObjectRef = None,
    ):
        # 测试对象在不同环境下的接入配置。
        self.access_configs = access_configs
        # 当前对象或工作空间支持的操作能力。
        # 
        # This parameter is required.
        self.capabilities = capabilities
        # 所选目标有有效功能点时返回覆盖计数。
        self.coverage = coverage
        # 对该条目内容或用途的说明。
        self.description = description
        # 引用内容的摘要，用于核对所引用的版本。
        # 
        # This parameter is required.
        self.digest = digest
        # 执行测试时使用的目标对象引用。
        self.execution_target_ref = execution_target_ref
        # 对象功能目录的修订号。
        self.feature_catalog_revision = feature_catalog_revision
        # 关联知识库中的文件或目录引用。
        self.knowledge_refs = knowledge_refs
        # 所选目标最近一份调用者可见的终态报告。
        self.latest_test = latest_test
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

    def validate(self):
        if self.access_configs:
            for v1 in self.access_configs:
                 if v1:
                    v1.validate()
        if self.capabilities:
            self.capabilities.validate()
        if self.coverage:
            self.coverage.validate()
        if self.execution_target_ref:
            self.execution_target_ref.validate()
        if self.knowledge_refs:
            for v1 in self.knowledge_refs:
                 if v1:
                    v1.validate()
        if self.latest_test:
            self.latest_test.validate()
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

        if self.coverage is not None:
            result['Coverage'] = self.coverage.to_map()

        if self.description is not None:
            result['Description'] = self.description

        if self.digest is not None:
            result['Digest'] = self.digest

        if self.execution_target_ref is not None:
            result['ExecutionTargetRef'] = self.execution_target_ref.to_map()

        if self.feature_catalog_revision is not None:
            result['FeatureCatalogRevision'] = self.feature_catalog_revision

        result['KnowledgeRefs'] = []
        if self.knowledge_refs is not None:
            for k1 in self.knowledge_refs:
                result['KnowledgeRefs'].append(k1.to_map() if k1 else None)

        if self.latest_test is not None:
            result['LatestTest'] = self.latest_test.to_map()

        if self.name is not None:
            result['Name'] = self.name

        if self.revision is not None:
            result['Revision'] = self.revision

        if self.test_object_ref is not None:
            result['TestObjectRef'] = self.test_object_ref.to_map()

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

        if m.get('Coverage') is not None:
            temp_model = main_models.GetTestObjectResponseBodyDataCoverage()
            self.coverage = temp_model.from_map(m.get('Coverage'))

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('Digest') is not None:
            self.digest = m.get('Digest')

        if m.get('ExecutionTargetRef') is not None:
            temp_model = main_models.GetTestObjectResponseBodyDataExecutionTargetRef()
            self.execution_target_ref = temp_model.from_map(m.get('ExecutionTargetRef'))

        if m.get('FeatureCatalogRevision') is not None:
            self.feature_catalog_revision = m.get('FeatureCatalogRevision')

        self.knowledge_refs = []
        if m.get('KnowledgeRefs') is not None:
            for k1 in m.get('KnowledgeRefs'):
                temp_model = main_models.GetTestObjectResponseBodyDataKnowledgeRefs()
                self.knowledge_refs.append(temp_model.from_map(k1))

        if m.get('LatestTest') is not None:
            temp_model = main_models.GetTestObjectResponseBodyDataLatestTest()
            self.latest_test = temp_model.from_map(m.get('LatestTest'))

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Revision') is not None:
            self.revision = m.get('Revision')

        if m.get('TestObjectRef') is not None:
            temp_model = main_models.GetTestObjectResponseBodyDataTestObjectRef()
            self.test_object_ref = temp_model.from_map(m.get('TestObjectRef'))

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

class GetTestObjectResponseBodyDataLatestTest(DaraModel):
    def __init__(
        self,
        case_count: int = None,
        conversation_id: str = None,
        execution_failed: int = None,
        execution_id: str = None,
        failed: int = None,
        finished_at: str = None,
        not_evaluated: int = None,
        passed: int = None,
        revision: int = None,
        task_id: str = None,
        title: str = None,
    ):
        # 报告中的用例总数。
        # 
        # This parameter is required.
        self.case_count = case_count
        # 报告所属的会话标识。
        # 
        # This parameter is required.
        self.conversation_id = conversation_id
        # 执行异常的用例数。
        # 
        # This parameter is required.
        self.execution_failed = execution_failed
        # 生成该报告的执行标识。
        # 
        # This parameter is required.
        self.execution_id = execution_id
        # 断言失败的用例数。
        # 
        # This parameter is required.
        self.failed = failed
        # 报告记录的 UTC 结束时间，有值时返回。
        self.finished_at = finished_at
        # 未评估的用例数。
        # 
        # This parameter is required.
        self.not_evaluated = not_evaluated
        # 通过的用例数。
        # 
        # This parameter is required.
        self.passed = passed
        # 报告修订号。
        # 
        # This parameter is required.
        self.revision = revision
        # 报告所属的会话任务标识。
        # 
        # This parameter is required.
        self.task_id = task_id
        # 报告标题。
        # 
        # This parameter is required.
        self.title = title

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.case_count is not None:
            result['CaseCount'] = self.case_count

        if self.conversation_id is not None:
            result['ConversationId'] = self.conversation_id

        if self.execution_failed is not None:
            result['ExecutionFailed'] = self.execution_failed

        if self.execution_id is not None:
            result['ExecutionId'] = self.execution_id

        if self.failed is not None:
            result['Failed'] = self.failed

        if self.finished_at is not None:
            result['FinishedAt'] = self.finished_at

        if self.not_evaluated is not None:
            result['NotEvaluated'] = self.not_evaluated

        if self.passed is not None:
            result['Passed'] = self.passed

        if self.revision is not None:
            result['Revision'] = self.revision

        if self.task_id is not None:
            result['TaskId'] = self.task_id

        if self.title is not None:
            result['Title'] = self.title

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CaseCount') is not None:
            self.case_count = m.get('CaseCount')

        if m.get('ConversationId') is not None:
            self.conversation_id = m.get('ConversationId')

        if m.get('ExecutionFailed') is not None:
            self.execution_failed = m.get('ExecutionFailed')

        if m.get('ExecutionId') is not None:
            self.execution_id = m.get('ExecutionId')

        if m.get('Failed') is not None:
            self.failed = m.get('Failed')

        if m.get('FinishedAt') is not None:
            self.finished_at = m.get('FinishedAt')

        if m.get('NotEvaluated') is not None:
            self.not_evaluated = m.get('NotEvaluated')

        if m.get('Passed') is not None:
            self.passed = m.get('Passed')

        if m.get('Revision') is not None:
            self.revision = m.get('Revision')

        if m.get('TaskId') is not None:
            self.task_id = m.get('TaskId')

        if m.get('Title') is not None:
            self.title = m.get('Title')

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

class GetTestObjectResponseBodyDataCoverage(DaraModel):
    def __init__(
        self,
        covered: int = None,
        total: int = None,
    ):
        # 有可见的当前版本用例覆盖的有效功能点数。
        # 
        # This parameter is required.
        self.covered = covered
        # 所选目标的有效功能点总数。
        # 
        # This parameter is required.
        self.total = total

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.covered is not None:
            result['Covered'] = self.covered

        if self.total is not None:
            result['Total'] = self.total

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Covered') is not None:
            self.covered = m.get('Covered')

        if m.get('Total') is not None:
            self.total = m.get('Total')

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
        config_id: str = None,
        environment: str = None,
        has_credential_refs: bool = None,
        key: str = None,
        method: str = None,
        name: str = None,
        revision: int = None,
        target_id: str = None,
        target_name: str = None,
        target_type: str = None,
    ):
        # 认证类型。
        # 
        # This parameter is required.
        self.auth_type = auth_type
        # 接入配置 ID。
        # 
        # This parameter is required.
        self.config_id = config_id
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
        # 该接入配置的修订号。
        # 
        # This parameter is required.
        self.revision = revision
        # 接入配置所关联的目标 ID。
        # 
        # This parameter is required.
        self.target_id = target_id
        # 接入目标的显示名称。
        # 
        # This parameter is required.
        self.target_name = target_name
        # 接入目标的类型。
        # 
        # This parameter is required.
        self.target_type = target_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.auth_type is not None:
            result['AuthType'] = self.auth_type

        if self.config_id is not None:
            result['ConfigId'] = self.config_id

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

        if self.revision is not None:
            result['Revision'] = self.revision

        if self.target_id is not None:
            result['TargetId'] = self.target_id

        if self.target_name is not None:
            result['TargetName'] = self.target_name

        if self.target_type is not None:
            result['TargetType'] = self.target_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AuthType') is not None:
            self.auth_type = m.get('AuthType')

        if m.get('ConfigId') is not None:
            self.config_id = m.get('ConfigId')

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

        if m.get('Revision') is not None:
            self.revision = m.get('Revision')

        if m.get('TargetId') is not None:
            self.target_id = m.get('TargetId')

        if m.get('TargetName') is not None:
            self.target_name = m.get('TargetName')

        if m.get('TargetType') is not None:
            self.target_type = m.get('TargetType')

        return self

