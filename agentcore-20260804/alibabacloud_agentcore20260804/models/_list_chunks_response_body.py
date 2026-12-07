# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_agentcore20260804 import models as main_models
from darabonba.model import DaraModel

class ListChunksResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        http_status_code: int = None,
        items: List[main_models.ListChunksResponseBodyItems] = None,
        max_results: int = None,
        message: str = None,
        next_token: str = None,
        request_id: str = None,
        success: bool = None,
        total_count: int = None,
    ):
        # The stable result code.
        self.code = code
        # The actual HTTP status code.
        self.http_status_code = http_status_code
        # The currently published chunks. Chunks within a single asset are sorted by chunkSeq. Chunks across assets are sorted by assetId and chunkSeq.
        self.items = items
        # The page size used for this request.
        self.max_results = max_results
        # The description of the data masking result.
        self.message = message
        # The next token. Pass the nextToken from the previous response as is to continue pagination. If this parameter is empty, pagination ends.
        self.next_token = next_token
        # The request tracking ID.
        self.request_id = request_id
        # Indicates whether the request is successful.
        self.success = success
        # The total number of chunks that meet the filter conditions in the current published generation of the asset. This parameter is returned only when assetId is specified. It is not returned for cross-asset queries.
        self.total_count = total_count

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
        if self.code is not None:
            result['code'] = self.code

        if self.http_status_code is not None:
            result['httpStatusCode'] = self.http_status_code

        result['items'] = []
        if self.items is not None:
            for k1 in self.items:
                result['items'].append(k1.to_map() if k1 else None)

        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.message is not None:
            result['message'] = self.message

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.success is not None:
            result['success'] = self.success

        if self.total_count is not None:
            result['totalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')

        if m.get('httpStatusCode') is not None:
            self.http_status_code = m.get('httpStatusCode')

        self.items = []
        if m.get('items') is not None:
            for k1 in m.get('items'):
                temp_model = main_models.ListChunksResponseBodyItems()
                self.items.append(temp_model.from_map(k1))

        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('success') is not None:
            self.success = m.get('success')

        if m.get('totalCount') is not None:
            self.total_count = m.get('totalCount')

        return self

class ListChunksResponseBodyItems(DaraModel):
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
        # The logical sequence number starting from 1 within the published asset. Re-chunking may change the sequence number. When editing, you must pass back the chunkToken of this item at the same time.
        self.chunk_seq = chunk_seq
        # The number of UTF-16 code units in the chunk content, following the EB ChunkSize metric.
        self.chunk_size = chunk_size
        # The opaque token passed back as is during updates. The token is verified against the current publish result at the beginning of the request. If the token has expired, an error is returned. After a pure enable or disable operation starts, the token does not follow new concurrent publish results. Do not parse or generate this token manually.
        self.chunk_token = chunk_token
        # The content of the currently published chunk.
        self.content = content
        # The creation time in ISO 8601 UTC format.
        self.created_at = created_at
        # Indicates whether the chunk is enabled. Disabled chunks do not participate in retrieval. Administrative permissions are still required for chunk O&M queries.
        self.enabled = enabled
        # The name of the original file corresponding to the published chunk.
        self.file_name = file_name
        # The location in the original file, following the EB positioning format, such as p.3 for PDF, s.2 for PPT, or the worksheet name for spreadsheets. The old location is not returned if manual editing invalidates the mapping.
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

