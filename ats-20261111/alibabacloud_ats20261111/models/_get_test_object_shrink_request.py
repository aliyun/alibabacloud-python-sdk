# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetTestObjectShrinkRequest(DaraModel):
    def __init__(
        self,
        include_overview_metrics: bool = None,
        test_object_ref_shrink: str = None,
        workspace_id: str = None,
    ):
        # 请求 current_object 所选目标类型的功能覆盖与最近可见终态测试摘要。
        self.include_overview_metrics = include_overview_metrics
        # 测试对象引用。可从 ListTestObjects 获取。查询当前对象时使用类型和 ID，引用智能体快照时同时提供版本和摘要。
        # 
        # This parameter is required.
        self.test_object_ref_shrink = test_object_ref_shrink
        # 工作空间 ID。使用目标工作空间的标识，可从 ListWorkspaces 的返回结果获取。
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
        if self.include_overview_metrics is not None:
            result['IncludeOverviewMetrics'] = self.include_overview_metrics

        if self.test_object_ref_shrink is not None:
            result['TestObjectRef'] = self.test_object_ref_shrink

        if self.workspace_id is not None:
            result['WorkspaceId'] = self.workspace_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('IncludeOverviewMetrics') is not None:
            self.include_overview_metrics = m.get('IncludeOverviewMetrics')

        if m.get('TestObjectRef') is not None:
            self.test_object_ref_shrink = m.get('TestObjectRef')

        if m.get('WorkspaceId') is not None:
            self.workspace_id = m.get('WorkspaceId')

        return self

