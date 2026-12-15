# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_agentcore20260804 import models as main_models
from darabonba.model import DaraModel

class UpdateChunkRequest(DaraModel):
    def __init__(
        self,
        body: main_models.UpdateChunkRequestBody = None,
        client_token: str = None,
    ):
        # You must provide the chunkToken and at least one of the content or enabled parameters.
        # 
        # This parameter is required.
        self.body = body
        # Required when modifying the content. Used for idempotent retries of asynchronous editing. Not used as a query parameter for GetAsset. If the same token is used with different parameters, IdempotencyConflict is returned. Can be omitted when only modifying the enabled status, and no asynchronous receipt is created.
        self.client_token = client_token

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

        if self.client_token is not None:
            result['clientToken'] = self.client_token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('body') is not None:
            temp_model = main_models.UpdateChunkRequestBody()
            self.body = temp_model.from_map(m.get('body'))

        if m.get('clientToken') is not None:
            self.client_token = m.get('clientToken')

        return self

class UpdateChunkRequestBody(DaraModel):
    def __init__(
        self,
        chunk_token: str = None,
        content: str = None,
        enabled: bool = None,
    ):
        # Pass back the chunkToken returned by GetChunk, ListChunks, or SearchKnowledgeBase as is. Do not parse or generate it yourself. If the token has expired at the beginning of the request, Chunk.VersionConflict is returned.
        # 
        # This parameter is required.
        self.chunk_token = chunk_token
        # Replaces the chunk content. The maximum length is 32,768 characters. Affected vectors are regenerated before the new generation is published. If omitted, the original content is retained.
        self.content = content
        # Specifies whether to enable the chunk. A value of true indicates that the chunk is enabled, and a value of false indicates that the chunk is disabled. A pure enable or disable operation only modifies the published result determined at the beginning of the request, and does not follow new results during the process. Indexes are synchronized asynchronously, and retrieval may experience brief delays. If omitted, the original enabled status is retained.
        self.enabled = enabled

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.chunk_token is not None:
            result['chunkToken'] = self.chunk_token

        if self.content is not None:
            result['content'] = self.content

        if self.enabled is not None:
            result['enabled'] = self.enabled

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('chunkToken') is not None:
            self.chunk_token = m.get('chunkToken')

        if m.get('content') is not None:
            self.content = m.get('content')

        if m.get('enabled') is not None:
            self.enabled = m.get('enabled')

        return self

