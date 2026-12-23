# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_agentcore20260804 import models as main_models
from darabonba.model import DaraModel

class UpdateChunksRequest(DaraModel):
    def __init__(
        self,
        body: main_models.UpdateChunksRequestBody = None,
    ):
        # A maximum of 100 items within the same asset.
        # 
        # This parameter is required.
        self.body = body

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

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('body') is not None:
            temp_model = main_models.UpdateChunksRequestBody()
            self.body = temp_model.from_map(m.get('body'))

        return self

class UpdateChunksRequestBody(DaraModel):
    def __init__(
        self,
        chunks: List[main_models.UpdateChunksRequestBodyChunks] = None,
    ):
        # The list of chunks. 1 to 100 items are supported, and chunkSeq must be unique. All tokens are validated and write targets are fixed based on the published results read at the start of the request.
        # 
        # This parameter is required.
        self.chunks = chunks

    def validate(self):
        if self.chunks:
            for v1 in self.chunks:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['chunks'] = []
        if self.chunks is not None:
            for k1 in self.chunks:
                result['chunks'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.chunks = []
        if m.get('chunks') is not None:
            for k1 in m.get('chunks'):
                temp_model = main_models.UpdateChunksRequestBodyChunks()
                self.chunks.append(temp_model.from_map(k1))

        return self

class UpdateChunksRequestBodyChunks(DaraModel):
    def __init__(
        self,
        chunk_seq: int = None,
        chunk_token: str = None,
        enabled: bool = None,
    ):
        # The logical sequence number of the chunk within the asset, starting from 1. This number must be returned together with the chunkToken of the item.
        # 
        # This parameter is required.
        self.chunk_seq = chunk_seq
        # The chunk token returned by the query. Pass this value back as is. If the token has expired at the start of the request, Chunk.VersionConflict is returned.
        # 
        # This parameter is required.
        self.chunk_token = chunk_token
        # Specifies whether to enable the chunk. Valid values:
        # - true: Enabled.
        # - false: Disabled.
        # Only the published results determined at the start of the request are modified. Indexes are synchronized asynchronously, and retrieval may experience brief delays.
        # 
        # This parameter is required.
        self.enabled = enabled

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.chunk_seq is not None:
            result['chunkSeq'] = self.chunk_seq

        if self.chunk_token is not None:
            result['chunkToken'] = self.chunk_token

        if self.enabled is not None:
            result['enabled'] = self.enabled

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('chunkSeq') is not None:
            self.chunk_seq = m.get('chunkSeq')

        if m.get('chunkToken') is not None:
            self.chunk_token = m.get('chunkToken')

        if m.get('enabled') is not None:
            self.enabled = m.get('enabled')

        return self

