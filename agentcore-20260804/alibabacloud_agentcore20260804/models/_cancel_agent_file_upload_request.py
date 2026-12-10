# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CancelAgentFileUploadRequest(DaraModel):
    def __init__(
        self,
        service_endpoint_id: str = None,
    ):
        # The optional service endpoint ID. If omitted, the workspace of the current agent is selected. If provided, the file space of the specified endpoint is selected. When stopping the session, the space used during the creation of the upload session is retained.
        self.service_endpoint_id = service_endpoint_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.service_endpoint_id is not None:
            result['serviceEndpointId'] = self.service_endpoint_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('serviceEndpointId') is not None:
            self.service_endpoint_id = m.get('serviceEndpointId')

        return self

