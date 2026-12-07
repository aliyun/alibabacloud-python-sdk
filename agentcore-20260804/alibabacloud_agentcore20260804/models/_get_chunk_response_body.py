# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_agentcore20260804 import models as main_models
from darabonba.model import DaraModel

class GetChunkResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.GetChunkResponseBodyData = None,
        http_status_code: int = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The stable result code.
        self.code = code
        # The details of the chunk with the specified sequence number in the currently published generation of the asset.
        self.data = data
        # The actual HTTP status code.
        self.http_status_code = http_status_code
        # The description of the data masking result.
        self.message = message
        # The request tracking ID.
        self.request_id = request_id
        # Indicates whether the request is successful.
        self.success = success

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['code'] = self.code

        if self.data is not None:
            result['data'] = self.data.to_map()

        if self.http_status_code is not None:
            result['httpStatusCode'] = self.http_status_code

        if self.message is not None:
            result['message'] = self.message

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.success is not None:
            result['success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')

        if m.get('data') is not None:
            temp_model = main_models.GetChunkResponseBodyData()
            self.data = temp_model.from_map(m.get('data'))

        if m.get('httpStatusCode') is not None:
            self.http_status_code = m.get('httpStatusCode')

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('success') is not None:
            self.success = m.get('success')

        return self

class GetChunkResponseBodyData(DaraModel):
    def __init__(
        self,
        asset_id: str = None,
        chunk_seq: int = None,
        chunk_size: int = None,
        chunk_token: str = None,
        content: str = None,
        created_at: str = None,
        enabled: bool = None,
        file_name: str = None,
        source_location: str = None,
        title_path: str = None,
        updated_at: str = None,
    ):
        # The asset to which the chunk belongs.
        self.asset_id = asset_id
        # The 1-based logical sequence number within the published asset. Re-chunking may change the sequence number. You must pass back the chunkToken of this item when editing.
        self.chunk_seq = chunk_seq
        # The number of UTF-16 code units in the chunk content, following the EB ChunkSize metric.
        self.chunk_size = chunk_size
        # The opaque token to be passed back as-is during updates. It is verified against the current published result at the beginning of the request. An error is reported if the token has expired. After a pure enable or disable operation starts, the token does not follow new results of concurrent publishing. Do not parse or generate the token manually.
        self.chunk_token = chunk_token
        # The content of the currently published chunk.
        self.content = content
        # The creation time in ISO 8601 UTC format.
        self.created_at = created_at
        # Indicates whether the chunk is enabled. Disabled chunks do not participate in retrieval. Administrative permissions are still required for chunk O&M queries.
        self.enabled = enabled
        # The name of the original file corresponding to the published chunk.
        self.file_name = file_name
        # The location in the original file, following the EB positioning format, such as p.3 for PDF, s.2 for PPT, or the worksheet name for spreadsheets. The previous location is not returned when manual editing invalidates the mapping.
        self.source_location = source_location
        # The hierarchical title path where the chunk is located. This parameter is not returned if the location cannot be determined.
        self.title_path = title_path
        # The creation time in ISO 8601 UTC format.
        self.updated_at = updated_at

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.asset_id is not None:
            result['assetId'] = self.asset_id

        if self.chunk_seq is not None:
            result['chunkSeq'] = self.chunk_seq

        if self.chunk_size is not None:
            result['chunkSize'] = self.chunk_size

        if self.chunk_token is not None:
            result['chunkToken'] = self.chunk_token

        if self.content is not None:
            result['content'] = self.content

        if self.created_at is not None:
            result['createdAt'] = self.created_at

        if self.enabled is not None:
            result['enabled'] = self.enabled

        if self.file_name is not None:
            result['fileName'] = self.file_name

        if self.source_location is not None:
            result['sourceLocation'] = self.source_location

        if self.title_path is not None:
            result['titlePath'] = self.title_path

        if self.updated_at is not None:
            result['updatedAt'] = self.updated_at

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('assetId') is not None:
            self.asset_id = m.get('assetId')

        if m.get('chunkSeq') is not None:
            self.chunk_seq = m.get('chunkSeq')

        if m.get('chunkSize') is not None:
            self.chunk_size = m.get('chunkSize')

        if m.get('chunkToken') is not None:
            self.chunk_token = m.get('chunkToken')

        if m.get('content') is not None:
            self.content = m.get('content')

        if m.get('createdAt') is not None:
            self.created_at = m.get('createdAt')

        if m.get('enabled') is not None:
            self.enabled = m.get('enabled')

        if m.get('fileName') is not None:
            self.file_name = m.get('fileName')

        if m.get('sourceLocation') is not None:
            self.source_location = m.get('sourceLocation')

        if m.get('titlePath') is not None:
            self.title_path = m.get('titlePath')

        if m.get('updatedAt') is not None:
            self.updated_at = m.get('updatedAt')

        return self

