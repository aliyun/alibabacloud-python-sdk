# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_ats20261111 import models as main_models
from darabonba.model import DaraModel

class ListTestObjectsResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.ListTestObjectsResponseBodyData = None,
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
            temp_model = main_models.ListTestObjectsResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class ListTestObjectsResponseBodyData(DaraModel):
    def __init__(
        self,
        has_more: bool = None,
        items: List[main_models.ListTestObjectsResponseBodyDataItems] = None,
        max_results: int = None,
        next_token: str = None,
    ):
        # 是否还有下一页。为 true 时使用返回的 NextToken 继续查询。
        # 
        # This parameter is required.
        self.has_more = has_more
        # 本页查询返回的记录列表。
        # 
        # This parameter is required.
        self.items = items
        # 单页最多返回的记录数。
        # 
        # This parameter is required.
        self.max_results = max_results
        # 分页令牌。继续查询时沿用上一页返回的值，并保持筛选条件一致。
        self.next_token = next_token

    def validate(self):
        if self.items:
            for v1 in self.items:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.has_more is not None:
            result['HasMore'] = self.has_more

        result['Items'] = []
        if self.items is not None:
            for k1 in self.items:
                result['Items'].append(k1.to_map() if k1 else None)

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('HasMore') is not None:
            self.has_more = m.get('HasMore')

        self.items = []
        if m.get('Items') is not None:
            for k1 in m.get('Items'):
                temp_model = main_models.ListTestObjectsResponseBodyDataItems()
                self.items.append(temp_model.from_map(k1))

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        return self

class ListTestObjectsResponseBodyDataItems(DaraModel):
    def __init__(
        self,
        capabilities: main_models.ListTestObjectsResponseBodyDataItemsCapabilities = None,
        description: str = None,
        digest: str = None,
        name: str = None,
        revision: str = None,
        test_object_ref: main_models.ListTestObjectsResponseBodyDataItemsTestObjectRef = None,
    ):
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
        if self.capabilities:
            self.capabilities.validate()
        if self.test_object_ref:
            self.test_object_ref.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.capabilities is not None:
            result['Capabilities'] = self.capabilities.to_map()

        if self.description is not None:
            result['Description'] = self.description

        if self.digest is not None:
            result['Digest'] = self.digest

        if self.name is not None:
            result['Name'] = self.name

        if self.revision is not None:
            result['Revision'] = self.revision

        if self.test_object_ref is not None:
            result['TestObjectRef'] = self.test_object_ref.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Capabilities') is not None:
            temp_model = main_models.ListTestObjectsResponseBodyDataItemsCapabilities()
            self.capabilities = temp_model.from_map(m.get('Capabilities'))

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('Digest') is not None:
            self.digest = m.get('Digest')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Revision') is not None:
            self.revision = m.get('Revision')

        if m.get('TestObjectRef') is not None:
            temp_model = main_models.ListTestObjectsResponseBodyDataItemsTestObjectRef()
            self.test_object_ref = temp_model.from_map(m.get('TestObjectRef'))

        return self

class ListTestObjectsResponseBodyDataItemsTestObjectRef(DaraModel):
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

class ListTestObjectsResponseBodyDataItemsCapabilities(DaraModel):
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

