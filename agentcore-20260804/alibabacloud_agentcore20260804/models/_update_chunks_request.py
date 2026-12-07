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
        # 同一资产内最多 100 条。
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
        # 1 至 100 项，chunkSeq 不得重复。按请求开始读取的已发布结果校验所有令牌并固定写入目标。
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
        # This parameter is required.
        self.chunk_seq = chunk_seq
        # 原样回传查询返回的 chunkToken，请求开始已过期返回 Chunk.VersionConflict。
        # 
        # This parameter is required.
        self.chunk_token = chunk_token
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

