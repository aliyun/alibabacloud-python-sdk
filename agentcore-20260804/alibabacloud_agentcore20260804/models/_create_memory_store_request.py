# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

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
        # The client request token.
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
    ):
        # The description of the memory store. The description can be up to 1,024 characters in length.
        self.description = description
        # The encryption mode selected when creating the memory store. If encryption is omitted, the default value is NONE, which means Key Management Service (KMS) encryption is not enabled for the memory store.
        self.encryption = encryption
        # The custom extraction instructions. The instructions can be up to 4,096 characters in length.
        self.extract_instructions = extract_instructions
        # The name of the memory store. The name must be 1 to 64 characters in length and can contain only lowercase letters, digits, and hyphens (-). The name cannot be modified after creation.
        # 
        # This parameter is required.
        self.memory_store_name = memory_store_name

    def validate(self):
        if self.encryption:
            self.encryption.validate()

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

        return self

class CreateMemoryStoreRequestBodyEncryption(DaraModel):
    def __init__(
        self,
        key_id: str = None,
        mode: str = None,
    ):
        # Required for the CUSTOMER_MANAGED mode. Specify a stable KMS key ID that belongs to the same account and region and has been authorized.
        self.key_id = key_id
        # The encryption mode. This parameter is required when encryption is specified. NONE indicates that resource-level KMS encryption is not enabled. Memory V2 also supports PLATFORM_MANAGED and CUSTOMER_MANAGED. The available modes depend on the workspace and deployment capabilities.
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

