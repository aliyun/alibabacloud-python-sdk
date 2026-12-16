# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dataworks_public20240518 import models as main_models
from darabonba.model import DaraModel

class UpdateKnowledgeBaseBuildTaskRequest(DaraModel):
    def __init__(
        self,
        content_locale: str = None,
        description: str = None,
        input: main_models.UpdateKnowledgeBaseBuildTaskRequestInput = None,
        knowledge_base_id: str = None,
        llm_model: str = None,
        name: str = None,
        project_id: int = None,
        runtime_resource: main_models.UpdateKnowledgeBaseBuildTaskRequestRuntimeResource = None,
        task_id: str = None,
        trigger: main_models.UpdateKnowledgeBaseBuildTaskRequestTrigger = None,
    ):
        # The content language.
        self.content_locale = content_locale
        # The new description.
        self.description = description
        # The new input configuration that completely replaces the original input.
        self.input = input
        # The ID of the knowledge base that the task belongs to.
        # 
        # This parameter is required.
        self.knowledge_base_id = knowledge_base_id
        # The specific model ID or AUTO.
        self.llm_model = llm_model
        # The new name of the task.
        self.name = name
        # The workspace used for future runs.
        self.project_id = project_id
        # Updates the runtime resources based on the submitted fields. If ResourceGroupId or Cu is not provided, the original value is retained.
        self.runtime_resource = runtime_resource
        # The task ID.
        # 
        # This parameter is required.
        self.task_id = task_id
        # The new trigger configuration that completely replaces the original trigger.
        self.trigger = trigger

    def validate(self):
        if self.input:
            self.input.validate()
        if self.runtime_resource:
            self.runtime_resource.validate()
        if self.trigger:
            self.trigger.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.content_locale is not None:
            result['ContentLocale'] = self.content_locale

        if self.description is not None:
            result['Description'] = self.description

        if self.input is not None:
            result['Input'] = self.input.to_map()

        if self.knowledge_base_id is not None:
            result['KnowledgeBaseId'] = self.knowledge_base_id

        if self.llm_model is not None:
            result['LlmModel'] = self.llm_model

        if self.name is not None:
            result['Name'] = self.name

        if self.project_id is not None:
            result['ProjectId'] = self.project_id

        if self.runtime_resource is not None:
            result['RuntimeResource'] = self.runtime_resource.to_map()

        if self.task_id is not None:
            result['TaskId'] = self.task_id

        if self.trigger is not None:
            result['Trigger'] = self.trigger.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ContentLocale') is not None:
            self.content_locale = m.get('ContentLocale')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('Input') is not None:
            temp_model = main_models.UpdateKnowledgeBaseBuildTaskRequestInput()
            self.input = temp_model.from_map(m.get('Input'))

        if m.get('KnowledgeBaseId') is not None:
            self.knowledge_base_id = m.get('KnowledgeBaseId')

        if m.get('LlmModel') is not None:
            self.llm_model = m.get('LlmModel')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        if m.get('RuntimeResource') is not None:
            temp_model = main_models.UpdateKnowledgeBaseBuildTaskRequestRuntimeResource()
            self.runtime_resource = temp_model.from_map(m.get('RuntimeResource'))

        if m.get('TaskId') is not None:
            self.task_id = m.get('TaskId')

        if m.get('Trigger') is not None:
            temp_model = main_models.UpdateKnowledgeBaseBuildTaskRequestTrigger()
            self.trigger = temp_model.from_map(m.get('Trigger'))

        return self

class UpdateKnowledgeBaseBuildTaskRequestTrigger(DaraModel):
    def __init__(
        self,
        cron: str = None,
        enabled: bool = None,
        mode: str = None,
    ):
        # The DataWorks scheduling cron expression. This parameter is only provided when Mode is set to PERIODIC.
        self.cron = cron
        # Specifies whether to enable or disable periodic automatic triggering. This parameter is only provided when Mode is set to PERIODIC and does not indicate the instance status.
        self.enabled = enabled
        # The trigger mode. Valid values: MANUAL and PERIODIC. Automatic creation of instances is not supported for manual nodes.
        self.mode = mode

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cron is not None:
            result['Cron'] = self.cron

        if self.enabled is not None:
            result['Enabled'] = self.enabled

        if self.mode is not None:
            result['Mode'] = self.mode

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Cron') is not None:
            self.cron = m.get('Cron')

        if m.get('Enabled') is not None:
            self.enabled = m.get('Enabled')

        if m.get('Mode') is not None:
            self.mode = m.get('Mode')

        return self

class UpdateKnowledgeBaseBuildTaskRequestRuntimeResource(DaraModel):
    def __init__(
        self,
        cu: int = None,
        resource_group_id: str = None,
    ):
        # The number of compute units (CUs) for the builder. Valid values: 4 to 16. If omitted when creating the task, the default is 4. Read operations return the effective value.
        self.cu = cu
        # The DataWorks resource group ID used by the actual builder nodes. The server validates that this resource group is available in the workspace corresponding to the top-level ProjectId of the task.
        self.resource_group_id = resource_group_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cu is not None:
            result['Cu'] = self.cu

        if self.resource_group_id is not None:
            result['ResourceGroupId'] = self.resource_group_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Cu') is not None:
            self.cu = m.get('Cu')

        if m.get('ResourceGroupId') is not None:
            self.resource_group_id = m.get('ResourceGroupId')

        return self

class UpdateKnowledgeBaseBuildTaskRequestInput(DaraModel):
    def __init__(
        self,
        entities: List[main_models.UpdateKnowledgeBaseBuildTaskRequestInputEntities] = None,
        knowledge_object_ids: List[str] = None,
        project_ids: List[int] = None,
        source_ids: List[str] = None,
        yaml_upload_id: str = None,
    ):
        # The Data Map entities such as databases, schemas, and tables selected for data asset-scoped builds. The list cannot be empty and must contain unique values.
        self.entities = entities
        # Required when building from document objects in the current knowledge base. The list cannot be empty and must contain unique values. Each item is the KnowledgeObjectId of a document with Type=DOCUMENT in the current knowledge base. Do not mix this with SourceIds used for external connector synchronization scopes.
        self.knowledge_object_ids = knowledge_object_ids
        # The DataWorks workspace IDs selected for workspace-scoped builds. The list cannot be empty and must contain unique values.
        self.project_ids = project_ids
        # The IDs of registered sources in the current knowledge base. The list must contain unique values. Whether this parameter is required and the allowed source types depend on the task input scenario. For more information, see the following table.
        self.source_ids = source_ids
        # The YAML upload session ID in the current knowledge base used for SEMANTIC_MODEL import tasks. This ID is bound when the task is created and cannot be mixed with other input scopes.
        self.yaml_upload_id = yaml_upload_id

    def validate(self):
        if self.entities:
            for v1 in self.entities:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Entities'] = []
        if self.entities is not None:
            for k1 in self.entities:
                result['Entities'].append(k1.to_map() if k1 else None)

        if self.knowledge_object_ids is not None:
            result['KnowledgeObjectIds'] = self.knowledge_object_ids

        if self.project_ids is not None:
            result['ProjectIds'] = self.project_ids

        if self.source_ids is not None:
            result['SourceIds'] = self.source_ids

        if self.yaml_upload_id is not None:
            result['YamlUploadId'] = self.yaml_upload_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.entities = []
        if m.get('Entities') is not None:
            for k1 in m.get('Entities'):
                temp_model = main_models.UpdateKnowledgeBaseBuildTaskRequestInputEntities()
                self.entities.append(temp_model.from_map(k1))

        if m.get('KnowledgeObjectIds') is not None:
            self.knowledge_object_ids = m.get('KnowledgeObjectIds')

        if m.get('ProjectIds') is not None:
            self.project_ids = m.get('ProjectIds')

        if m.get('SourceIds') is not None:
            self.source_ids = m.get('SourceIds')

        if m.get('YamlUploadId') is not None:
            self.yaml_upload_id = m.get('YamlUploadId')

        return self

class UpdateKnowledgeBaseBuildTaskRequestInputEntities(DaraModel):
    def __init__(
        self,
        entity_id: str = None,
        entity_type: str = None,
    ):
        # The metadata entity ID returned by Data Map. The client must pass this value as is without concatenating database, schema, or table identifiers.
        self.entity_id = entity_id
        # The entity level, such as DATABASE, SCHEMA, or TABLE. The server validates this value based on Data Map identities. The presence of an enum value does not guarantee that all engines support it.
        self.entity_type = entity_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.entity_id is not None:
            result['EntityId'] = self.entity_id

        if self.entity_type is not None:
            result['EntityType'] = self.entity_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EntityId') is not None:
            self.entity_id = m.get('EntityId')

        if m.get('EntityType') is not None:
            self.entity_type = m.get('EntityType')

        return self

