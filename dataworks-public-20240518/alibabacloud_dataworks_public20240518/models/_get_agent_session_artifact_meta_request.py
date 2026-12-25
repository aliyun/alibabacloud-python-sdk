# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_dataworks_public20240518 import models as main_models
from darabonba.model import DaraModel

class GetAgentSessionArtifactMetaRequest(DaraModel):
    def __init__(
        self,
        id: str = None,
        jsonrpc: str = None,
        params: main_models.GetAgentSessionArtifactMetaRequestParams = None,
    ):
        # The ID provided by the requester. This value is returned as-is.
        self.id = id
        # The JSON-RPC version. Fixed at 2.0.
        self.jsonrpc = jsonrpc
        # The business parameters.
        self.params = params

    def validate(self):
        if self.params:
            self.params.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.id is not None:
            result['Id'] = self.id

        if self.jsonrpc is not None:
            result['Jsonrpc'] = self.jsonrpc

        if self.params is not None:
            result['Params'] = self.params.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('Jsonrpc') is not None:
            self.jsonrpc = m.get('Jsonrpc')

        if m.get('Params') is not None:
            temp_model = main_models.GetAgentSessionArtifactMetaRequestParams()
            self.params = temp_model.from_map(m.get('Params'))

        return self

class GetAgentSessionArtifactMetaRequestParams(DaraModel):
    def __init__(
        self,
        artifact_path: str = None,
        include_content: bool = None,
        include_download_url: bool = None,
        session_id: str = None,
    ):
        # The artifact path. This parameter is required.
        self.artifact_path = artifact_path
        # Specifies whether to include the content. Default value: true. If both optional parameters are omitted, the original content reading method is retained. Set this parameter to false and omit IncludeDownloadUrl when only metadata is required.
        self.include_content = include_content
        # Specifies whether to issue a temporary download URL for the current file. Default value: false. Set this parameter to true and set IncludeContent to false when downloading binary files.
        self.include_download_url = include_download_url
        # The session ID. This parameter is required.
        self.session_id = session_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.artifact_path is not None:
            result['ArtifactPath'] = self.artifact_path

        if self.include_content is not None:
            result['IncludeContent'] = self.include_content

        if self.include_download_url is not None:
            result['IncludeDownloadUrl'] = self.include_download_url

        if self.session_id is not None:
            result['SessionId'] = self.session_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ArtifactPath') is not None:
            self.artifact_path = m.get('ArtifactPath')

        if m.get('IncludeContent') is not None:
            self.include_content = m.get('IncludeContent')

        if m.get('IncludeDownloadUrl') is not None:
            self.include_download_url = m.get('IncludeDownloadUrl')

        if m.get('SessionId') is not None:
            self.session_id = m.get('SessionId')

        return self

