# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetTelemetrySettingsShrinkRequest(DaraModel):
    def __init__(
        self,
        locale: str = None,
        resource_ids_shrink: str = None,
        resource_type: str = None,
        telemetry_type: str = None,
        workspace_id: str = None,
    ):
        # The language used for returning business error messages. Valid values:
        # - `zh-CN`: Chinese.
        # - `en-US`: English.
        # Default value: `en-US`.
        self.locale = locale
        # The array of resource IDs to query. Currently, only the JSON array `["all"]` is supported. The array length is fixed to 1, which indicates all models. Pass the value as an array without wrapping it in extra JSON string quotes.
        # 
        # This parameter is required.
        self.resource_ids_shrink = resource_ids_shrink
        # The resource type. Currently, only `model` is supported, which indicates a model.
        # 
        # This parameter is required.
        self.resource_type = resource_type
        # The observability type to query. Valid values:
        # - `AuditLog`: model audit logs.
        # - `InferenceLog`: model inference logs.
        # 
        # This parameter is required.
        self.telemetry_type = telemetry_type
        # The workspace ID used for authentication and determining the query scope. A sub-workspace queries only its own configurations. A main workspace may query configurations of multiple workspaces under the account. Refer to the workspaceId in the returned records.
        # 
        # This parameter is required.
        self.workspace_id = workspace_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.locale is not None:
            result['locale'] = self.locale

        if self.resource_ids_shrink is not None:
            result['resourceIds'] = self.resource_ids_shrink

        if self.resource_type is not None:
            result['resourceType'] = self.resource_type

        if self.telemetry_type is not None:
            result['telemetryType'] = self.telemetry_type

        if self.workspace_id is not None:
            result['workspaceId'] = self.workspace_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('locale') is not None:
            self.locale = m.get('locale')

        if m.get('resourceIds') is not None:
            self.resource_ids_shrink = m.get('resourceIds')

        if m.get('resourceType') is not None:
            self.resource_type = m.get('resourceType')

        if m.get('telemetryType') is not None:
            self.telemetry_type = m.get('telemetryType')

        if m.get('workspaceId') is not None:
            self.workspace_id = m.get('workspaceId')

        return self

