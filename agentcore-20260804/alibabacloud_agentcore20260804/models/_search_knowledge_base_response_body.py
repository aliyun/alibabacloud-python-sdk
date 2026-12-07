# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_agentcore20260804 import models as main_models
from darabonba.model import DaraModel

class SearchKnowledgeBaseResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.SearchKnowledgeBaseResponseBodyData = None,
        http_status_code: int = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The stable result code.
        self.code = code
        # Contains only published results that the caller is authorized to access.
        self.data = data
        # The actual HTTP status code.
        self.http_status_code = http_status_code
        # The description of the data masking result.
        self.message = message
        # The request trace ID.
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
            temp_model = main_models.SearchKnowledgeBaseResponseBodyData()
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

class SearchKnowledgeBaseResponseBodyData(DaraModel):
    def __init__(
        self,
        chunks: List[main_models.SearchKnowledgeBaseResponseBodyDataChunks] = None,
        score_type: str = None,
        time_spent: int = None,
    ):
        # The final authorized and published candidates, which may be fewer than topK. Backend failures return an error rather than faking success with empty results.
        self.chunks = chunks
        # Specifies the actual final ranking stage: keyword, vector, rrf, weighted, or rerank. This does not replace the detailed scores.
        self.score_type = score_type
        # The server-side processing duration for this knowledge base retrieval, in milliseconds.
        self.time_spent = time_spent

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

        if self.score_type is not None:
            result['scoreType'] = self.score_type

        if self.time_spent is not None:
            result['timeSpent'] = self.time_spent

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.chunks = []
        if m.get('chunks') is not None:
            for k1 in m.get('chunks'):
                temp_model = main_models.SearchKnowledgeBaseResponseBodyDataChunks()
                self.chunks.append(temp_model.from_map(k1))

        if m.get('scoreType') is not None:
            self.score_type = m.get('scoreType')

        if m.get('timeSpent') is not None:
            self.time_spent = m.get('timeSpent')

        return self

class SearchKnowledgeBaseResponseBodyDataChunks(DaraModel):
    def __init__(
        self,
        asset_id: str = None,
        asset_name: str = None,
        chunk_seq: int = None,
        chunk_token: str = None,
        content: str = None,
        file_name: str = None,
        score: float = None,
        scores: main_models.SearchKnowledgeBaseResponseBodyDataChunksScores = None,
        source_location: str = None,
        title_path: str = None,
    ):
        # The asset to which the matched chunk belongs.
        self.asset_id = asset_id
        # The display name of the matched asset.
        self.asset_name = asset_name
        # The 1-based logical sequence number within the published asset.
        self.chunk_seq = chunk_seq
        # An opaque token to be passed back as-is during updates. It is validated against the current published results at the beginning of the request, and an error is returned if it has expired. It does not track concurrently published new results after pure start-stop operations, and must not be parsed or generated manually.
        self.chunk_token = chunk_token
        # The chunk content that has passed permission, enablement status, and published version validations.
        self.content = content
        # The file name that matches the published original file. It is not affected by changes to the asset display name.
        self.file_name = file_name
        # The ranking score interpreted by scoreType. It is not guaranteed to be normalized and cannot be directly compared across different modes or queries.
        self.score = score
        # Retains the detailed normalized scores for the vector, keyword, fusion, and reranking stages. Stages not involved are not returned.
        self.scores = scores
        # The source location, such as p.3 for PDF pages, s.2 for PPT slides, or a worksheet name. It is not returned if it cannot be mapped.
        self.source_location = source_location
        # The title hierarchy to which the matched chunk belongs. It is not returned if it cannot be located.
        self.title_path = title_path

    def validate(self):
        if self.scores:
            self.scores.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.asset_id is not None:
            result['assetId'] = self.asset_id

        if self.asset_name is not None:
            result['assetName'] = self.asset_name

        if self.chunk_seq is not None:
            result['chunkSeq'] = self.chunk_seq

        if self.chunk_token is not None:
            result['chunkToken'] = self.chunk_token

        if self.content is not None:
            result['content'] = self.content

        if self.file_name is not None:
            result['fileName'] = self.file_name

        if self.score is not None:
            result['score'] = self.score

        if self.scores is not None:
            result['scores'] = self.scores.to_map()

        if self.source_location is not None:
            result['sourceLocation'] = self.source_location

        if self.title_path is not None:
            result['titlePath'] = self.title_path

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('assetId') is not None:
            self.asset_id = m.get('assetId')

        if m.get('assetName') is not None:
            self.asset_name = m.get('assetName')

        if m.get('chunkSeq') is not None:
            self.chunk_seq = m.get('chunkSeq')

        if m.get('chunkToken') is not None:
            self.chunk_token = m.get('chunkToken')

        if m.get('content') is not None:
            self.content = m.get('content')

        if m.get('fileName') is not None:
            self.file_name = m.get('fileName')

        if m.get('score') is not None:
            self.score = m.get('score')

        if m.get('scores') is not None:
            temp_model = main_models.SearchKnowledgeBaseResponseBodyDataChunksScores()
            self.scores = temp_model.from_map(m.get('scores'))

        if m.get('sourceLocation') is not None:
            self.source_location = m.get('sourceLocation')

        if m.get('titlePath') is not None:
            self.title_path = m.get('titlePath')

        return self

class SearchKnowledgeBaseResponseBodyDataChunksScores(DaraModel):
    def __init__(
        self,
        fusion: float = None,
        keyword: float = None,
        rerank: float = None,
        vector: float = None,
    ):
        # The normalized score for the fusion stage. It is not returned if this stage is not involved.
        self.fusion = fusion
        # The normalized score for the keyword channel. It is not returned if this stage is not involved.
        self.keyword = keyword
        # The normalized score for the reranking stage. It is not returned if this stage is not involved.
        self.rerank = rerank
        # The normalized score for the vector channel. It is not returned if this stage is not involved.
        self.vector = vector

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.fusion is not None:
            result['fusion'] = self.fusion

        if self.keyword is not None:
            result['keyword'] = self.keyword

        if self.rerank is not None:
            result['rerank'] = self.rerank

        if self.vector is not None:
            result['vector'] = self.vector

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('fusion') is not None:
            self.fusion = m.get('fusion')

        if m.get('keyword') is not None:
            self.keyword = m.get('keyword')

        if m.get('rerank') is not None:
            self.rerank = m.get('rerank')

        if m.get('vector') is not None:
            self.vector = m.get('vector')

        return self

