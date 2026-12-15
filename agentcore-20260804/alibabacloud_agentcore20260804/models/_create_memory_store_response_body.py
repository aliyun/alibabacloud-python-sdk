# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_agentcore20260804 import models as main_models
from darabonba.model import DaraModel

class CreateMemoryStoreResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.CreateMemoryStoreResponseBodyData = None,
        http_status_code: int = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The business status code.
        self.code = code
        # The memory store details.
        self.data = data
        # The HTTP status code.
        self.http_status_code = http_status_code
        # The response message.
        self.message = message
        # The request ID.
        self.request_id = request_id
        # Indicates whether the request is successful.
        self.success = success

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['code'] = self.code

        if self.data is not None:
            result['data'] = self.data.to_map()

        if self.http_status_code is not None:
            result['httpStatusCode'] = self.http_status_code

        if self.message is not None:
            result['message'] = self.message

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.success is not None:
            result['success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')

        if m.get('data') is not None:
            temp_model = main_models.CreateMemoryStoreResponseBodyData()
            self.data = temp_model.from_map(m.get('data'))

        if m.get('httpStatusCode') is not None:
            self.http_status_code = m.get('httpStatusCode')

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('success') is not None:
            self.success = m.get('success')

        return self

class CreateMemoryStoreResponseBodyData(DaraModel):
    def __init__(
        self,
        created_at: str = None,
        description: str = None,
        encryption: main_models.CreateMemoryStoreResponseBodyDataEncryption = None,
        event_count: int = None,
        extract_instructions: str = None,
        memory_count: int = None,
        memory_store_id: str = None,
        memory_store_name: str = None,
        status: str = None,
        updated_at: str = None,
        workspace_id: str = None,
    ):
        # The creation time. The time is in RFC 3339 format. The Z at the end of the example indicates the UTC time zone.
        self.created_at = created_at
        # The description of the memory store.
        self.description = description
        # The encryption mode and verified coverage of the current memory store.
        self.encryption = encryption
        # The number of events. You can call GetMemoryStore to query this value.
        self.event_count = event_count
        # The custom extraction instructions.
        self.extract_instructions = extract_instructions
        # The number of valid memories. You can call GetMemoryStore to query this value.
        self.memory_count = memory_count
        # The ID of the memory store.
        self.memory_store_id = memory_store_id
        # The name of the memory store. The name cannot be modified after creation.
        self.memory_store_name = memory_store_name
        # The lifecycle status of the memory store.
        self.status = status
        # The last update time. The time is in RFC 3339 format. The Z at the end of the example indicates the UTC time zone.
        self.updated_at = updated_at
        # The ID of the AgentCore workspace.
        self.workspace_id = workspace_id

    def validate(self):
        if self.encryption:
            self.encryption.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.created_at is not None:
            result['createdAt'] = self.created_at

        if self.description is not None:
            result['description'] = self.description

        if self.encryption is not None:
            result['encryption'] = self.encryption.to_map()

        if self.event_count is not None:
            result['eventCount'] = self.event_count

        if self.extract_instructions is not None:
            result['extractInstructions'] = self.extract_instructions

        if self.memory_count is not None:
            result['memoryCount'] = self.memory_count

        if self.memory_store_id is not None:
            result['memoryStoreId'] = self.memory_store_id

        if self.memory_store_name is not None:
            result['memoryStoreName'] = self.memory_store_name

        if self.status is not None:
            result['status'] = self.status

        if self.updated_at is not None:
            result['updatedAt'] = self.updated_at

        if self.workspace_id is not None:
            result['workspaceId'] = self.workspace_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('createdAt') is not None:
            self.created_at = m.get('createdAt')

        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('encryption') is not None:
            temp_model = main_models.CreateMemoryStoreResponseBodyDataEncryption()
            self.encryption = temp_model.from_map(m.get('encryption'))

        if m.get('eventCount') is not None:
            self.event_count = m.get('eventCount')

        if m.get('extractInstructions') is not None:
            self.extract_instructions = m.get('extractInstructions')

        if m.get('memoryCount') is not None:
            self.memory_count = m.get('memoryCount')

        if m.get('memoryStoreId') is not None:
            self.memory_store_id = m.get('memoryStoreId')

        if m.get('memoryStoreName') is not None:
            self.memory_store_name = m.get('memoryStoreName')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('updatedAt') is not None:
            self.updated_at = m.get('updatedAt')

        if m.get('workspaceId') is not None:
            self.workspace_id = m.get('workspaceId')

        return self

class CreateMemoryStoreResponseBodyDataEncryption(DaraModel):
    def __init__(
        self,
        coverage_version: str = None,
        key_status: str = None,
        masked_key_id: str = None,
        mode: str = None,
        scope: str = None,
    ):
        # The version of the verified coverage list.
        self.coverage_version = coverage_version
        # The authorization and availability status of the customer key. For the real-time status, refer to the details.
        self.key_status = key_status
        # The masked ID of the customer-managed key.
        self.masked_key_id = masked_key_id
        # The encryption mode. NONE indicates that resource-level KMS encryption is not enabled. PLATFORM_MANAGED indicates platform-managed encryption. CUSTOMER_MANAGED indicates customer-managed encryption.
        self.mode = mode
        # This field is omitted in NONE mode. OTS_BASE_TABLES indicates that independent base tables have passed verification. UNVERIFIED indicates that the coverage is pending verification.
        self.scope = scope

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.coverage_version is not None:
            result['coverageVersion'] = self.coverage_version

        if self.key_status is not None:
            result['keyStatus'] = self.key_status

        if self.masked_key_id is not None:
            result['maskedKeyId'] = self.masked_key_id

        if self.mode is not None:
            result['mode'] = self.mode

        if self.scope is not None:
            result['scope'] = self.scope

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('coverageVersion') is not None:
            self.coverage_version = m.get('coverageVersion')

        if m.get('keyStatus') is not None:
            self.key_status = m.get('keyStatus')

        if m.get('maskedKeyId') is not None:
            self.masked_key_id = m.get('maskedKeyId')

        if m.get('mode') is not None:
            self.mode = m.get('mode')

        if m.get('scope') is not None:
            self.scope = m.get('scope')

        return self

