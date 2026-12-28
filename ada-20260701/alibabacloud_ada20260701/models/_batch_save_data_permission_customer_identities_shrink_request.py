# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class BatchSaveDataPermissionCustomerIdentitiesShrinkRequest(DaraModel):
    def __init__(
        self,
        bindings_shrink: str = None,
        connector_id: str = None,
        integration_id: str = None,
        user_source_id: str = None,
    ):
        # The identity mapping list. This parameter is required and must be a JSON array containing 1 to 500 items. Each item includes principal_type, principal_id, and customer_user_id. An empty string for customer_user_id indicates that the binding is cleared.
        # 
        # This parameter is required.
        self.bindings_shrink = bindings_shrink
        # The connector ID. Specify either this parameter or IntegrationId.
        self.connector_id = connector_id
        # The permission integration ID. Specify either this parameter or ConnectorId.
        self.integration_id = integration_id
        # The business identity system ID. This parameter is optional. If omitted, the default business identity system of the current database is used.
        self.user_source_id = user_source_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.bindings_shrink is not None:
            result['Bindings'] = self.bindings_shrink

        if self.connector_id is not None:
            result['ConnectorId'] = self.connector_id

        if self.integration_id is not None:
            result['IntegrationId'] = self.integration_id

        if self.user_source_id is not None:
            result['UserSourceId'] = self.user_source_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Bindings') is not None:
            self.bindings_shrink = m.get('Bindings')

        if m.get('ConnectorId') is not None:
            self.connector_id = m.get('ConnectorId')

        if m.get('IntegrationId') is not None:
            self.integration_id = m.get('IntegrationId')

        if m.get('UserSourceId') is not None:
            self.user_source_id = m.get('UserSourceId')

        return self

