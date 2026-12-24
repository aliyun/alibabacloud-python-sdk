# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_modelstudio20260210 import models as main_models
from darabonba.model import DaraModel

class GetTelemetrySettingsResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: List[main_models.GetTelemetrySettingsResponseBodyData] = None,
        error_message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The business error code. This parameter is usually empty or not returned when the request is successful.
        self.code = code
        # The array of observability configuration records that meet the conditions. An empty array is returned if no matching configuration is found. Records with a disabled status are not automatically appended.
        self.data = data
        # The business error message. This parameter is usually empty or not returned when the request is successful. The language is determined by the locale parameter.
        self.error_message = error_message
        # The request ID, which is used to locate and troubleshoot issues.
        self.request_id = request_id
        # Indicates whether the request is successful. Valid values:
        # - `true`: The request is successful.
        # - `false`: The request fails.
        self.success = success

    def validate(self):
        if self.data:
            for v1 in self.data:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['code'] = self.code

        result['data'] = []
        if self.data is not None:
            for k1 in self.data:
                result['data'].append(k1.to_map() if k1 else None)

        if self.error_message is not None:
            result['errorMessage'] = self.error_message

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.success is not None:
            result['success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')

        self.data = []
        if m.get('data') is not None:
            for k1 in m.get('data'):
                temp_model = main_models.GetTelemetrySettingsResponseBodyData()
                self.data.append(temp_model.from_map(k1))

        if m.get('errorMessage') is not None:
            self.error_message = m.get('errorMessage')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('success') is not None:
            self.success = m.get('success')

        return self

class GetTelemetrySettingsResponseBodyData(DaraModel):
    def __init__(
        self,
        resource_id: str = None,
        resource_type: str = None,
        telemetry_status: str = None,
        telemetry_type: str = None,
        workspace_id: str = None,
    ):
        # The resource ID of the observability configuration. The current value is `all`, which indicates all models.
        self.resource_id = resource_id
        # The resource type of the observability configuration. The value is `model` for model scenarios.
        self.resource_type = resource_type
        # The status of the observability configuration. The value is in lowercase. Valid values:
        # - `enable`: enabled.
        # - `disable`: disabled.
        self.telemetry_status = telemetry_status
        # The type of the observability configuration. Valid values:
        # - `AuditLog`: model audit logs.
        # - `InferenceLog`: model inference logs.
        self.telemetry_type = telemetry_type
        # The ID of the workspace to which the observability configuration belongs.
        self.workspace_id = workspace_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.resource_id is not None:
            result['resourceId'] = self.resource_id

        if self.resource_type is not None:
            result['resourceType'] = self.resource_type

        if self.telemetry_status is not None:
            result['telemetryStatus'] = self.telemetry_status

        if self.telemetry_type is not None:
            result['telemetryType'] = self.telemetry_type

        if self.workspace_id is not None:
            result['workspaceId'] = self.workspace_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('resourceId') is not None:
            self.resource_id = m.get('resourceId')

        if m.get('resourceType') is not None:
            self.resource_type = m.get('resourceType')

        if m.get('telemetryStatus') is not None:
            self.telemetry_status = m.get('telemetryStatus')

        if m.get('telemetryType') is not None:
            self.telemetry_type = m.get('telemetryType')

        if m.get('workspaceId') is not None:
            self.workspace_id = m.get('workspaceId')

        return self

