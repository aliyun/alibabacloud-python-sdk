# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_agentcore20260804 import models as main_models
from darabonba.model import DaraModel

class CreateAgentFileUploadRequest(DaraModel):
    def __init__(
        self,
        body: main_models.CreateAgentFileUploadRequestBody = None,
        service_endpoint_id: str = None,
    ):
        # The request parameters for initiating an agent file upload.
        # 
        # This parameter is required.
        self.body = body
        # The optional service endpoint ID. If omitted, the workspace of the current agent is selected. If provided, the file space of the specified endpoint is selected.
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
            temp_model = main_models.CreateAgentFileUploadRequestBody()
            self.body = temp_model.from_map(m.get('body'))

        if m.get('serviceEndpointId') is not None:
            self.service_endpoint_id = m.get('serviceEndpointId')

        return self

class CreateAgentFileUploadRequestBody(DaraModel):
    def __init__(
        self,
        directory: str = None,
        files: List[main_models.CreateAgentFileUploadRequestBodyFiles] = None,
    ):
        # The path of the parent directory in the selected file space. The root directory is /, and subdirectories must end with /.
        # 
        # This parameter is required.
        self.directory = directory
        # The list of files to upload. Specify one item for a single file or multiple items for batch upload.
        # 
        # This parameter is required.
        self.files = files

    def validate(self):
        if self.files:
            for v1 in self.files:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.directory is not None:
            result['directory'] = self.directory

        result['files'] = []
        if self.files is not None:
            for k1 in self.files:
                result['files'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('directory') is not None:
            self.directory = m.get('directory')

        self.files = []
        if m.get('files') is not None:
            for k1 in m.get('files'):
                temp_model = main_models.CreateAgentFileUploadRequestBodyFiles()
                self.files.append(temp_model.from_map(k1))

        return self

class CreateAgentFileUploadRequestBodyFiles(DaraModel):
    def __init__(
        self,
        client_file_id: str = None,
        name: str = None,
        size_bytes: int = None,
    ):
        # The unique identifier assigned to the file by the caller in this upload batch. This ID is used to match the returned upload session.
        # 
        # This parameter is required.
        self.client_file_id = client_file_id
        # The name of the file to upload.
        # 
        # This parameter is required.
        self.name = name
        # The size of the file in bytes. A single file can be 0 to 5,000,000,000 bytes.
        # 
        # This parameter is required.
        self.size_bytes = size_bytes

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.client_file_id is not None:
            result['clientFileId'] = self.client_file_id

        if self.name is not None:
            result['name'] = self.name

        if self.size_bytes is not None:
            result['sizeBytes'] = self.size_bytes

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('clientFileId') is not None:
            self.client_file_id = m.get('clientFileId')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('sizeBytes') is not None:
            self.size_bytes = m.get('sizeBytes')

        return self

