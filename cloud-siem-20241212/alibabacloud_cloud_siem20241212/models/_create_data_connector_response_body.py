# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateDataConnectorResponseBody(DaraModel):
    def __init__(
        self,
        data_connector_id: str = None,
        request_id: str = None,
    ):
        # The ID of the data connector.
        self.data_connector_id = data_connector_id
        # Id of the request
        self.request_id = request_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data_connector_id is not None:
            result['DataConnectorId'] = self.data_connector_id

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DataConnectorId') is not None:
            self.data_connector_id = m.get('DataConnectorId')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

