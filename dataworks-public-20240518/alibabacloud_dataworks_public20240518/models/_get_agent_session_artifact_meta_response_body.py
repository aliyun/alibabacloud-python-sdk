# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_dataworks_public20240518 import models as main_models
from darabonba.model import DaraModel

class GetAgentSessionArtifactMetaResponseBody(DaraModel):
    def __init__(
        self,
        json_rpc_response: main_models.GetAgentSessionArtifactMetaResponseBodyJsonRpcResponse = None,
        request_id: str = None,
    ):
        # The JSON-RPC response result.
        self.json_rpc_response = json_rpc_response
        # The `trace_id` of the request. You can use it to correlate with logs.
        self.request_id = request_id

    def validate(self):
        if self.json_rpc_response:
            self.json_rpc_response.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.json_rpc_response is not None:
            result['JsonRpcResponse'] = self.json_rpc_response.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('JsonRpcResponse') is not None:
            temp_model = main_models.GetAgentSessionArtifactMetaResponseBodyJsonRpcResponse()
            self.json_rpc_response = temp_model.from_map(m.get('JsonRpcResponse'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class GetAgentSessionArtifactMetaResponseBodyJsonRpcResponse(DaraModel):
    def __init__(
        self,
        id: str = None,
        jsonrpc: str = None,
        result: main_models.GetAgentSessionArtifactMetaResponseBodyJsonRpcResponseResult = None,
    ):
        # The ID provided by the requester. This value is returned as-is.
        self.id = id
        # The JSON-RPC version. Fixed at 2.0.
        self.jsonrpc = jsonrpc
        # The metadata of the model artifact.
        self.result = result

    def validate(self):
        if self.result:
            self.result.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.id is not None:
            result['Id'] = self.id

        if self.jsonrpc is not None:
            result['Jsonrpc'] = self.jsonrpc

        if self.result is not None:
            result['Result'] = self.result.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('Jsonrpc') is not None:
            self.jsonrpc = m.get('Jsonrpc')

        if m.get('Result') is not None:
            temp_model = main_models.GetAgentSessionArtifactMetaResponseBodyJsonRpcResponseResult()
            self.result = temp_model.from_map(m.get('Result'))

        return self

class GetAgentSessionArtifactMetaResponseBodyJsonRpcResponseResult(DaraModel):
    def __init__(
        self,
        artifact_content: str = None,
        artifact_id: str = None,
        artifact_name: str = None,
        artifact_path: str = None,
        artifact_type: str = None,
        download_url: str = None,
        download_url_expire_time: str = None,
        file_size: int = None,
    ):
        # The artifact content.
        self.artifact_content = artifact_content
        # The artifact ID, which is consistent with the artifact ID returned by ListAgentSessionArtifacts.
        self.artifact_id = artifact_id
        # The artifact name.
        self.artifact_name = artifact_name
        # The artifact path.
        self.artifact_path = artifact_path
        # The artifact type, which is usually the file name extension.
        self.artifact_type = artifact_type
        # The temporary HTTPS download URL issued only when IncludeDownloadUrl is set to true. The URL is valid for 10 minutes. Request a new URL after it expires. Use the URL as is. Do not log or forward it.
        self.download_url = download_url
        # The expiration time of the download URL in ISO 8601 format in UTC. This parameter is provided only when a download URL is returned.
        self.download_url_expire_time = download_url_expire_time
        # The size of the original file, in bytes.
        self.file_size = file_size

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.artifact_content is not None:
            result['ArtifactContent'] = self.artifact_content

        if self.artifact_id is not None:
            result['ArtifactId'] = self.artifact_id

        if self.artifact_name is not None:
            result['ArtifactName'] = self.artifact_name

        if self.artifact_path is not None:
            result['ArtifactPath'] = self.artifact_path

        if self.artifact_type is not None:
            result['ArtifactType'] = self.artifact_type

        if self.download_url is not None:
            result['DownloadUrl'] = self.download_url

        if self.download_url_expire_time is not None:
            result['DownloadUrlExpireTime'] = self.download_url_expire_time

        if self.file_size is not None:
            result['FileSize'] = self.file_size

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ArtifactContent') is not None:
            self.artifact_content = m.get('ArtifactContent')

        if m.get('ArtifactId') is not None:
            self.artifact_id = m.get('ArtifactId')

        if m.get('ArtifactName') is not None:
            self.artifact_name = m.get('ArtifactName')

        if m.get('ArtifactPath') is not None:
            self.artifact_path = m.get('ArtifactPath')

        if m.get('ArtifactType') is not None:
            self.artifact_type = m.get('ArtifactType')

        if m.get('DownloadUrl') is not None:
            self.download_url = m.get('DownloadUrl')

        if m.get('DownloadUrlExpireTime') is not None:
            self.download_url_expire_time = m.get('DownloadUrlExpireTime')

        if m.get('FileSize') is not None:
            self.file_size = m.get('FileSize')

        return self

