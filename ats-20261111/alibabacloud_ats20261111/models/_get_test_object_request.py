# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_ats20261111 import models as main_models
from darabonba.model import DaraModel

class GetTestObjectRequest(DaraModel):
    def __init__(
        self,
        include_overview_metrics: bool = None,
        test_object_ref: main_models.GetTestObjectRequestTestObjectRef = None,
        workspace_id: str = None,
    ):
        # 请求 current_object 所选目标类型的功能覆盖与最近可见终态测试摘要。
        self.include_overview_metrics = include_overview_metrics
        # 测试对象引用。可从 ListTestObjects 获取。查询当前对象时使用类型和 ID，引用智能体快照时同时提供版本和摘要。
        # 
        # This parameter is required.
        self.test_object_ref = test_object_ref
        # 工作空间 ID。使用目标工作空间的标识，可从 ListWorkspaces 的返回结果获取。
        # 
        # This parameter is required.
        self.workspace_id = workspace_id

    def validate(self):
        if self.test_object_ref:
            self.test_object_ref.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.include_overview_metrics is not None:
            result['IncludeOverviewMetrics'] = self.include_overview_metrics

        if self.test_object_ref is not None:
            result['TestObjectRef'] = self.test_object_ref.to_map()

        if self.workspace_id is not None:
            result['WorkspaceId'] = self.workspace_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('IncludeOverviewMetrics') is not None:
            self.include_overview_metrics = m.get('IncludeOverviewMetrics')

        if m.get('TestObjectRef') is not None:
            temp_model = main_models.GetTestObjectRequestTestObjectRef()
            self.test_object_ref = temp_model.from_map(m.get('TestObjectRef'))

        if m.get('WorkspaceId') is not None:
            self.workspace_id = m.get('WorkspaceId')

        return self

class GetTestObjectRequestTestObjectRef(DaraModel):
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

