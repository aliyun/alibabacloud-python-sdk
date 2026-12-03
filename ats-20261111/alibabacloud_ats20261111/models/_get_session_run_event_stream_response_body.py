# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict, Any

from alibabacloud_ats20261111 import models as main_models
from darabonba.model import DaraModel

class GetSessionRunEventStreamResponseBody(DaraModel):
    def __init__(
        self,
        event: main_models.GetSessionRunEventStreamResponseBodyEvent = None,
        protocol_version: str = None,
        request_id: str = None,
        run_id: str = None,
        sequence: str = None,
        session_id: str = None,
        workspace_id: str = None,
    ):
        # 按 type 读取条件字段。AG-UI 字段使用原生大小写。
        # 
        # This parameter is required.
        self.event = event
        # 协议版本。
        # 
        # This parameter is required.
        self.protocol_version = protocol_version
        # 请求的唯一标识，可用于定位本次调用。
        # 
        # This parameter is required.
        self.request_id = request_id
        # 运行 ID。
        # 
        # This parameter is required.
        self.run_id = run_id
        # 与 SSE id 相同的持久化会话事件序号（十进制字符串），过滤后允许跳号。心跳没有 Sequence。
        # 
        # This parameter is required.
        self.sequence = sequence
        # 会话 ID。
        # 
        # This parameter is required.
        self.session_id = session_id
        # 工作空间 ID。使用目标工作空间的标识，可从 ListWorkspaces 的返回结果获取。
        # 
        # This parameter is required.
        self.workspace_id = workspace_id

    def validate(self):
        if self.event:
            self.event.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.event is not None:
            result['Event'] = self.event.to_map()

        if self.protocol_version is not None:
            result['ProtocolVersion'] = self.protocol_version

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.run_id is not None:
            result['RunId'] = self.run_id

        if self.sequence is not None:
            result['Sequence'] = self.sequence

        if self.session_id is not None:
            result['SessionId'] = self.session_id

        if self.workspace_id is not None:
            result['WorkspaceId'] = self.workspace_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Event') is not None:
            temp_model = main_models.GetSessionRunEventStreamResponseBodyEvent()
            self.event = temp_model.from_map(m.get('Event'))

        if m.get('ProtocolVersion') is not None:
            self.protocol_version = m.get('ProtocolVersion')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('RunId') is not None:
            self.run_id = m.get('RunId')

        if m.get('Sequence') is not None:
            self.sequence = m.get('Sequence')

        if m.get('SessionId') is not None:
            self.session_id = m.get('SessionId')

        if m.get('WorkspaceId') is not None:
            self.workspace_id = m.get('WorkspaceId')

        return self

class GetSessionRunEventStreamResponseBodyEvent(DaraModel):
    def __init__(
        self,
        code: str = None,
        delta: str = None,
        message: str = None,
        message_id: str = None,
        messages: List[main_models.GetSessionRunEventStreamResponseBodyEventMessages] = None,
        name: str = None,
        outcome: main_models.GetSessionRunEventStreamResponseBodyEventOutcome = None,
        protocol_version: str = None,
        role: str = None,
        run_id: str = None,
        snapshot: main_models.GetSessionRunEventStreamResponseBodyEventSnapshot = None,
        step_name: str = None,
        thread_id: str = None,
        type: str = None,
        value: main_models.GetSessionRunEventStreamResponseBodyEventValue = None,
    ):
        # RUN_ERROR 必填，本轮失败的错误码。
        self.code = code
        # TEXT_MESSAGE_CONTENT 必填。按顺序把本段文本追加到相同 messageId。
        self.delta = delta
        # RUN_ERROR 必填，给调用方展示的错误信息。
        self.message = message
        # TEXT_MESSAGE_START、TEXT_MESSAGE_CONTENT、TEXT_MESSAGE_END 必填。不透明字符串。
        self.message_id = message_id
        # MESSAGES_SNAPSHOT 必填，按顺序用以下消息替换本地消息。
        self.messages = messages
        # CUSTOM 必填。ats.snapshot_required 要求用指定 RunId 调 GetSession 重建快照后续读。
        self.name = name
        # RUN_FINISHED 必填，表示本轮已结束。
        self.outcome = outcome
        # RUN_STARTED 使用的 AG-UI 协议版本。
        self.protocol_version = protocol_version
        # TEXT_MESSAGE_START 必填，助手消息为 assistant。
        self.role = role
        # RUN_STARTED 和 RUN_FINISHED 必填，等于外层 RunId。
        self.run_id = run_id
        # STATE_SNAPSHOT 必填。存在待确认事项时读取 PendingInterrupt。
        self.snapshot = snapshot
        # STEP_STARTED 和 STEP_FINISHED 必填，标识对应步骤。
        self.step_name = step_name
        # RUN_STARTED 和 RUN_FINISHED 必填，等于外层 SessionId。
        self.thread_id = thread_id
        # AG-UI 事件类型，区分大小写。下列字段按事件类型出现。
        # 
        # This parameter is required.
        self.type = type
        # CUSTOM 的可选恢复提示。
        self.value = value

    def validate(self):
        if self.messages:
            for v1 in self.messages:
                 if v1:
                    v1.validate()
        if self.outcome:
            self.outcome.validate()
        if self.snapshot:
            self.snapshot.validate()
        if self.value:
            self.value.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['code'] = self.code

        if self.delta is not None:
            result['delta'] = self.delta

        if self.message is not None:
            result['message'] = self.message

        if self.message_id is not None:
            result['messageId'] = self.message_id

        result['messages'] = []
        if self.messages is not None:
            for k1 in self.messages:
                result['messages'].append(k1.to_map() if k1 else None)

        if self.name is not None:
            result['name'] = self.name

        if self.outcome is not None:
            result['outcome'] = self.outcome.to_map()

        if self.protocol_version is not None:
            result['protocolVersion'] = self.protocol_version

        if self.role is not None:
            result['role'] = self.role

        if self.run_id is not None:
            result['runId'] = self.run_id

        if self.snapshot is not None:
            result['snapshot'] = self.snapshot.to_map()

        if self.step_name is not None:
            result['stepName'] = self.step_name

        if self.thread_id is not None:
            result['threadId'] = self.thread_id

        if self.type is not None:
            result['type'] = self.type

        if self.value is not None:
            result['value'] = self.value.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')

        if m.get('delta') is not None:
            self.delta = m.get('delta')

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('messageId') is not None:
            self.message_id = m.get('messageId')

        self.messages = []
        if m.get('messages') is not None:
            for k1 in m.get('messages'):
                temp_model = main_models.GetSessionRunEventStreamResponseBodyEventMessages()
                self.messages.append(temp_model.from_map(k1))

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('outcome') is not None:
            temp_model = main_models.GetSessionRunEventStreamResponseBodyEventOutcome()
            self.outcome = temp_model.from_map(m.get('outcome'))

        if m.get('protocolVersion') is not None:
            self.protocol_version = m.get('protocolVersion')

        if m.get('role') is not None:
            self.role = m.get('role')

        if m.get('runId') is not None:
            self.run_id = m.get('runId')

        if m.get('snapshot') is not None:
            temp_model = main_models.GetSessionRunEventStreamResponseBodyEventSnapshot()
            self.snapshot = temp_model.from_map(m.get('snapshot'))

        if m.get('stepName') is not None:
            self.step_name = m.get('stepName')

        if m.get('threadId') is not None:
            self.thread_id = m.get('threadId')

        if m.get('type') is not None:
            self.type = m.get('type')

        if m.get('value') is not None:
            temp_model = main_models.GetSessionRunEventStreamResponseBodyEventValue()
            self.value = temp_model.from_map(m.get('value'))

        return self

class GetSessionRunEventStreamResponseBodyEventValue(DaraModel):
    def __init__(
        self,
        action: str = None,
    ):
        # 获取有界快照的 Action。
        self.action = action

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.action is not None:
            result['action'] = self.action

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('action') is not None:
            self.action = m.get('action')

        return self

class GetSessionRunEventStreamResponseBodyEventSnapshot(DaraModel):
    def __init__(
        self,
        pending_interrupt: main_models.GetSessionRunEventStreamResponseBodyEventSnapshotPendingInterrupt = None,
    ):
        # 待处理中断。
        self.pending_interrupt = pending_interrupt

    def validate(self):
        if self.pending_interrupt:
            self.pending_interrupt.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.pending_interrupt is not None:
            result['PendingInterrupt'] = self.pending_interrupt.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('PendingInterrupt') is not None:
            temp_model = main_models.GetSessionRunEventStreamResponseBodyEventSnapshotPendingInterrupt()
            self.pending_interrupt = temp_model.from_map(m.get('PendingInterrupt'))

        return self

class GetSessionRunEventStreamResponseBodyEventSnapshotPendingInterrupt(DaraModel):
    def __init__(
        self,
        answer_schema: Dict[str, Any] = None,
        authorization_scope: main_models.GetSessionRunEventStreamResponseBodyEventSnapshotPendingInterruptAuthorizationScope = None,
        business_task_ref: main_models.GetSessionRunEventStreamResponseBodyEventSnapshotPendingInterruptBusinessTaskRef = None,
        decision_kind: str = None,
        description: str = None,
        execution_strategy: main_models.GetSessionRunEventStreamResponseBodyEventSnapshotPendingInterruptExecutionStrategy = None,
        expires_at: str = None,
        interrupt_id: str = None,
        plan_revision: int = None,
        scope_digest: str = None,
        scope_revision: int = None,
        target_task_ref: main_models.GetSessionRunEventStreamResponseBodyEventSnapshotPendingInterruptTargetTaskRef = None,
    ):
        # AnswerSchema 为领域提供的 JSON Schema。原样读取自定义属性名和值，用于验证 resolved 时的 Payload。
        # 
        # This parameter is required.
        self.answer_schema = answer_schema
        # 本次执行确认需要核对的授权范围。
        self.authorization_scope = authorization_scope
        # 本次待办绑定的业务测试任务。使用 Id 读取 GetTestingTask。
        self.business_task_ref = business_task_ref
        # 决策类别。
        # 
        # This parameter is required.
        self.decision_kind = decision_kind
        # 对该条目内容或用途的说明。
        self.description = description
        # 本次执行确认采用的默认策略。
        self.execution_strategy = execution_strategy
        # 过期时刻，示例使用 ISO 8601 格式。
        self.expires_at = expires_at
        # 中断 ID。
        # 
        # This parameter is required.
        self.interrupt_id = interrupt_id
        # 本次待办绑定的业务计划版本。可与报告引用的 PlanRevision 匹配。
        self.plan_revision = plan_revision
        # 范围摘要值。
        self.scope_digest = scope_digest
        # 范围修订版本。
        self.scope_revision = scope_revision
        # 目标任务引用。
        # 
        # This parameter is required.
        self.target_task_ref = target_task_ref

    def validate(self):
        if self.authorization_scope:
            self.authorization_scope.validate()
        if self.business_task_ref:
            self.business_task_ref.validate()
        if self.execution_strategy:
            self.execution_strategy.validate()
        if self.target_task_ref:
            self.target_task_ref.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.answer_schema is not None:
            result['AnswerSchema'] = self.answer_schema

        if self.authorization_scope is not None:
            result['AuthorizationScope'] = self.authorization_scope.to_map()

        if self.business_task_ref is not None:
            result['BusinessTaskRef'] = self.business_task_ref.to_map()

        if self.decision_kind is not None:
            result['DecisionKind'] = self.decision_kind

        if self.description is not None:
            result['Description'] = self.description

        if self.execution_strategy is not None:
            result['ExecutionStrategy'] = self.execution_strategy.to_map()

        if self.expires_at is not None:
            result['ExpiresAt'] = self.expires_at

        if self.interrupt_id is not None:
            result['InterruptId'] = self.interrupt_id

        if self.plan_revision is not None:
            result['PlanRevision'] = self.plan_revision

        if self.scope_digest is not None:
            result['ScopeDigest'] = self.scope_digest

        if self.scope_revision is not None:
            result['ScopeRevision'] = self.scope_revision

        if self.target_task_ref is not None:
            result['TargetTaskRef'] = self.target_task_ref.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AnswerSchema') is not None:
            self.answer_schema = m.get('AnswerSchema')

        if m.get('AuthorizationScope') is not None:
            temp_model = main_models.GetSessionRunEventStreamResponseBodyEventSnapshotPendingInterruptAuthorizationScope()
            self.authorization_scope = temp_model.from_map(m.get('AuthorizationScope'))

        if m.get('BusinessTaskRef') is not None:
            temp_model = main_models.GetSessionRunEventStreamResponseBodyEventSnapshotPendingInterruptBusinessTaskRef()
            self.business_task_ref = temp_model.from_map(m.get('BusinessTaskRef'))

        if m.get('DecisionKind') is not None:
            self.decision_kind = m.get('DecisionKind')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('ExecutionStrategy') is not None:
            temp_model = main_models.GetSessionRunEventStreamResponseBodyEventSnapshotPendingInterruptExecutionStrategy()
            self.execution_strategy = temp_model.from_map(m.get('ExecutionStrategy'))

        if m.get('ExpiresAt') is not None:
            self.expires_at = m.get('ExpiresAt')

        if m.get('InterruptId') is not None:
            self.interrupt_id = m.get('InterruptId')

        if m.get('PlanRevision') is not None:
            self.plan_revision = m.get('PlanRevision')

        if m.get('ScopeDigest') is not None:
            self.scope_digest = m.get('ScopeDigest')

        if m.get('ScopeRevision') is not None:
            self.scope_revision = m.get('ScopeRevision')

        if m.get('TargetTaskRef') is not None:
            temp_model = main_models.GetSessionRunEventStreamResponseBodyEventSnapshotPendingInterruptTargetTaskRef()
            self.target_task_ref = temp_model.from_map(m.get('TargetTaskRef'))

        return self

class GetSessionRunEventStreamResponseBodyEventSnapshotPendingInterruptTargetTaskRef(DaraModel):
    def __init__(
        self,
        business_task_id: str = None,
        id: str = None,
        session_id: str = None,
        type: str = None,
    ):
        # 业务任务 ID。
        self.business_task_id = business_task_id
        # 所引用资源的标识，须与引用类型匹配。
        # 
        # This parameter is required.
        self.id = id
        # 会话 ID。
        self.session_id = session_id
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

        if self.id is not None:
            result['Id'] = self.id

        if self.session_id is not None:
            result['SessionId'] = self.session_id

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BusinessTaskId') is not None:
            self.business_task_id = m.get('BusinessTaskId')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('SessionId') is not None:
            self.session_id = m.get('SessionId')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

class GetSessionRunEventStreamResponseBodyEventSnapshotPendingInterruptExecutionStrategy(DaraModel):
    def __init__(
        self,
        case_concurrency: int = None,
        timeout_seconds: float = None,
    ):
        # 并行用例数。
        # 
        # This parameter is required.
        self.case_concurrency = case_concurrency
        # 执行超时，单位为秒，可含小数且必须大于零。
        # 
        # This parameter is required.
        self.timeout_seconds = timeout_seconds

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.case_concurrency is not None:
            result['CaseConcurrency'] = self.case_concurrency

        if self.timeout_seconds is not None:
            result['TimeoutSeconds'] = self.timeout_seconds

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CaseConcurrency') is not None:
            self.case_concurrency = m.get('CaseConcurrency')

        if m.get('TimeoutSeconds') is not None:
            self.timeout_seconds = m.get('TimeoutSeconds')

        return self

class GetSessionRunEventStreamResponseBodyEventSnapshotPendingInterruptBusinessTaskRef(DaraModel):
    def __init__(
        self,
        id: str = None,
        plan_revision: int = None,
        type: str = None,
    ):
        # 所引用资源的标识，须与引用类型匹配。
        # 
        # This parameter is required.
        self.id = id
        # 该业务任务在本次绑定时的计划版本，有持久化版本时返回。
        self.plan_revision = plan_revision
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
        if self.id is not None:
            result['Id'] = self.id

        if self.plan_revision is not None:
            result['PlanRevision'] = self.plan_revision

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('PlanRevision') is not None:
            self.plan_revision = m.get('PlanRevision')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

class GetSessionRunEventStreamResponseBodyEventSnapshotPendingInterruptAuthorizationScope(DaraModel):
    def __init__(
        self,
        actions: List[str] = None,
        environment: str = None,
        modification_assets: List[str] = None,
        round_count: int = None,
        scope_template_digest: str = None,
        target_id: str = None,
    ):
        # 本次请求执行的动作。
        # 
        # This parameter is required.
        self.actions = actions
        # 执行所用环境。
        # 
        # This parameter is required.
        self.environment = environment
        # 允许修改的资产标识，可为空数组。
        # 
        # This parameter is required.
        self.modification_assets = modification_assets
        # 模板授权覆盖的轮数，有值时返回。
        self.round_count = round_count
        # 授权范围模板摘要，有值时返回。
        self.scope_template_digest = scope_template_digest
        # 被授权的目标标识。
        # 
        # This parameter is required.
        self.target_id = target_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.actions is not None:
            result['Actions'] = self.actions

        if self.environment is not None:
            result['Environment'] = self.environment

        if self.modification_assets is not None:
            result['ModificationAssets'] = self.modification_assets

        if self.round_count is not None:
            result['RoundCount'] = self.round_count

        if self.scope_template_digest is not None:
            result['ScopeTemplateDigest'] = self.scope_template_digest

        if self.target_id is not None:
            result['TargetId'] = self.target_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Actions') is not None:
            self.actions = m.get('Actions')

        if m.get('Environment') is not None:
            self.environment = m.get('Environment')

        if m.get('ModificationAssets') is not None:
            self.modification_assets = m.get('ModificationAssets')

        if m.get('RoundCount') is not None:
            self.round_count = m.get('RoundCount')

        if m.get('ScopeTemplateDigest') is not None:
            self.scope_template_digest = m.get('ScopeTemplateDigest')

        if m.get('TargetId') is not None:
            self.target_id = m.get('TargetId')

        return self

class GetSessionRunEventStreamResponseBodyEventOutcome(DaraModel):
    def __init__(
        self,
        type: str = None,
    ):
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
        if self.type is not None:
            result['type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('type') is not None:
            self.type = m.get('type')

        return self

class GetSessionRunEventStreamResponseBodyEventMessages(DaraModel):
    def __init__(
        self,
        content: str = None,
        id: str = None,
        metadata: main_models.GetSessionRunEventStreamResponseBodyEventMessagesMetadata = None,
        role: str = None,
    ):
        # 内容。
        # 
        # This parameter is required.
        self.content = content
        # 不透明消息标识。
        # 
        # This parameter is required.
        self.id = id
        # 补充输入的公开处理状态。
        self.metadata = metadata
        # 角色。
        # 
        # This parameter is required.
        self.role = role

    def validate(self):
        if self.metadata:
            self.metadata.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.content is not None:
            result['content'] = self.content

        if self.id is not None:
            result['id'] = self.id

        if self.metadata is not None:
            result['metadata'] = self.metadata.to_map()

        if self.role is not None:
            result['role'] = self.role

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('content') is not None:
            self.content = m.get('content')

        if m.get('id') is not None:
            self.id = m.get('id')

        if m.get('metadata') is not None:
            temp_model = main_models.GetSessionRunEventStreamResponseBodyEventMessagesMetadata()
            self.metadata = temp_model.from_map(m.get('metadata'))

        if m.get('role') is not None:
            self.role = m.get('role')

        return self

class GetSessionRunEventStreamResponseBodyEventMessagesMetadata(DaraModel):
    def __init__(
        self,
        runtime_input: main_models.GetSessionRunEventStreamResponseBodyEventMessagesMetadataRuntimeInput = None,
    ):
        # 按 inputId 关联这条补充的处理状态。
        self.runtime_input = runtime_input

    def validate(self):
        if self.runtime_input:
            self.runtime_input.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.runtime_input is not None:
            result['runtimeInput'] = self.runtime_input.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('runtimeInput') is not None:
            temp_model = main_models.GetSessionRunEventStreamResponseBodyEventMessagesMetadataRuntimeInput()
            self.runtime_input = temp_model.from_map(m.get('runtimeInput'))

        return self

class GetSessionRunEventStreamResponseBodyEventMessagesMetadataRuntimeInput(DaraModel):
    def __init__(
        self,
        input_id: str = None,
        ordinal: int = None,
        reply: str = None,
        status: str = None,
    ):
        # 调用方提交的补充输入标识。
        # 
        # This parameter is required.
        self.input_id = input_id
        # 该输入在目标轮内的受理顺序，从 1 开始。
        # 
        # This parameter is required.
        self.ordinal = ordinal
        # 服务端提供的处理说明，有值时返回。
        self.reply = reply
        # 这条补充输入的处理状态。
        # 
        # This parameter is required.
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.input_id is not None:
            result['inputId'] = self.input_id

        if self.ordinal is not None:
            result['ordinal'] = self.ordinal

        if self.reply is not None:
            result['reply'] = self.reply

        if self.status is not None:
            result['status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('inputId') is not None:
            self.input_id = m.get('inputId')

        if m.get('ordinal') is not None:
            self.ordinal = m.get('ordinal')

        if m.get('reply') is not None:
            self.reply = m.get('reply')

        if m.get('status') is not None:
            self.status = m.get('status')

        return self

