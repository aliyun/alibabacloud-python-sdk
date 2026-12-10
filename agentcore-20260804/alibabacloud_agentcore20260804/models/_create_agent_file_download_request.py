# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_agentcore20260804 import models as main_models
from darabonba.model import DaraModel

class CreateAgentFileDownloadRequest(DaraModel):
    def __init__(
        self,
        body: main_models.CreateAgentFileDownloadRequestBody = None,
        service_endpoint_id: str = None,
    ):
        # The request parameters for requesting the download of agent files.
        # 
        # This parameter is required.
        self.body = body
        # The optional service endpoint ID. If omitted, the workspace of the current agent is selected. If specified, the file space of the endpoint is selected.
        self.service_endpoint_id = service_endpoint_id

    def validate(self):
        if self.body:
            self.body.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.body is not None:
            result['body'] = self.body.to_map()

        if self.service_endpoint_id is not None:
            result['serviceEndpointId'] = self.service_endpoint_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('body') is not None:
            temp_model = main_models.CreateAgentFileDownloadRequestBody()
            self.body = temp_model.from_map(m.get('body'))

        if m.get('serviceEndpointId') is not None:
            self.service_endpoint_id = m.get('serviceEndpointId')

        return self

class CreateAgentFileDownloadRequestBody(DaraModel):
    def __init__(
        self,
        items: List[main_models.CreateAgentFileDownloadRequestBodyItems] = None,
    ):
        # The items selected for this operation. At least one item is required. If a directory is selected, all its descendants are included.
        # 
        # This parameter is required.
        self.items = items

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
        result['items'] = []
        if self.items is not None:
            for k1 in self.items:
                result['items'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.items = []
        if m.get('items') is not None:
            for k1 in m.get('items'):
                temp_model = main_models.CreateAgentFileDownloadRequestBodyItems()
                self.items.append(temp_model.from_map(k1))

        return self

class CreateAgentFileDownloadRequestBodyItems(DaraModel):
    def __init__(
        self,
        kind: str = None,
        path: str = None,
    ):
        # The type of the item. FILE indicates a file, and DIRECTORY indicates a directory.
        # 
        # This parameter is required.
        self.kind = kind
        # The path of the item in the selected file space. Directory paths must end with a forward slash (/).
        # 
        # This parameter is required.
        self.path = path

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.kind is not None:
            result['kind'] = self.kind

        if self.path is not None:
            result['path'] = self.path

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('kind') is not None:
            self.kind = m.get('kind')

        if m.get('path') is not None:
            self.path = m.get('path')

        return self

