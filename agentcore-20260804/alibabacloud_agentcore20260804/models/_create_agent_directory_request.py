# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_agentcore20260804 import models as main_models
from darabonba.model import DaraModel

class CreateAgentDirectoryRequest(DaraModel):
    def __init__(
        self,
        body: main_models.CreateAgentDirectoryRequestBody = None,
        service_endpoint_id: str = None,
    ):
        # The request parameters for creating an agent file directory.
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
            temp_model = main_models.CreateAgentDirectoryRequestBody()
            self.body = temp_model.from_map(m.get('body'))

        if m.get('serviceEndpointId') is not None:
            self.service_endpoint_id = m.get('serviceEndpointId')

        return self

class CreateAgentDirectoryRequestBody(DaraModel):
    def __init__(
        self,
        directory: str = None,
        name: str = None,
    ):
        # The path of the parent directory in the selected file space. The root directory is /, and subdirectories end with /.
        # 
        # This parameter is required.
        self.directory = directory
        # The name of the new subdirectory, excluding the parent directory path.
        # 
        # This parameter is required.
        self.name = name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.directory is not None:
            result['directory'] = self.directory

        if self.name is not None:
            result['name'] = self.name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('directory') is not None:
            self.directory = m.get('directory')

        if m.get('name') is not None:
            self.name = m.get('name')

        return self

