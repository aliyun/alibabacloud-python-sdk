# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict, Any, List

from alibabacloud_ats20261111 import models as main_models
from darabonba.model import DaraModel

class StartSessionRunRequest(DaraModel):
    def __init__(
        self,
        message: main_models.StartSessionRunRequestMessage = None,
        resources: main_models.StartSessionRunRequestResources = None,
        resume: main_models.StartSessionRunRequestResume = None,
        run_id: str = None,
        session_id: str = None,
        workspace_id: str = None,
    ):
        # 与 Resume 恰选一项，携带用户本轮的新问题。
        self.message = message
        # 本轮使用的工作空间资源引用，可省略。已解析的文档或图片使用 KnowledgeRefs。
        self.resources = resources
        # 与 Message 恰选一项，依据 GetSession 或 STATE_SNAPSHOT 的 PendingInterrupt 回复，使用新的 RunId。
        self.resume = resume
        # 调用方为一轮生成并保存的 UUID。按该轮查询、取消或重试时复用。
        # 
        # This parameter is required.
        self.run_id = run_id
        # CreateSession 返回的 Data.SessionId。
        # 
        # This parameter is required.
        self.session_id = session_id
        # 从授权工作空间配置或 ListWorkspaces 取得的 UUID。
        # 
        # This parameter is required.
        self.workspace_id = workspace_id

    def validate(self):
        if self.message:
            self.message.validate()
        if self.resources:
            self.resources.validate()
        if self.resume:
            self.resume.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.message is not None:
            result['Message'] = self.message.to_map()

        if self.resources is not None:
            result['Resources'] = self.resources.to_map()

        if self.resume is not None:
            result['Resume'] = self.resume.to_map()

        if self.run_id is not None:
            result['RunId'] = self.run_id

        if self.session_id is not None:
            result['SessionId'] = self.session_id

        if self.workspace_id is not None:
            result['WorkspaceId'] = self.workspace_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Message') is not None:
            temp_model = main_models.StartSessionRunRequestMessage()
            self.message = temp_model.from_map(m.get('Message'))

        if m.get('Resources') is not None:
            temp_model = main_models.StartSessionRunRequestResources()
            self.resources = temp_model.from_map(m.get('Resources'))

        if m.get('Resume') is not None:
            temp_model = main_models.StartSessionRunRequestResume()
            self.resume = temp_model.from_map(m.get('Resume'))

        if m.get('RunId') is not None:
            self.run_id = m.get('RunId')

        if m.get('SessionId') is not None:
            self.session_id = m.get('SessionId')

        if m.get('WorkspaceId') is not None:
            self.workspace_id = m.get('WorkspaceId')

        return self

class StartSessionRunRequestResume(DaraModel):
    def __init__(
        self,
        interrupt_id: str = None,
        payload: Dict[str, Any] = None,
        status: str = None,
        target_task_ref: main_models.StartSessionRunRequestResumeTargetTaskRef = None,
    ):
        # 复制当前 PendingInterrupt.InterruptId。
        # 
        # This parameter is required.
        self.interrupt_id = interrupt_id
        # 用户按当前 AnswerSchema 提供的答案。保留任意 JSON 键和值。
        self.payload = payload
        # resolved 时须传符合 AnswerSchema 的 Payload。cancelled 时省略 Payload。
        # 
        # This parameter is required.
        self.status = status
        # 原样复制 PendingInterrupt.TargetTaskRef，包括其 SessionId（若有）。
        # 
        # This parameter is required.
        self.target_task_ref = target_task_ref

    def validate(self):
        if self.target_task_ref:
            self.target_task_ref.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.interrupt_id is not None:
            result['InterruptId'] = self.interrupt_id

        if self.payload is not None:
            result['Payload'] = self.payload

        if self.status is not None:
            result['Status'] = self.status

        if self.target_task_ref is not None:
            result['TargetTaskRef'] = self.target_task_ref.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('InterruptId') is not None:
            self.interrupt_id = m.get('InterruptId')

        if m.get('Payload') is not None:
            self.payload = m.get('Payload')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('TargetTaskRef') is not None:
            temp_model = main_models.StartSessionRunRequestResumeTargetTaskRef()
            self.target_task_ref = temp_model.from_map(m.get('TargetTaskRef'))

        return self

class StartSessionRunRequestResumeTargetTaskRef(DaraModel):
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

class StartSessionRunRequestResources(DaraModel):
    def __init__(
        self,
        attachments: List[main_models.StartSessionRunRequestResourcesAttachments] = None,
        knowledge_refs: List[main_models.StartSessionRunRequestResourcesKnowledgeRefs] = None,
        test_object_refs: List[main_models.StartSessionRunRequestResourcesTestObjectRefs] = None,
    ):
        # 引用已完成上传的文件。临时测试输入使用 CHAT_ATTACHMENT 返回的 UploadId 和 Usage=test_input。
        self.attachments = attachments
        # 最多 10 项。每项传 KnowledgeBaseId，另从 FileId 或 DirectoryPath 中恰选一项。
        self.knowledge_refs = knowledge_refs
        # 从测试对象查询取得。current_object 仅引用当前对象。agent_snapshot 使用 ObjectType=agent，并携带对应 Revision 和 Digest。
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
                temp_model = main_models.StartSessionRunRequestResourcesAttachments()
                self.attachments.append(temp_model.from_map(k1))

        self.knowledge_refs = []
        if m.get('KnowledgeRefs') is not None:
            for k1 in m.get('KnowledgeRefs'):
                temp_model = main_models.StartSessionRunRequestResourcesKnowledgeRefs()
                self.knowledge_refs.append(temp_model.from_map(k1))

        self.test_object_refs = []
        if m.get('TestObjectRefs') is not None:
            for k1 in m.get('TestObjectRefs'):
                temp_model = main_models.StartSessionRunRequestResourcesTestObjectRefs()
                self.test_object_refs.append(temp_model.from_map(k1))

        return self

class StartSessionRunRequestResourcesTestObjectRefs(DaraModel):
    def __init__(
        self,
        digest: str = None,
        id: str = None,
        object_type: str = None,
        ref_type: str = None,
        revision: int = None,
        selection: main_models.StartSessionRunRequestResourcesTestObjectRefsSelection = None,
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
        # 为当前对象的新消息选择模块（含子模块）或功能，可提交预期功能修订。服务在受理时固定范围，执行仍需授权。
        self.selection = selection

    def validate(self):
        if self.selection:
            self.selection.validate()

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

        if self.selection is not None:
            result['Selection'] = self.selection.to_map()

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

        if m.get('Selection') is not None:
            temp_model = main_models.StartSessionRunRequestResourcesTestObjectRefsSelection()
            self.selection = temp_model.from_map(m.get('Selection'))

        return self

class StartSessionRunRequestResourcesTestObjectRefsSelection(DaraModel):
    def __init__(
        self,
        feature_ids: List[str] = None,
        feature_revisions: List[main_models.StartSessionRunRequestResourcesTestObjectRefsSelectionFeatureRevisions] = None,
        mode: str = None,
        module_ids: List[str] = None,
    ):
        # Mode 为 features 时使用。传入所选功能点的 ID 列表。
        self.feature_ids = feature_ids
        self.feature_revisions = feature_revisions
        # 提交 Selection 时必填。modules 按模块选择，features 按功能点选择。
        self.mode = mode
        # Mode 为 modules 时使用。传入所选模块的 ID 列表。
        self.module_ids = module_ids

    def validate(self):
        if self.feature_revisions:
            for v1 in self.feature_revisions:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.feature_ids is not None:
            result['FeatureIds'] = self.feature_ids

        result['FeatureRevisions'] = []
        if self.feature_revisions is not None:
            for k1 in self.feature_revisions:
                result['FeatureRevisions'].append(k1.to_map() if k1 else None)

        if self.mode is not None:
            result['Mode'] = self.mode

        if self.module_ids is not None:
            result['ModuleIds'] = self.module_ids

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('FeatureIds') is not None:
            self.feature_ids = m.get('FeatureIds')

        self.feature_revisions = []
        if m.get('FeatureRevisions') is not None:
            for k1 in m.get('FeatureRevisions'):
                temp_model = main_models.StartSessionRunRequestResourcesTestObjectRefsSelectionFeatureRevisions()
                self.feature_revisions.append(temp_model.from_map(k1))

        if m.get('Mode') is not None:
            self.mode = m.get('Mode')

        if m.get('ModuleIds') is not None:
            self.module_ids = m.get('ModuleIds')

        return self

class StartSessionRunRequestResourcesTestObjectRefsSelectionFeatureRevisions(DaraModel):
    def __init__(
        self,
        feature_id: str = None,
        revision: int = None,
    ):
        # 每个 FeatureRevisions 条目必填。填写要校验修订号的功能点 ID。
        self.feature_id = feature_id
        # 每个 FeatureRevisions 条目必填。填写预期的功能点修订号。
        self.revision = revision

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.feature_id is not None:
            result['FeatureId'] = self.feature_id

        if self.revision is not None:
            result['Revision'] = self.revision

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('FeatureId') is not None:
            self.feature_id = m.get('FeatureId')

        if m.get('Revision') is not None:
            self.revision = m.get('Revision')

        return self

class StartSessionRunRequestResourcesKnowledgeRefs(DaraModel):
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

class StartSessionRunRequestResourcesAttachments(DaraModel):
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

class StartSessionRunRequestMessage(DaraModel):
    def __init__(
        self,
        message_id: str = None,
        text: str = None,
    ):
        # 可选用户消息 UUID。省略时根据 SessionId 和 RunId 稳定派生。原样重试时保留原选择。
        self.message_id = message_id
        # 用户的非空白问题，长度为 1–200000 个 UTF-16 码元。超长时返回 InvalidText。
        # 
        # This parameter is required.
        self.text = text

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.message_id is not None:
            result['MessageId'] = self.message_id

        if self.text is not None:
            result['Text'] = self.text

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('MessageId') is not None:
            self.message_id = m.get('MessageId')

        if m.get('Text') is not None:
            self.text = m.get('Text')

        return self

