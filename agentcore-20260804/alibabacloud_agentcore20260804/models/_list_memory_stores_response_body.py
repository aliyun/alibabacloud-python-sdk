# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_agentcore20260804 import models as main_models
from darabonba.model import DaraModel

class ListMemoryStoresResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        customer_managed_encryption_available: bool = None,
        http_status_code: int = None,
        items: List[main_models.ListMemoryStoresResponseBodyItems] = None,
        max_results: int = None,
        message: str = None,
        next_token: str = None,
        request_id: str = None,
        success: bool = None,
        total_count: int = None,
    ):
        # The business status code.
        self.code = code
        # Indicates whether the current workspace allows the creation of Memory V2 instances that use customer-managed keys.
        self.customer_managed_encryption_available = customer_managed_encryption_available
        # The HTTP status code.
        self.http_status_code = http_status_code
        # The list of MemoryStores.
        self.items = items
        # The maximum number of records per page.
        self.max_results = max_results
        # The response message.
        self.message = message
        # The pagination token for the next page.
        self.next_token = next_token
        # The request ID.
        self.request_id = request_id
        # Indicates whether the request is successful.
        self.success = success
        # The total number of records.
        self.total_count = total_count

    def validate(self):
        if self.items:
            for v1 in self.items:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['code'] = self.code

        if self.customer_managed_encryption_available is not None:
            result['customerManagedEncryptionAvailable'] = self.customer_managed_encryption_available

        if self.http_status_code is not None:
            result['httpStatusCode'] = self.http_status_code

        result['items'] = []
        if self.items is not None:
            for k1 in self.items:
                result['items'].append(k1.to_map() if k1 else None)

        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.message is not None:
            result['message'] = self.message

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.success is not None:
            result['success'] = self.success

        if self.total_count is not None:
            result['totalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')

        if m.get('customerManagedEncryptionAvailable') is not None:
            self.customer_managed_encryption_available = m.get('customerManagedEncryptionAvailable')

        if m.get('httpStatusCode') is not None:
            self.http_status_code = m.get('httpStatusCode')

        self.items = []
        if m.get('items') is not None:
            for k1 in m.get('items'):
                temp_model = main_models.ListMemoryStoresResponseBodyItems()
                self.items.append(temp_model.from_map(k1))

        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('success') is not None:
            self.success = m.get('success')

        if m.get('totalCount') is not None:
            self.total_count = m.get('totalCount')

        return self

class ListMemoryStoresResponseBodyItems(DaraModel):
    def __init__(
        self,
        created_at: str = None,
        description: str = None,
        encryption: main_models.ListMemoryStoresResponseBodyItemsEncryption = None,
        extract_instructions: str = None,
        memory_store_id: str = None,
        memory_store_name: str = None,
        status: str = None,
        updated_at: str = None,
        workspace_id: str = None,
    ):
        # The creation time. The time is in RFC 3339 format. The Z at the end of the example indicates the UTC time zone.
        self.created_at = created_at
        # The description of the MemoryStore.
        self.description = description
        # The encryption mode and verified coverage of the current memory store.
        self.encryption = encryption
        # The custom extraction instructions.
        self.extract_instructions = extract_instructions
        # The MemoryStore ID.
        self.memory_store_id = memory_store_id
        # The name of the MemoryStore. It cannot be modified after creation.
        self.memory_store_name = memory_store_name
        # The lifecycle status of the MemoryStore.
        self.status = status
        # The last update time. The time is in RFC 3339 format. The Z at the end of the example indicates the UTC time zone.
        self.updated_at = updated_at
        # The AgentCore workspace ID.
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

        if self.extract_instructions is not None:
            result['extractInstructions'] = self.extract_instructions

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
            temp_model = main_models.ListMemoryStoresResponseBodyItemsEncryption()
            self.encryption = temp_model.from_map(m.get('encryption'))

        if m.get('extractInstructions') is not None:
            self.extract_instructions = m.get('extractInstructions')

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

class ListMemoryStoresResponseBodyItemsEncryption(DaraModel):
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
        # The authorization and availability status of the customer key. Refer to the details for the real-time status.
        self.key_status = key_status
        # The masked identifier of the customer-managed key.
        self.masked_key_id = masked_key_id
        # The encryption mode. Valid values: NONE (resource-level KMS encryption is disabled), PLATFORM_MANAGED (platform-managed), and CUSTOMER_MANAGED (customer-managed).
        self.mode = mode
        # The verified coverage. This field is omitted in NONE mode. Valid values: OTS_BASE_TABLES (independent base tables are verified) and UNVERIFIED (coverage is pending verification).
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

