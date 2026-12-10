# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListTestObjectCasesShrinkRequest(DaraModel):
    def __init__(
        self,
        case_set_id: int = None,
        max_results: int = None,
        next_token: str = None,
        test_object_ref_shrink: str = None,
        workspace_id: str = None,
    ):
        # 对象管理用例集的数值 ID。
        self.case_set_id = case_set_id
        # 本页最多返回的条数，默认 20。
        self.max_results = max_results
        # 同一 Action 和筛选条件下上一页返回的游标。
        self.next_token = next_token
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
        if self.case_set_id is not None:
            result['CaseSetId'] = self.case_set_id

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.test_object_ref_shrink is not None:
            result['TestObjectRef'] = self.test_object_ref_shrink

        if self.workspace_id is not None:
            result['WorkspaceId'] = self.workspace_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CaseSetId') is not None:
            self.case_set_id = m.get('CaseSetId')

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('TestObjectRef') is not None:
            self.test_object_ref_shrink = m.get('TestObjectRef')

        if m.get('WorkspaceId') is not None:
            self.workspace_id = m.get('WorkspaceId')

        return self

