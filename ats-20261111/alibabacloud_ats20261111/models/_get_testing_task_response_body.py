# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict, Any, List

from alibabacloud_ats20261111 import models as main_models
from darabonba.model import DaraModel

class GetTestingTaskResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.GetTestingTaskResponseBodyData = None,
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
            temp_model = main_models.GetTestingTaskResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class GetTestingTaskResponseBodyData(DaraModel):
    def __init__(
        self,
        cleanup_status: str = None,
        conversation_id: str = None,
        created_at: str = None,
        evaluation_status: str = None,
        execution_status: str = None,
        name: str = None,
        phase: str = None,
        preparation_error: Dict[str, Any] = None,
        preparation_status: str = None,
        ready_scope: main_models.GetTestingTaskResponseBodyDataReadyScope = None,
        report_refs: List[main_models.GetTestingTaskResponseBodyDataReportRefs] = None,
        required_inputs: List[Dict[str, Any]] = None,
        revision: int = None,
        status: str = None,
        target_id: str = None,
        task_id: str = None,
        updated_at: str = None,
        verdict: str = None,
    ):
        # 执行完成后清理阶段的状态。
        self.cleanup_status = cleanup_status
        # 对话 ID。
        self.conversation_id = conversation_id
        # 创建时刻，示例使用 ISO 8601 格式。
        # 
        # This parameter is required.
        self.created_at = created_at
        # 执行结果评估阶段的状态。
        self.evaluation_status = evaluation_status
        # 测试执行阶段的状态。
        self.execution_status = execution_status
        # 名称。
        # 
        # This parameter is required.
        self.name = name
        # 阶段。
        # 
        # This parameter is required.
        self.phase = phase
        # 准备错误。
        self.preparation_error = preparation_error
        # 准备状态。
        # 
        # This parameter is required.
        self.preparation_status = preparation_status
        # 就绪范围。
        self.ready_scope = ready_scope
        # 报告引用列表。
        # 
        # This parameter is required.
        self.report_refs = report_refs
        # 要求的输入列表。
        self.required_inputs = required_inputs
        # 修订版本。
        # 
        # This parameter is required.
        self.revision = revision
        # 当前资源或操作的处理状态。
        # 
        # This parameter is required.
        self.status = status
        # 目标 ID。
        self.target_id = target_id
        # 任务 ID。
        # 
        # This parameter is required.
        self.task_id = task_id
        # 更新时刻，示例使用 ISO 8601 格式。
        # 
        # This parameter is required.
        self.updated_at = updated_at
        # 判定。
        # 
        # This parameter is required.
        self.verdict = verdict

    def validate(self):
        if self.ready_scope:
            self.ready_scope.validate()
        if self.report_refs:
            for v1 in self.report_refs:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cleanup_status is not None:
            result['CleanupStatus'] = self.cleanup_status

        if self.conversation_id is not None:
            result['ConversationId'] = self.conversation_id

        if self.created_at is not None:
            result['CreatedAt'] = self.created_at

        if self.evaluation_status is not None:
            result['EvaluationStatus'] = self.evaluation_status

        if self.execution_status is not None:
            result['ExecutionStatus'] = self.execution_status

        if self.name is not None:
            result['Name'] = self.name

        if self.phase is not None:
            result['Phase'] = self.phase

        if self.preparation_error is not None:
            result['PreparationError'] = self.preparation_error

        if self.preparation_status is not None:
            result['PreparationStatus'] = self.preparation_status

        if self.ready_scope is not None:
            result['ReadyScope'] = self.ready_scope.to_map()

        result['ReportRefs'] = []
        if self.report_refs is not None:
            for k1 in self.report_refs:
                result['ReportRefs'].append(k1.to_map() if k1 else None)

        if self.required_inputs is not None:
            result['RequiredInputs'] = self.required_inputs

        if self.revision is not None:
            result['Revision'] = self.revision

        if self.status is not None:
            result['Status'] = self.status

        if self.target_id is not None:
            result['TargetId'] = self.target_id

        if self.task_id is not None:
            result['TaskId'] = self.task_id

        if self.updated_at is not None:
            result['UpdatedAt'] = self.updated_at

        if self.verdict is not None:
            result['Verdict'] = self.verdict

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CleanupStatus') is not None:
            self.cleanup_status = m.get('CleanupStatus')

        if m.get('ConversationId') is not None:
            self.conversation_id = m.get('ConversationId')

        if m.get('CreatedAt') is not None:
            self.created_at = m.get('CreatedAt')

        if m.get('EvaluationStatus') is not None:
            self.evaluation_status = m.get('EvaluationStatus')

        if m.get('ExecutionStatus') is not None:
            self.execution_status = m.get('ExecutionStatus')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Phase') is not None:
            self.phase = m.get('Phase')

        if m.get('PreparationError') is not None:
            self.preparation_error = m.get('PreparationError')

        if m.get('PreparationStatus') is not None:
            self.preparation_status = m.get('PreparationStatus')

        if m.get('ReadyScope') is not None:
            temp_model = main_models.GetTestingTaskResponseBodyDataReadyScope()
            self.ready_scope = temp_model.from_map(m.get('ReadyScope'))

        self.report_refs = []
        if m.get('ReportRefs') is not None:
            for k1 in m.get('ReportRefs'):
                temp_model = main_models.GetTestingTaskResponseBodyDataReportRefs()
                self.report_refs.append(temp_model.from_map(k1))

        if m.get('RequiredInputs') is not None:
            self.required_inputs = m.get('RequiredInputs')

        if m.get('Revision') is not None:
            self.revision = m.get('Revision')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('TargetId') is not None:
            self.target_id = m.get('TargetId')

        if m.get('TaskId') is not None:
            self.task_id = m.get('TaskId')

        if m.get('UpdatedAt') is not None:
            self.updated_at = m.get('UpdatedAt')

        if m.get('Verdict') is not None:
            self.verdict = m.get('Verdict')

        return self

class GetTestingTaskResponseBodyDataReportRefs(DaraModel):
    def __init__(
        self,
        digest: str = None,
        is_primary: bool = None,
        plan_revision: int = None,
        report_id: str = None,
        revision: int = None,
        task_ref: main_models.GetTestingTaskResponseBodyDataReportRefsTaskRef = None,
    ):
        # 引用内容的摘要，用于核对所引用的版本。
        # 
        # This parameter is required.
        self.digest = digest
        # 该报告是否为当前计划的任务级主报告。
        # 
        # This parameter is required.
        self.is_primary = is_primary
        # 报告所属的业务计划版本。
        # 
        # This parameter is required.
        self.plan_revision = plan_revision
        # 报告 ID。
        # 
        # This parameter is required.
        self.report_id = report_id
        # 修订版本。
        # 
        # This parameter is required.
        self.revision = revision
        # 任务引用。
        # 
        # This parameter is required.
        self.task_ref = task_ref

    def validate(self):
        if self.task_ref:
            self.task_ref.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.digest is not None:
            result['Digest'] = self.digest

        if self.is_primary is not None:
            result['IsPrimary'] = self.is_primary

        if self.plan_revision is not None:
            result['PlanRevision'] = self.plan_revision

        if self.report_id is not None:
            result['ReportId'] = self.report_id

        if self.revision is not None:
            result['Revision'] = self.revision

        if self.task_ref is not None:
            result['TaskRef'] = self.task_ref.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Digest') is not None:
            self.digest = m.get('Digest')

        if m.get('IsPrimary') is not None:
            self.is_primary = m.get('IsPrimary')

        if m.get('PlanRevision') is not None:
            self.plan_revision = m.get('PlanRevision')

        if m.get('ReportId') is not None:
            self.report_id = m.get('ReportId')

        if m.get('Revision') is not None:
            self.revision = m.get('Revision')

        if m.get('TaskRef') is not None:
            temp_model = main_models.GetTestingTaskResponseBodyDataReportRefsTaskRef()
            self.task_ref = temp_model.from_map(m.get('TaskRef'))

        return self

class GetTestingTaskResponseBodyDataReportRefsTaskRef(DaraModel):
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

class GetTestingTaskResponseBodyDataReadyScope(DaraModel):
    def __init__(
        self,
        round_id: str = None,
        scope_digest: str = None,
        scope_revision: int = None,
    ):
        # 轮 ID。
        # 
        # This parameter is required.
        self.round_id = round_id
        # 范围摘要值。
        # 
        # This parameter is required.
        self.scope_digest = scope_digest
        # 范围修订版本。
        # 
        # This parameter is required.
        self.scope_revision = scope_revision

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.round_id is not None:
            result['RoundId'] = self.round_id

        if self.scope_digest is not None:
            result['ScopeDigest'] = self.scope_digest

        if self.scope_revision is not None:
            result['ScopeRevision'] = self.scope_revision

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('RoundId') is not None:
            self.round_id = m.get('RoundId')

        if m.get('ScopeDigest') is not None:
            self.scope_digest = m.get('ScopeDigest')

        if m.get('ScopeRevision') is not None:
            self.scope_revision = m.get('ScopeRevision')

        return self

