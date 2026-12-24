# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DisableTelemetryRequest(DaraModel):
    def __init__(
        self,
        locale: str = None,
        resource_id: str = None,
        resource_type: str = None,
        telemetry_type: str = None,
        workspace_id: str = None,
    ):
        # The language used to return business error messages. `zh-CN`: Chinese. `en-US`: English. Default value: `en-US`.
        self.locale = locale
        # The resource ID. Currently, only `all` is supported, which indicates all models in the target workspace.
        # 
        # This parameter is required.
        self.resource_id = resource_id
        # The resource type. Currently, only `model` is supported, which indicates a model.
        # 
        # This parameter is required.
        self.resource_type = resource_type
        # The telemetry type to disable. `AuditLog`: model audit logs. `InferenceLog`: model inference logs. You must disable inference logs before disabling audit logs.
        # 
        # This parameter is required.
        self.telemetry_type = telemetry_type
        # The ID of the workspace for which to disable model log telemetry.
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

        if self.resource_id is not None:
            result['resourceId'] = self.resource_id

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

        if m.get('resourceId') is not None:
            self.resource_id = m.get('resourceId')

        if m.get('resourceType') is not None:
            self.resource_type = m.get('resourceType')

        if m.get('telemetryType') is not None:
            self.telemetry_type = m.get('telemetryType')

        if m.get('workspaceId') is not None:
            self.workspace_id = m.get('workspaceId')

        return self

