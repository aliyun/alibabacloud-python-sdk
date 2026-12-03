# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_ats20261111 import models as main_models
from darabonba.model import DaraModel

class GetReportRequest(DaraModel):
    def __init__(
        self,
        report_id: str = None,
        revision: int = None,
        task_ref: main_models.GetReportRequestTaskRef = None,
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
        self.task_ref = task_ref
        # 工作空间 ID。使用目标工作空间的标识，可从 ListWorkspaces 的返回结果获取。
        # 
        # This parameter is required.
        self.workspace_id = workspace_id

    def validate(self):
        if self.task_ref:
            self.task_ref.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.report_id is not None:
            result['ReportId'] = self.report_id

        if self.revision is not None:
            result['Revision'] = self.revision

        if self.task_ref is not None:
            result['TaskRef'] = self.task_ref.to_map()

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
            temp_model = main_models.GetReportRequestTaskRef()
            self.task_ref = temp_model.from_map(m.get('TaskRef'))

        if m.get('WorkspaceId') is not None:
            self.workspace_id = m.get('WorkspaceId')

        return self

class GetReportRequestTaskRef(DaraModel):
    def __init__(
        self,
        business_task_id: str = None,
        conversation_id: str = None,
        id: str = None,
        type: str = None,
    ):
        # 业务任务 ID。
        self.business_task_id = business_task_id
        # 对话 ID。
        self.conversation_id = conversation_id
        # 所引用资源的标识，须与引用类型匹配。
        # 
        # This parameter is required.
        self.id = id
        # 类型。
        # 
        # This parameter is required.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.business_task_id is not None:
            result['BusinessTaskId'] = self.business_task_id

        if self.conversation_id is not None:
            result['ConversationId'] = self.conversation_id

        if self.id is not None:
            result['Id'] = self.id

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BusinessTaskId') is not None:
            self.business_task_id = m.get('BusinessTaskId')

        if m.get('ConversationId') is not None:
            self.conversation_id = m.get('ConversationId')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

