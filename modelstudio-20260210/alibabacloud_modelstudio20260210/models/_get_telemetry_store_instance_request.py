# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetTelemetryStoreInstanceRequest(DaraModel):
    def __init__(
        self,
        locale: str = None,
        service_type: str = None,
        workspace_id: str = None,
    ):
        # The language used to return business error messages. Valid values: `zh-CN` for Chinese and `en-US` for English. Default value: `en-US`.
        self.locale = locale
        # The log storage type to query or initialize. Valid values: `ModelAuditLog` for model audit logs and `ModelInferenceLog` for model inference logs.
        # 
        # This parameter is required.
        self.service_type = service_type
        # The workspace ID, which is used for workspace authentication and call context. Model log storage instances are shared by the current account, service region, and log type, and are not independently created for each workspace.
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

        if self.service_type is not None:
            result['serviceType'] = self.service_type

        if self.workspace_id is not None:
            result['workspaceId'] = self.workspace_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('locale') is not None:
            self.locale = m.get('locale')

        if m.get('serviceType') is not None:
            self.service_type = m.get('serviceType')

        if m.get('workspaceId') is not None:
            self.workspace_id = m.get('workspaceId')

        return self

