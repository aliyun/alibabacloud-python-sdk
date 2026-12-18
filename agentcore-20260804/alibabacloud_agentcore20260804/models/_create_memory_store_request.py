# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_agentcore20260804 import models as main_models
from darabonba.model import DaraModel

class CreateMemoryStoreRequest(DaraModel):
    def __init__(
        self,
        body: main_models.CreateMemoryStoreRequestBody = None,
        client_token: str = None,
    ):
        # The request to create a memory store.
        # 
        # This parameter is required.
        self.body = body
        # The client token.
        self.client_token = client_token

    def validate(self):
        if self.body:
            self.body.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.body is not None:
            result['body'] = self.body.to_map()

        if self.client_token is not None:
            result['clientToken'] = self.client_token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('body') is not None:
            temp_model = main_models.CreateMemoryStoreRequestBody()
            self.body = temp_model.from_map(m.get('body'))

        if m.get('clientToken') is not None:
            self.client_token = m.get('clientToken')

        return self

class CreateMemoryStoreRequestBody(DaraModel):
    def __init__(
        self,
        description: str = None,
        encryption: main_models.CreateMemoryStoreRequestBodyEncryption = None,
        extract_instructions: str = None,
        memory_store_name: str = None,
        source: main_models.CreateMemoryStoreRequestBodySource = None,
    ):
        # The description of the memory store. The description can be up to 1,024 characters in length.
        self.description = description
        # The data encryption settings.
        self.encryption = encryption
        # The custom extraction instructions. The instructions can be up to 4,096 characters in length.
        self.extract_instructions = extract_instructions
        # The name of the memory store. The name must be 1 to 64 characters in length and can contain only lowercase letters, digits, and hyphens (-). The name cannot be modified after creation.
        # 
        # This parameter is required.
        self.memory_store_name = memory_store_name
        # Optional. Select an AgentLoop AgentSpace in the same region as the memory store. The system continuously imports trajectories in the background based on the configuration.
        self.source = source

    def validate(self):
        if self.encryption:
            self.encryption.validate()
        if self.source:
            self.source.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.description is not None:
            result['description'] = self.description

        if self.encryption is not None:
            result['encryption'] = self.encryption.to_map()

        if self.extract_instructions is not None:
            result['extractInstructions'] = self.extract_instructions

        if self.memory_store_name is not None:
            result['memoryStoreName'] = self.memory_store_name

        if self.source is not None:
            result['source'] = self.source.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('encryption') is not None:
            temp_model = main_models.CreateMemoryStoreRequestBodyEncryption()
            self.encryption = temp_model.from_map(m.get('encryption'))

        if m.get('extractInstructions') is not None:
            self.extract_instructions = m.get('extractInstructions')

        if m.get('memoryStoreName') is not None:
            self.memory_store_name = m.get('memoryStoreName')

        if m.get('source') is not None:
            temp_model = main_models.CreateMemoryStoreRequestBodySource()
            self.source = temp_model.from_map(m.get('source'))

        return self

class CreateMemoryStoreRequestBodySource(DaraModel):
    def __init__(
        self,
        resource: main_models.CreateMemoryStoreRequestBodySourceResource = None,
        type: str = None,
    ):
        # Required when source is specified. Select an AgentLoop AgentSpace and trajectory filter conditions.
        self.resource = resource
        # Required when source is specified. Set the value to TRAJECTORY, which indicates that AgentLoop trajectories are imported.
        self.type = type

    def validate(self):
        if self.resource:
            self.resource.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.resource is not None:
            result['resource'] = self.resource.to_map()

        if self.type is not None:
            result['type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('resource') is not None:
            temp_model = main_models.CreateMemoryStoreRequestBodySourceResource()
            self.resource = temp_model.from_map(m.get('resource'))

        if m.get('type') is not None:
            self.type = m.get('type')

        return self

class CreateMemoryStoreRequestBodySourceResource(DaraModel):
    def __init__(
        self,
        agent_ids: List[str] = None,
        agent_names: List[str] = None,
        agent_space: str = None,
        begin_time: str = None,
        min_step_count: int = None,
        service_names: List[str] = None,
    ):
        # Specifies an exact match for the primary agent name. If this parameter is omitted or an empty array is passed, all agents are imported.
        self.agent_ids = agent_ids
        # Matches any agent name in the trajectory. If this parameter is omitted or an empty array is passed, all agents are matched.
        self.agent_names = agent_names
        # Required when source is specified. Enter the name of the AgentLoop space to which the source belongs. The space must be in the same region as the workspace to which the memory store belongs. The system resolves the trajectory storage location in the background.
        self.agent_space = agent_space
        # The start time for reading trajectories based on the trajectory reception time, in ISO 8601 format. If this parameter is omitted, the import starts from the creation time of the memory store.
        self.begin_time = begin_time
        # A non-negative integer. If this parameter is omitted, no limit is applied.
        self.min_step_count = min_step_count
        # Matches any service name. A trailing asterisk (*) is supported in the name. If this parameter is omitted or an empty array is passed, all services are matched.
        self.service_names = service_names

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.agent_ids is not None:
            result['agentIds'] = self.agent_ids

        if self.agent_names is not None:
            result['agentNames'] = self.agent_names

        if self.agent_space is not None:
            result['agentSpace'] = self.agent_space

        if self.begin_time is not None:
            result['beginTime'] = self.begin_time

        if self.min_step_count is not None:
            result['minStepCount'] = self.min_step_count

        if self.service_names is not None:
            result['serviceNames'] = self.service_names

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('agentIds') is not None:
            self.agent_ids = m.get('agentIds')

        if m.get('agentNames') is not None:
            self.agent_names = m.get('agentNames')

        if m.get('agentSpace') is not None:
            self.agent_space = m.get('agentSpace')

        if m.get('beginTime') is not None:
            self.begin_time = m.get('beginTime')

        if m.get('minStepCount') is not None:
            self.min_step_count = m.get('minStepCount')

        if m.get('serviceNames') is not None:
            self.service_names = m.get('serviceNames')

        return self

class CreateMemoryStoreRequestBodyEncryption(DaraModel):
    def __init__(
        self,
        key_id: str = None,
        mode: str = None,
    ):
        # The customer key ID.
        self.key_id = key_id
        # The encryption mode.
        self.mode = mode

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.key_id is not None:
            result['keyId'] = self.key_id

        if self.mode is not None:
            result['mode'] = self.mode

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('keyId') is not None:
            self.key_id = m.get('keyId')

        if m.get('mode') is not None:
            self.mode = m.get('mode')

        return self

