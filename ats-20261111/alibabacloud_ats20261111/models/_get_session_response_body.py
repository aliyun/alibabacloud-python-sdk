# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict, Any

from alibabacloud_ats20261111 import models as main_models
from darabonba.model import DaraModel

class GetSessionResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.GetSessionResponseBodyData = None,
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
            temp_model = main_models.GetSessionResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class GetSessionResponseBodyData(DaraModel):
    def __init__(
        self,
        active_run_id: str = None,
        archived: bool = None,
        archived_at: str = None,
        capabilities: main_models.GetSessionResponseBodyDataCapabilities = None,
        created_at: str = None,
        has_more: bool = None,
        last_sequence: str = None,
        latest_run_id: str = None,
        lifecycle_etag: str = None,
        messages: List[main_models.GetSessionResponseBodyDataMessages] = None,
        model_tier: str = None,
        next_token: str = None,
        pending_interrupt: main_models.GetSessionResponseBodyDataPendingInterrupt = None,
        requested_run: main_models.GetSessionResponseBodyDataRequestedRun = None,
        resource_refs: main_models.GetSessionResponseBodyDataResourceRefs = None,
        revision: int = None,
        session_id: str = None,
        tasks: List[main_models.GetSessionResponseBodyDataTasks] = None,
        thinking_option: str = None,
        title: str = None,
        updated_at: str = None,
    ):
        # 活跃运行 ID。
        self.active_run_id = active_run_id
        # 是否归档。
        # 
        # This parameter is required.
        self.archived = archived
        # 会话归档时间。仅在已归档且有时间记录时返回。
        self.archived_at = archived_at
        # 当前对象或工作空间支持的操作能力。
        # 
        # This parameter is required.
        self.capabilities = capabilities
        # 创建时刻，示例使用 ISO 8601 格式。
        # 
        # This parameter is required.
        self.created_at = created_at
        # 是否还有下一页。为 true 时使用返回的 NextToken 继续查询。
        # 
        # This parameter is required.
        self.has_more = has_more
        # 当前会话水位。重建指定轮快照后使用 RequestedRun.LastSequence 续流。
        # 
        # This parameter is required.
        self.last_sequence = last_sequence
        # 最新运行 ID。
        self.latest_run_id = latest_run_id
        # 当前生命周期版本标签。归档或删除前原样回传，保留标签内的引号。
        # 
        # This parameter is required.
        self.lifecycle_etag = lifecycle_etag
        # 从旧到新排列的近期消息。空会话返回空数组。
        # 
        # This parameter is required.
        self.messages = messages
        # 会话的新任务使用的模型档位。无法确定时省略。
        self.model_tier = model_tier
        # HasMore 为 true 时返回。在同一会话或相同列表筛选条件下原样续页。
        self.next_token = next_token
        # 待处理中断。
        self.pending_interrupt = pending_interrupt
        # 请求的运行。
        self.requested_run = requested_run
        # 资源引用列表。
        # 
        # This parameter is required.
        self.resource_refs = resource_refs
        # 修订版本。
        # 
        # This parameter is required.
        self.revision = revision
        # 会话 ID。
        # 
        # This parameter is required.
        self.session_id = session_id
        # 任务列表。
        # 
        # This parameter is required.
        self.tasks = tasks
        # 会话的新任务使用的思考选项。无法确定时省略。
        self.thinking_option = thinking_option
        # 标题。
        # 
        # This parameter is required.
        self.title = title
        # 更新时刻，示例使用 ISO 8601 格式。
        # 
        # This parameter is required.
        self.updated_at = updated_at

    def validate(self):
        if self.capabilities:
            self.capabilities.validate()
        if self.messages:
            for v1 in self.messages:
                 if v1:
                    v1.validate()
        if self.pending_interrupt:
            self.pending_interrupt.validate()
        if self.requested_run:
            self.requested_run.validate()
        if self.resource_refs:
            self.resource_refs.validate()
        if self.tasks:
            for v1 in self.tasks:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.active_run_id is not None:
            result['ActiveRunId'] = self.active_run_id

        if self.archived is not None:
            result['Archived'] = self.archived

        if self.archived_at is not None:
            result['ArchivedAt'] = self.archived_at

        if self.capabilities is not None:
            result['Capabilities'] = self.capabilities.to_map()

        if self.created_at is not None:
            result['CreatedAt'] = self.created_at

        if self.has_more is not None:
            result['HasMore'] = self.has_more

        if self.last_sequence is not None:
            result['LastSequence'] = self.last_sequence

        if self.latest_run_id is not None:
            result['LatestRunId'] = self.latest_run_id

        if self.lifecycle_etag is not None:
            result['LifecycleETag'] = self.lifecycle_etag

        result['Messages'] = []
        if self.messages is not None:
            for k1 in self.messages:
                result['Messages'].append(k1.to_map() if k1 else None)

        if self.model_tier is not None:
            result['ModelTier'] = self.model_tier

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.pending_interrupt is not None:
            result['PendingInterrupt'] = self.pending_interrupt.to_map()

        if self.requested_run is not None:
            result['RequestedRun'] = self.requested_run.to_map()

        if self.resource_refs is not None:
            result['ResourceRefs'] = self.resource_refs.to_map()

        if self.revision is not None:
            result['Revision'] = self.revision

        if self.session_id is not None:
            result['SessionId'] = self.session_id

        result['Tasks'] = []
        if self.tasks is not None:
            for k1 in self.tasks:
                result['Tasks'].append(k1.to_map() if k1 else None)

        if self.thinking_option is not None:
            result['ThinkingOption'] = self.thinking_option

        if self.title is not None:
            result['Title'] = self.title

        if self.updated_at is not None:
            result['UpdatedAt'] = self.updated_at

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ActiveRunId') is not None:
            self.active_run_id = m.get('ActiveRunId')

        if m.get('Archived') is not None:
            self.archived = m.get('Archived')

        if m.get('ArchivedAt') is not None:
            self.archived_at = m.get('ArchivedAt')

        if m.get('Capabilities') is not None:
            temp_model = main_models.GetSessionResponseBodyDataCapabilities()
            self.capabilities = temp_model.from_map(m.get('Capabilities'))

        if m.get('CreatedAt') is not None:
            self.created_at = m.get('CreatedAt')

        if m.get('HasMore') is not None:
            self.has_more = m.get('HasMore')

        if m.get('LastSequence') is not None:
            self.last_sequence = m.get('LastSequence')

        if m.get('LatestRunId') is not None:
            self.latest_run_id = m.get('LatestRunId')

        if m.get('LifecycleETag') is not None:
            self.lifecycle_etag = m.get('LifecycleETag')

        self.messages = []
        if m.get('Messages') is not None:
            for k1 in m.get('Messages'):
                temp_model = main_models.GetSessionResponseBodyDataMessages()
                self.messages.append(temp_model.from_map(k1))

        if m.get('ModelTier') is not None:
            self.model_tier = m.get('ModelTier')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('PendingInterrupt') is not None:
            temp_model = main_models.GetSessionResponseBodyDataPendingInterrupt()
            self.pending_interrupt = temp_model.from_map(m.get('PendingInterrupt'))

        if m.get('RequestedRun') is not None:
            temp_model = main_models.GetSessionResponseBodyDataRequestedRun()
            self.requested_run = temp_model.from_map(m.get('RequestedRun'))

        if m.get('ResourceRefs') is not None:
            temp_model = main_models.GetSessionResponseBodyDataResourceRefs()
            self.resource_refs = temp_model.from_map(m.get('ResourceRefs'))

        if m.get('Revision') is not None:
            self.revision = m.get('Revision')

        if m.get('SessionId') is not None:
            self.session_id = m.get('SessionId')

        self.tasks = []
        if m.get('Tasks') is not None:
            for k1 in m.get('Tasks'):
                temp_model = main_models.GetSessionResponseBodyDataTasks()
                self.tasks.append(temp_model.from_map(k1))

        if m.get('ThinkingOption') is not None:
            self.thinking_option = m.get('ThinkingOption')

        if m.get('Title') is not None:
            self.title = m.get('Title')

        if m.get('UpdatedAt') is not None:
            self.updated_at = m.get('UpdatedAt')

        return self

class GetSessionResponseBodyDataTasks(DaraModel):
    def __init__(
        self,
        business_task_ref: main_models.GetSessionResponseBodyDataTasksBusinessTaskRef = None,
        name: str = None,
        revision: int = None,
        stage: str = None,
        task_ref: main_models.GetSessionResponseBodyDataTasksTaskRef = None,
    ):
        # 业务任务引用。
        self.business_task_ref = business_task_ref
        # 名称。
        # 
        # This parameter is required.
        self.name = name
        # 修订版本。
        # 
        # This parameter is required.
        self.revision = revision
        # 处理阶段。
        # 
        # This parameter is required.
        self.stage = stage
        # 任务引用。
        # 
        # This parameter is required.
        self.task_ref = task_ref

    def validate(self):
        if self.business_task_ref:
            self.business_task_ref.validate()
        if self.task_ref:
            self.task_ref.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.business_task_ref is not None:
            result['BusinessTaskRef'] = self.business_task_ref.to_map()

        if self.name is not None:
            result['Name'] = self.name

        if self.revision is not None:
            result['Revision'] = self.revision

        if self.stage is not None:
            result['Stage'] = self.stage

        if self.task_ref is not None:
            result['TaskRef'] = self.task_ref.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BusinessTaskRef') is not None:
            temp_model = main_models.GetSessionResponseBodyDataTasksBusinessTaskRef()
            self.business_task_ref = temp_model.from_map(m.get('BusinessTaskRef'))

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Revision') is not None:
            self.revision = m.get('Revision')

        if m.get('Stage') is not None:
            self.stage = m.get('Stage')

        if m.get('TaskRef') is not None:
            temp_model = main_models.GetSessionResponseBodyDataTasksTaskRef()
            self.task_ref = temp_model.from_map(m.get('TaskRef'))

        return self

class GetSessionResponseBodyDataTasksTaskRef(DaraModel):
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

class GetSessionResponseBodyDataTasksBusinessTaskRef(DaraModel):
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

class GetSessionResponseBodyDataResourceRefs(DaraModel):
    def __init__(
        self,
        attachments: List[main_models.GetSessionResponseBodyDataResourceRefsAttachments] = None,
        knowledge_refs: List[main_models.GetSessionResponseBodyDataResourceRefsKnowledgeRefs] = None,
        test_object_refs: List[main_models.GetSessionResponseBodyDataResourceRefsTestObjectRefs] = None,
    ):
        # 附件列表。
        self.attachments = attachments
        # 会话历次运行累计引用的知识文件和目录。
        self.knowledge_refs = knowledge_refs
        # 测试对象引用列表。
        self.test_object_refs = test_object_refs

    def validate(self):
        if self.attachments:
            for v1 in self.attachments:
                 if v1:
                    v1.validate()
        if self.knowledge_refs:
            for v1 in self.knowledge_refs:
                 if v1:
                    v1.validate()
        if self.test_object_refs:
            for v1 in self.test_object_refs:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Attachments'] = []
        if self.attachments is not None:
            for k1 in self.attachments:
                result['Attachments'].append(k1.to_map() if k1 else None)

        result['KnowledgeRefs'] = []
        if self.knowledge_refs is not None:
            for k1 in self.knowledge_refs:
                result['KnowledgeRefs'].append(k1.to_map() if k1 else None)

        result['TestObjectRefs'] = []
        if self.test_object_refs is not None:
            for k1 in self.test_object_refs:
                result['TestObjectRefs'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.attachments = []
        if m.get('Attachments') is not None:
            for k1 in m.get('Attachments'):
                temp_model = main_models.GetSessionResponseBodyDataResourceRefsAttachments()
                self.attachments.append(temp_model.from_map(k1))

        self.knowledge_refs = []
        if m.get('KnowledgeRefs') is not None:
            for k1 in m.get('KnowledgeRefs'):
                temp_model = main_models.GetSessionResponseBodyDataResourceRefsKnowledgeRefs()
                self.knowledge_refs.append(temp_model.from_map(k1))

        self.test_object_refs = []
        if m.get('TestObjectRefs') is not None:
            for k1 in m.get('TestObjectRefs'):
                temp_model = main_models.GetSessionResponseBodyDataResourceRefsTestObjectRefs()
                self.test_object_refs.append(temp_model.from_map(k1))

        return self

class GetSessionResponseBodyDataResourceRefsTestObjectRefs(DaraModel):
    def __init__(
        self,
        digest: str = None,
        id: str = None,
        object_type: str = None,
        ref_type: str = None,
        revision: int = None,
    ):
        # 引用内容的摘要，用于核对所引用的版本。
        self.digest = digest
        # 所引用资源的标识，须与引用类型匹配。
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
        # 修订版本。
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

class GetSessionResponseBodyDataResourceRefsKnowledgeRefs(DaraModel):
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

class GetSessionResponseBodyDataResourceRefsAttachments(DaraModel):
    def __init__(
        self,
        upload_id: str = None,
        usage: str = None,
    ):
        # 上传 ID。
        # 
        # This parameter is required.
        self.upload_id = upload_id
        # 用量。
        # 
        # This parameter is required.
        self.usage = usage

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.upload_id is not None:
            result['UploadId'] = self.upload_id

        if self.usage is not None:
            result['Usage'] = self.usage

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('UploadId') is not None:
            self.upload_id = m.get('UploadId')

        if m.get('Usage') is not None:
            self.usage = m.get('Usage')

        return self

class GetSessionResponseBodyDataRequestedRun(DaraModel):
    def __init__(
        self,
        business_task_refs: List[main_models.GetSessionResponseBodyDataRequestedRunBusinessTaskRefs] = None,
        last_sequence: str = None,
        outcome: str = None,
        resolved_scopes: List[main_models.GetSessionResponseBodyDataRequestedRunResolvedScopes] = None,
        run_id: str = None,
        status: str = None,
        task_refs: List[main_models.GetSessionResponseBodyDataRequestedRunTaskRefs] = None,
    ):
        # 本轮持久化绑定的业务测试任务。无已验证的绑定时返回空数组。
        # 
        # This parameter is required.
        self.business_task_refs = business_task_refs
        # 同一读视图中指定轮次的水位，替换本地快照后用作续读 AfterSequence。
        # 
        # This parameter is required.
        self.last_sequence = last_sequence
        # 终态时提供。
        self.outcome = outcome
        # 此轮受理时固定的目录范围与目标信息。仅提交结构化范围时返回。
        self.resolved_scopes = resolved_scopes
        # 运行 ID。
        # 
        # This parameter is required.
        self.run_id = run_id
        # 当前资源或操作的处理状态。
        # 
        # This parameter is required.
        self.status = status
        # 任务引用列表。
        self.task_refs = task_refs

    def validate(self):
        if self.business_task_refs:
            for v1 in self.business_task_refs:
                 if v1:
                    v1.validate()
        if self.resolved_scopes:
            for v1 in self.resolved_scopes:
                 if v1:
                    v1.validate()
        if self.task_refs:
            for v1 in self.task_refs:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['BusinessTaskRefs'] = []
        if self.business_task_refs is not None:
            for k1 in self.business_task_refs:
                result['BusinessTaskRefs'].append(k1.to_map() if k1 else None)

        if self.last_sequence is not None:
            result['LastSequence'] = self.last_sequence

        if self.outcome is not None:
            result['Outcome'] = self.outcome

        result['ResolvedScopes'] = []
        if self.resolved_scopes is not None:
            for k1 in self.resolved_scopes:
                result['ResolvedScopes'].append(k1.to_map() if k1 else None)

        if self.run_id is not None:
            result['RunId'] = self.run_id

        if self.status is not None:
            result['Status'] = self.status

        result['TaskRefs'] = []
        if self.task_refs is not None:
            for k1 in self.task_refs:
                result['TaskRefs'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.business_task_refs = []
        if m.get('BusinessTaskRefs') is not None:
            for k1 in m.get('BusinessTaskRefs'):
                temp_model = main_models.GetSessionResponseBodyDataRequestedRunBusinessTaskRefs()
                self.business_task_refs.append(temp_model.from_map(k1))

        if m.get('LastSequence') is not None:
            self.last_sequence = m.get('LastSequence')

        if m.get('Outcome') is not None:
            self.outcome = m.get('Outcome')

        self.resolved_scopes = []
        if m.get('ResolvedScopes') is not None:
            for k1 in m.get('ResolvedScopes'):
                temp_model = main_models.GetSessionResponseBodyDataRequestedRunResolvedScopes()
                self.resolved_scopes.append(temp_model.from_map(k1))

        if m.get('RunId') is not None:
            self.run_id = m.get('RunId')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        self.task_refs = []
        if m.get('TaskRefs') is not None:
            for k1 in m.get('TaskRefs'):
                temp_model = main_models.GetSessionResponseBodyDataRequestedRunTaskRefs()
                self.task_refs.append(temp_model.from_map(k1))

        return self

class GetSessionResponseBodyDataRequestedRunTaskRefs(DaraModel):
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

class GetSessionResponseBodyDataRequestedRunResolvedScopes(DaraModel):
    def __init__(
        self,
        catalog_revision: int = None,
        features: List[main_models.GetSessionResponseBodyDataRequestedRunResolvedScopesFeatures] = None,
        mode: str = None,
        module_ids: List[str] = None,
        object_id: str = None,
        object_type: str = None,
    ):
        # 本轮受理时的对象功能目录修订号。
        # 
        # This parameter is required.
        self.catalog_revision = catalog_revision
        # This parameter is required.
        self.features = features
        # 提交轮次时选用的范围模式，取值为 modules 或 features。
        # 
        # This parameter is required.
        self.mode = mode
        # 固定范围包含的模块 ID 列表。
        # 
        # This parameter is required.
        self.module_ids = module_ids
        # 本轮固定范围所关联的测试对象 ID。
        # 
        # This parameter is required.
        self.object_id = object_id
        # 本轮固定范围所关联的对象类型。
        # 
        # This parameter is required.
        self.object_type = object_type

    def validate(self):
        if self.features:
            for v1 in self.features:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.catalog_revision is not None:
            result['CatalogRevision'] = self.catalog_revision

        result['Features'] = []
        if self.features is not None:
            for k1 in self.features:
                result['Features'].append(k1.to_map() if k1 else None)

        if self.mode is not None:
            result['Mode'] = self.mode

        if self.module_ids is not None:
            result['ModuleIds'] = self.module_ids

        if self.object_id is not None:
            result['ObjectId'] = self.object_id

        if self.object_type is not None:
            result['ObjectType'] = self.object_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CatalogRevision') is not None:
            self.catalog_revision = m.get('CatalogRevision')

        self.features = []
        if m.get('Features') is not None:
            for k1 in m.get('Features'):
                temp_model = main_models.GetSessionResponseBodyDataRequestedRunResolvedScopesFeatures()
                self.features.append(temp_model.from_map(k1))

        if m.get('Mode') is not None:
            self.mode = m.get('Mode')

        if m.get('ModuleIds') is not None:
            self.module_ids = m.get('ModuleIds')

        if m.get('ObjectId') is not None:
            self.object_id = m.get('ObjectId')

        if m.get('ObjectType') is not None:
            self.object_type = m.get('ObjectType')

        return self

class GetSessionResponseBodyDataRequestedRunResolvedScopesFeatures(DaraModel):
    def __init__(
        self,
        feature_id: str = None,
        module_id: str = None,
        module_name: str = None,
        name: str = None,
        revision: int = None,
        target_scope: main_models.GetSessionResponseBodyDataRequestedRunResolvedScopesFeaturesTargetScope = None,
    ):
        # 本轮固定的功能点 ID。
        # 
        # This parameter is required.
        self.feature_id = feature_id
        # 该功能点所属的模块 ID。
        # 
        # This parameter is required.
        self.module_id = module_id
        # 本轮受理时记录的模块名称。
        # 
        # This parameter is required.
        self.module_name = module_name
        # 本轮受理时记录的功能点名称。
        # 
        # This parameter is required.
        self.name = name
        # 本轮受理时固定的功能点修订号。
        # 
        # This parameter is required.
        self.revision = revision
        # This parameter is required.
        self.target_scope = target_scope

    def validate(self):
        if self.target_scope:
            self.target_scope.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.feature_id is not None:
            result['FeatureId'] = self.feature_id

        if self.module_id is not None:
            result['ModuleId'] = self.module_id

        if self.module_name is not None:
            result['ModuleName'] = self.module_name

        if self.name is not None:
            result['Name'] = self.name

        if self.revision is not None:
            result['Revision'] = self.revision

        if self.target_scope is not None:
            result['TargetScope'] = self.target_scope.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('FeatureId') is not None:
            self.feature_id = m.get('FeatureId')

        if m.get('ModuleId') is not None:
            self.module_id = m.get('ModuleId')

        if m.get('ModuleName') is not None:
            self.module_name = m.get('ModuleName')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Revision') is not None:
            self.revision = m.get('Revision')

        if m.get('TargetScope') is not None:
            temp_model = main_models.GetSessionResponseBodyDataRequestedRunResolvedScopesFeaturesTargetScope()
            self.target_scope = temp_model.from_map(m.get('TargetScope'))

        return self

class GetSessionResponseBodyDataRequestedRunResolvedScopesFeaturesTargetScope(DaraModel):
    def __init__(
        self,
        apis: List[main_models.GetSessionResponseBodyDataRequestedRunResolvedScopesFeaturesTargetScopeApis] = None,
        config_ids: List[str] = None,
        scenarios: List[main_models.GetSessionResponseBodyDataRequestedRunResolvedScopesFeaturesTargetScopeScenarios] = None,
        target_ids: List[str] = None,
    ):
        self.apis = apis
        # 固定范围引用的接入配置 ID 列表。
        self.config_ids = config_ids
        self.scenarios = scenarios
        # 固定范围引用的目标 ID 列表。
        self.target_ids = target_ids

    def validate(self):
        if self.apis:
            for v1 in self.apis:
                 if v1:
                    v1.validate()
        if self.scenarios:
            for v1 in self.scenarios:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Apis'] = []
        if self.apis is not None:
            for k1 in self.apis:
                result['Apis'].append(k1.to_map() if k1 else None)

        if self.config_ids is not None:
            result['ConfigIds'] = self.config_ids

        result['Scenarios'] = []
        if self.scenarios is not None:
            for k1 in self.scenarios:
                result['Scenarios'].append(k1.to_map() if k1 else None)

        if self.target_ids is not None:
            result['TargetIds'] = self.target_ids

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.apis = []
        if m.get('Apis') is not None:
            for k1 in m.get('Apis'):
                temp_model = main_models.GetSessionResponseBodyDataRequestedRunResolvedScopesFeaturesTargetScopeApis()
                self.apis.append(temp_model.from_map(k1))

        if m.get('ConfigIds') is not None:
            self.config_ids = m.get('ConfigIds')

        self.scenarios = []
        if m.get('Scenarios') is not None:
            for k1 in m.get('Scenarios'):
                temp_model = main_models.GetSessionResponseBodyDataRequestedRunResolvedScopesFeaturesTargetScopeScenarios()
                self.scenarios.append(temp_model.from_map(k1))

        if m.get('TargetIds') is not None:
            self.target_ids = m.get('TargetIds')

        return self

class GetSessionResponseBodyDataRequestedRunResolvedScopesFeaturesTargetScopeScenarios(DaraModel):
    def __init__(
        self,
        constraints: List[str] = None,
        expected: str = None,
        id: str = None,
        name: str = None,
        operations: List[main_models.GetSessionResponseBodyDataRequestedRunResolvedScopesFeaturesTargetScopeScenariosOperations] = None,
        required_assertions: List[str] = None,
    ):
        # 该业务场景的执行约束列表。
        self.constraints = constraints
        # 业务场景的预期结果，有值时返回。
        self.expected = expected
        # 本轮固定的业务场景 ID。
        # 
        # This parameter is required.
        self.id = id
        # 本轮固定的业务场景名称。
        # 
        # This parameter is required.
        self.name = name
        self.operations = operations
        # 该业务场景必须验证的断言列表。
        self.required_assertions = required_assertions

    def validate(self):
        if self.operations:
            for v1 in self.operations:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.constraints is not None:
            result['Constraints'] = self.constraints

        if self.expected is not None:
            result['Expected'] = self.expected

        if self.id is not None:
            result['Id'] = self.id

        if self.name is not None:
            result['Name'] = self.name

        result['Operations'] = []
        if self.operations is not None:
            for k1 in self.operations:
                result['Operations'].append(k1.to_map() if k1 else None)

        if self.required_assertions is not None:
            result['RequiredAssertions'] = self.required_assertions

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Constraints') is not None:
            self.constraints = m.get('Constraints')

        if m.get('Expected') is not None:
            self.expected = m.get('Expected')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        self.operations = []
        if m.get('Operations') is not None:
            for k1 in m.get('Operations'):
                temp_model = main_models.GetSessionResponseBodyDataRequestedRunResolvedScopesFeaturesTargetScopeScenariosOperations()
                self.operations.append(temp_model.from_map(k1))

        if m.get('RequiredAssertions') is not None:
            self.required_assertions = m.get('RequiredAssertions')

        return self

class GetSessionResponseBodyDataRequestedRunResolvedScopesFeaturesTargetScopeScenariosOperations(DaraModel):
    def __init__(
        self,
        access_config_key: str = None,
        config_id: str = None,
        documented_only: bool = None,
        method: str = None,
        operation_id: str = None,
        path: str = None,
        target_id: str = None,
    ):
        # 该接口操作绑定的接入配置键，有值时返回。
        self.access_config_key = access_config_key
        # 该接口操作绑定的接入配置 ID，有值时返回。
        self.config_id = config_id
        self.documented_only = documented_only
        # 该接口操作的 HTTP 方法。
        # 
        # This parameter is required.
        self.method = method
        # 关联接口操作的标识，有值时返回。
        self.operation_id = operation_id
        # 该接口操作的相对路径，可以包含路径参数。
        # 
        # This parameter is required.
        self.path = path
        # 该接口操作绑定的目标 ID，有值时返回。
        self.target_id = target_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.access_config_key is not None:
            result['AccessConfigKey'] = self.access_config_key

        if self.config_id is not None:
            result['ConfigId'] = self.config_id

        if self.documented_only is not None:
            result['DocumentedOnly'] = self.documented_only

        if self.method is not None:
            result['Method'] = self.method

        if self.operation_id is not None:
            result['OperationId'] = self.operation_id

        if self.path is not None:
            result['Path'] = self.path

        if self.target_id is not None:
            result['TargetId'] = self.target_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccessConfigKey') is not None:
            self.access_config_key = m.get('AccessConfigKey')

        if m.get('ConfigId') is not None:
            self.config_id = m.get('ConfigId')

        if m.get('DocumentedOnly') is not None:
            self.documented_only = m.get('DocumentedOnly')

        if m.get('Method') is not None:
            self.method = m.get('Method')

        if m.get('OperationId') is not None:
            self.operation_id = m.get('OperationId')

        if m.get('Path') is not None:
            self.path = m.get('Path')

        if m.get('TargetId') is not None:
            self.target_id = m.get('TargetId')

        return self

class GetSessionResponseBodyDataRequestedRunResolvedScopesFeaturesTargetScopeApis(DaraModel):
    def __init__(
        self,
        access_config_key: str = None,
        config_id: str = None,
        documented_only: bool = None,
        method: str = None,
        operation_id: str = None,
        path: str = None,
        target_id: str = None,
    ):
        # 该接口操作绑定的接入配置键，有值时返回。
        self.access_config_key = access_config_key
        # 该接口操作绑定的接入配置 ID，有值时返回。
        self.config_id = config_id
        self.documented_only = documented_only
        # 该接口操作的 HTTP 方法。
        # 
        # This parameter is required.
        self.method = method
        # 关联接口操作的标识，有值时返回。
        self.operation_id = operation_id
        # 该接口操作的相对路径，可以包含路径参数。
        # 
        # This parameter is required.
        self.path = path
        # 该接口操作绑定的目标 ID，有值时返回。
        self.target_id = target_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.access_config_key is not None:
            result['AccessConfigKey'] = self.access_config_key

        if self.config_id is not None:
            result['ConfigId'] = self.config_id

        if self.documented_only is not None:
            result['DocumentedOnly'] = self.documented_only

        if self.method is not None:
            result['Method'] = self.method

        if self.operation_id is not None:
            result['OperationId'] = self.operation_id

        if self.path is not None:
            result['Path'] = self.path

        if self.target_id is not None:
            result['TargetId'] = self.target_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccessConfigKey') is not None:
            self.access_config_key = m.get('AccessConfigKey')

        if m.get('ConfigId') is not None:
            self.config_id = m.get('ConfigId')

        if m.get('DocumentedOnly') is not None:
            self.documented_only = m.get('DocumentedOnly')

        if m.get('Method') is not None:
            self.method = m.get('Method')

        if m.get('OperationId') is not None:
            self.operation_id = m.get('OperationId')

        if m.get('Path') is not None:
            self.path = m.get('Path')

        if m.get('TargetId') is not None:
            self.target_id = m.get('TargetId')

        return self

class GetSessionResponseBodyDataRequestedRunBusinessTaskRefs(DaraModel):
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

class GetSessionResponseBodyDataPendingInterrupt(DaraModel):
    def __init__(
        self,
        answer_schema: Dict[str, Any] = None,
        authorization_scope: main_models.GetSessionResponseBodyDataPendingInterruptAuthorizationScope = None,
        business_task_ref: main_models.GetSessionResponseBodyDataPendingInterruptBusinessTaskRef = None,
        decision_kind: str = None,
        description: str = None,
        execution_strategy: main_models.GetSessionResponseBodyDataPendingInterruptExecutionStrategy = None,
        expires_at: str = None,
        interrupt_id: str = None,
        plan_revision: int = None,
        scope_digest: str = None,
        scope_revision: int = None,
        target_task_ref: main_models.GetSessionResponseBodyDataPendingInterruptTargetTaskRef = None,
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
            temp_model = main_models.GetSessionResponseBodyDataPendingInterruptAuthorizationScope()
            self.authorization_scope = temp_model.from_map(m.get('AuthorizationScope'))

        if m.get('BusinessTaskRef') is not None:
            temp_model = main_models.GetSessionResponseBodyDataPendingInterruptBusinessTaskRef()
            self.business_task_ref = temp_model.from_map(m.get('BusinessTaskRef'))

        if m.get('DecisionKind') is not None:
            self.decision_kind = m.get('DecisionKind')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('ExecutionStrategy') is not None:
            temp_model = main_models.GetSessionResponseBodyDataPendingInterruptExecutionStrategy()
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
            temp_model = main_models.GetSessionResponseBodyDataPendingInterruptTargetTaskRef()
            self.target_task_ref = temp_model.from_map(m.get('TargetTaskRef'))

        return self

class GetSessionResponseBodyDataPendingInterruptTargetTaskRef(DaraModel):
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

class GetSessionResponseBodyDataPendingInterruptExecutionStrategy(DaraModel):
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

class GetSessionResponseBodyDataPendingInterruptBusinessTaskRef(DaraModel):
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

class GetSessionResponseBodyDataPendingInterruptAuthorizationScope(DaraModel):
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

class GetSessionResponseBodyDataMessages(DaraModel):
    def __init__(
        self,
        created_at: str = None,
        message_id: str = None,
        role: str = None,
        run_id: str = None,
        runtime_input: main_models.GetSessionResponseBodyDataMessagesRuntimeInput = None,
        text: str = None,
    ):
        # 创建时刻，示例使用 ISO 8601 格式。
        self.created_at = created_at
        # 不透明字符串。适用于用户及服务端分配的助手消息标识。
        # 
        # This parameter is required.
        self.message_id = message_id
        # 角色。
        # 
        # This parameter is required.
        self.role = role
        # 运行 ID。
        self.run_id = run_id
        # 仅补充输入消息携带，状态变化时按 InputId 更新对应消息。
        self.runtime_input = runtime_input
        # 文本。
        self.text = text

    def validate(self):
        if self.runtime_input:
            self.runtime_input.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.created_at is not None:
            result['CreatedAt'] = self.created_at

        if self.message_id is not None:
            result['MessageId'] = self.message_id

        if self.role is not None:
            result['Role'] = self.role

        if self.run_id is not None:
            result['RunId'] = self.run_id

        if self.runtime_input is not None:
            result['RuntimeInput'] = self.runtime_input.to_map()

        if self.text is not None:
            result['Text'] = self.text

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CreatedAt') is not None:
            self.created_at = m.get('CreatedAt')

        if m.get('MessageId') is not None:
            self.message_id = m.get('MessageId')

        if m.get('Role') is not None:
            self.role = m.get('Role')

        if m.get('RunId') is not None:
            self.run_id = m.get('RunId')

        if m.get('RuntimeInput') is not None:
            temp_model = main_models.GetSessionResponseBodyDataMessagesRuntimeInput()
            self.runtime_input = temp_model.from_map(m.get('RuntimeInput'))

        if m.get('Text') is not None:
            self.text = m.get('Text')

        return self

class GetSessionResponseBodyDataMessagesRuntimeInput(DaraModel):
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
            result['InputId'] = self.input_id

        if self.ordinal is not None:
            result['Ordinal'] = self.ordinal

        if self.reply is not None:
            result['Reply'] = self.reply

        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('InputId') is not None:
            self.input_id = m.get('InputId')

        if m.get('Ordinal') is not None:
            self.ordinal = m.get('Ordinal')

        if m.get('Reply') is not None:
            self.reply = m.get('Reply')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

class GetSessionResponseBodyDataCapabilities(DaraModel):
    def __init__(
        self,
        actions: List[str] = None,
        object_types: List[main_models.GetSessionResponseBodyDataCapabilitiesObjectTypes] = None,
        protocol_version: str = None,
        runtime_input_version: int = None,
        supports_event_resume: bool = None,
        upload_purposes: List[str] = None,
    ):
        # 操作列表。
        # 
        # This parameter is required.
        self.actions = actions
        # 对象类型列表。
        self.object_types = object_types
        # 协议版本。
        self.protocol_version = protocol_version
        # 运行时输入版本。
        # 
        # This parameter is required.
        self.runtime_input_version = runtime_input_version
        # 是否支持事件恢复。
        # 
        # This parameter is required.
        self.supports_event_resume = supports_event_resume
        # 上传用途列表。
        self.upload_purposes = upload_purposes

    def validate(self):
        if self.object_types:
            for v1 in self.object_types:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.actions is not None:
            result['Actions'] = self.actions

        result['ObjectTypes'] = []
        if self.object_types is not None:
            for k1 in self.object_types:
                result['ObjectTypes'].append(k1.to_map() if k1 else None)

        if self.protocol_version is not None:
            result['ProtocolVersion'] = self.protocol_version

        if self.runtime_input_version is not None:
            result['RuntimeInputVersion'] = self.runtime_input_version

        if self.supports_event_resume is not None:
            result['SupportsEventResume'] = self.supports_event_resume

        if self.upload_purposes is not None:
            result['UploadPurposes'] = self.upload_purposes

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Actions') is not None:
            self.actions = m.get('Actions')

        self.object_types = []
        if m.get('ObjectTypes') is not None:
            for k1 in m.get('ObjectTypes'):
                temp_model = main_models.GetSessionResponseBodyDataCapabilitiesObjectTypes()
                self.object_types.append(temp_model.from_map(k1))

        if m.get('ProtocolVersion') is not None:
            self.protocol_version = m.get('ProtocolVersion')

        if m.get('RuntimeInputVersion') is not None:
            self.runtime_input_version = m.get('RuntimeInputVersion')

        if m.get('SupportsEventResume') is not None:
            self.supports_event_resume = m.get('SupportsEventResume')

        if m.get('UploadPurposes') is not None:
            self.upload_purposes = m.get('UploadPurposes')

        return self

class GetSessionResponseBodyDataCapabilitiesObjectTypes(DaraModel):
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

