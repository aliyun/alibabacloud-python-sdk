# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_agentcore20260804 import models as main_models
from darabonba.model import DaraModel

class GetAgentFileUsageResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.GetAgentFileUsageResponseBodyData = None,
        http_status_code: int = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The business result code.
        self.code = code
        # The business result of querying the file space usage of the agent.
        self.data = data
        # The HTTP status code returned by the operation.
        self.http_status_code = http_status_code
        # The result description of the call.
        self.message = message
        # The unique identifier of the request, which can be used to locate the call record.
        self.request_id = request_id
        # Indicates whether the call was successful.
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
            temp_model = main_models.GetAgentFileUsageResponseBodyData()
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

class GetAgentFileUsageResponseBodyData(DaraModel):
    def __init__(
        self,
        allowed_actions: List[str] = None,
        available_bytes: int = None,
        last_checked_at: str = None,
        limit_bytes: int = None,
        manage_url: str = None,
        refresh_id: str = None,
        refresh_state: str = None,
        reserved_bytes: int = None,
        scope_used_bytes: int = None,
        state: str = None,
        storage_mode: str = None,
        used_bytes: int = None,
    ):
        # The list of operations allowed under the current capacity and availability state.
        self.allowed_actions = allowed_actions
        # The number of available bytes for the current agent after deducting the total used and reserved bytes.
        self.available_bytes = available_bytes
        # The time when the capacity was last successfully checked, in RFC 3339 format.
        self.last_checked_at = last_checked_at
        # The byte limit shared by the current agent.
        self.limit_bytes = limit_bytes
        # The URL of the storage management page.
        self.manage_url = manage_url
        # The identifier of the capacity recheck, which can be used to match the recheck in subsequent usage queries.
        self.refresh_id = refresh_id
        # The state of the latest capacity recheck.
        self.refresh_state = refresh_state
        # The total number of reserved bytes across all file spaces of the current agent.
        self.reserved_bytes = reserved_bytes
        # The number of bytes used in the currently selected space. This field is empty if the value is unknown.
        self.scope_used_bytes = scope_used_bytes
        # The capacity availability state of the current agent.
        self.state = state
        # The storage mode of the file space.
        self.storage_mode = storage_mode
        # The total number of bytes used across all file spaces of the current agent.
        self.used_bytes = used_bytes

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.allowed_actions is not None:
            result['allowedActions'] = self.allowed_actions

        if self.available_bytes is not None:
            result['availableBytes'] = self.available_bytes

        if self.last_checked_at is not None:
            result['lastCheckedAt'] = self.last_checked_at

        if self.limit_bytes is not None:
            result['limitBytes'] = self.limit_bytes

        if self.manage_url is not None:
            result['manageUrl'] = self.manage_url

        if self.refresh_id is not None:
            result['refreshId'] = self.refresh_id

        if self.refresh_state is not None:
            result['refreshState'] = self.refresh_state

        if self.reserved_bytes is not None:
            result['reservedBytes'] = self.reserved_bytes

        if self.scope_used_bytes is not None:
            result['scopeUsedBytes'] = self.scope_used_bytes

        if self.state is not None:
            result['state'] = self.state

        if self.storage_mode is not None:
            result['storageMode'] = self.storage_mode

        if self.used_bytes is not None:
            result['usedBytes'] = self.used_bytes

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('allowedActions') is not None:
            self.allowed_actions = m.get('allowedActions')

        if m.get('availableBytes') is not None:
            self.available_bytes = m.get('availableBytes')

        if m.get('lastCheckedAt') is not None:
            self.last_checked_at = m.get('lastCheckedAt')

        if m.get('limitBytes') is not None:
            self.limit_bytes = m.get('limitBytes')

        if m.get('manageUrl') is not None:
            self.manage_url = m.get('manageUrl')

        if m.get('refreshId') is not None:
            self.refresh_id = m.get('refreshId')

        if m.get('refreshState') is not None:
            self.refresh_state = m.get('refreshState')

        if m.get('reservedBytes') is not None:
            self.reserved_bytes = m.get('reservedBytes')

        if m.get('scopeUsedBytes') is not None:
            self.scope_used_bytes = m.get('scopeUsedBytes')

        if m.get('state') is not None:
            self.state = m.get('state')

        if m.get('storageMode') is not None:
            self.storage_mode = m.get('storageMode')

        if m.get('usedBytes') is not None:
            self.used_bytes = m.get('usedBytes')

        return self

