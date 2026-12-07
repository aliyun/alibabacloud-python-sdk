# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetAgentFilePreviewRequest(DaraModel):
    def __init__(
        self,
        path: str = None,
        service_endpoint_id: str = None,
    ):
        # The path of the entry in the selected file space. A directory path ends with a forward slash (/).
        # 
        # This parameter is required.
        self.path = path
        # The optional service endpoint ID. If omitted, the workspace of the current agent is selected. If specified, the file space of the endpoint is selected.
        self.service_endpoint_id = service_endpoint_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.path is not None:
            result['path'] = self.path

        if self.service_endpoint_id is not None:
            result['serviceEndpointId'] = self.service_endpoint_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('path') is not None:
            self.path = m.get('path')

        if m.get('serviceEndpointId') is not None:
            self.service_endpoint_id = m.get('serviceEndpointId')

        return self

