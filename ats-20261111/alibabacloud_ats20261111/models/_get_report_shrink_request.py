# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetReportShrinkRequest(DaraModel):
    def __init__(
        self,
        report_id: str = None,
        revision: int = None,
        task_ref_shrink: str = None,
        workspace_id: str = None,
    ):
        # 报告 ID。
        # 
        # This parameter is required.
        self.report_id = report_id
        # 修订版本。
        self.revision = revision
        # 任务引用。
        # 
        # This parameter is required.
        self.task_ref_shrink = task_ref_shrink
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
        if self.report_id is not None:
            result['ReportId'] = self.report_id

        if self.revision is not None:
            result['Revision'] = self.revision

        if self.task_ref_shrink is not None:
            result['TaskRef'] = self.task_ref_shrink

        if self.workspace_id is not None:
            result['WorkspaceId'] = self.workspace_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ReportId') is not None:
            self.report_id = m.get('ReportId')

        if m.get('Revision') is not None:
            self.revision = m.get('Revision')

        if m.get('TaskRef') is not None:
            self.task_ref_shrink = m.get('TaskRef')

        if m.get('WorkspaceId') is not None:
            self.workspace_id = m.get('WorkspaceId')

        return self

