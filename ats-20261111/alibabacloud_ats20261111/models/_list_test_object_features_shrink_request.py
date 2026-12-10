# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListTestObjectFeaturesShrinkRequest(DaraModel):
    def __init__(
        self,
        max_results: int = None,
        module_id: str = None,
        next_token: str = None,
        target_id: str = None,
        test_object_ref_shrink: str = None,
        workspace_id: str = None,
    ):
        # 本页最多返回的条数，默认 20。
        self.max_results = max_results
        # 功能目录中的模块 UUID。
        self.module_id = module_id
        # 同一 Action 和筛选条件下上一页返回的游标。
        self.next_token = next_token
        # 对象下活动测试目标 UUID。
        self.target_id = target_id
        # ListTestObjects 或 GetTestObject 返回的 current_object 引用。
        # 
        # This parameter is required.
        self.test_object_ref_shrink = test_object_ref_shrink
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
        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.module_id is not None:
            result['ModuleId'] = self.module_id

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.target_id is not None:
            result['TargetId'] = self.target_id

        if self.test_object_ref_shrink is not None:
            result['TestObjectRef'] = self.test_object_ref_shrink

        if self.workspace_id is not None:
            result['WorkspaceId'] = self.workspace_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('ModuleId') is not None:
            self.module_id = m.get('ModuleId')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('TargetId') is not None:
            self.target_id = m.get('TargetId')

        if m.get('TestObjectRef') is not None:
            self.test_object_ref_shrink = m.get('TestObjectRef')

        if m.get('WorkspaceId') is not None:
            self.workspace_id = m.get('WorkspaceId')

        return self

