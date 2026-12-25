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
        chunk_type: str = None,
        content: str = None,
        content_source: str = None,
        content_type: str = None,
        expires_at: str = None,
        file_name: str = None,
        location: main_models.SearchKnowledgeBaseResponseBodyDataChunksLocation = None,
        media_token: str = None,
        media_url: str = None,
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
        # TEXT 表示正文，IMAGE 表示独立图片或文档中的图片，AUDIO 和 VIDEO 表示音视频片段。省略时按 TEXT 处理。
        self.chunk_type = chunk_type
        # The chunk content that has passed permission, enablement status, and published version validations.
        self.content = content
        # OCR 为识别文字，CAPTION 为图注，OCR_AND_CAPTION 为两者合并，ASR 为转写，SUBTITLE 为字幕，MIXED 为多来源，NONE 为无文字。
        self.content_source = content_source
        # 签名地址对应媒体文件的 MIME 类型。
        self.content_type = content_type
        # 媒体签名地址过期的 UTC 时间。
        self.expires_at = expires_at
        # The file name that matches the published original file. It is not affected by changes to the asset display name.
        self.file_name = file_name
        # 文档页码、段落、整图或音视频起止时间。
        self.location = location
        # 有效期 15 分钟。拥有目标知识库 agentcore:GetChunkMediaUrl 权限的用户可将此令牌原样传给 GetChunkMediaUrl，获取该切片的媒体签名地址。过期后请重新查询。
        self.media_token = media_token
        # URL 模式直返的媒体签名地址，有效期 15 分钟，以 expiresAt 为准。请勿持久保存或写入日志。
        self.media_url = media_url
        # The ranking score interpreted by scoreType. It is not guaranteed to be normalized and cannot be directly compared across different modes or queries.
        self.score = score
        # Retains the detailed normalized scores for the vector, keyword, fusion, and reranking stages. Stages not involved are not returned.
        self.scores = scores
        # The source location, such as p.3 for PDF pages, s.2 for PPT slides, or a worksheet name. It is not returned if it cannot be mapped.
        self.source_location = source_location
        # The title hierarchy to which the matched chunk belongs. It is not returned if it cannot be located.
        self.title_path = title_path

    def validate(self):
        if self.location:
            self.location.validate()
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

        if self.chunk_type is not None:
            result['chunkType'] = self.chunk_type

        if self.content is not None:
            result['content'] = self.content

        if self.content_source is not None:
            result['contentSource'] = self.content_source

        if self.content_type is not None:
            result['contentType'] = self.content_type

        if self.expires_at is not None:
            result['expiresAt'] = self.expires_at

        if self.file_name is not None:
            result['fileName'] = self.file_name

        if self.location is not None:
            result['location'] = self.location.to_map()

        if self.media_token is not None:
            result['mediaToken'] = self.media_token

        if self.media_url is not None:
            result['mediaUrl'] = self.media_url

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

        if m.get('chunkType') is not None:
            self.chunk_type = m.get('chunkType')

        if m.get('content') is not None:
            self.content = m.get('content')

        if m.get('contentSource') is not None:
            self.content_source = m.get('contentSource')

        if m.get('contentType') is not None:
            self.content_type = m.get('contentType')

        if m.get('expiresAt') is not None:
            self.expires_at = m.get('expiresAt')

        if m.get('fileName') is not None:
            self.file_name = m.get('fileName')

        if m.get('location') is not None:
            temp_model = main_models.SearchKnowledgeBaseResponseBodyDataChunksLocation()
            self.location = temp_model.from_map(m.get('location'))

        if m.get('mediaToken') is not None:
            self.media_token = m.get('mediaToken')

        if m.get('mediaUrl') is not None:
            self.media_url = m.get('mediaUrl')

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
        visual: float = None,
    ):
        # The normalized score for the fusion stage. It is not returned if this stage is not involved.
        self.fusion = fusion
        # The normalized score for the keyword channel. It is not returned if this stage is not involved.
        self.keyword = keyword
        # The normalized score for the reranking stage. It is not returned if this stage is not involved.
        self.rerank = rerank
        # The normalized score for the vector channel. It is not returned if this stage is not involved.
        self.vector = vector
        # 图文模型的视觉向量通道归一化分数，仅视觉向量命中时返回。
        self.visual = visual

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

        if self.visual is not None:
            result['visual'] = self.visual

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

        if m.get('visual') is not None:
            self.visual = m.get('visual')

        return self

class SearchKnowledgeBaseResponseBodyDataChunksLocation(DaraModel):
    def __init__(
        self,
        box_px: List[int] = None,
        end_ms: int = None,
        figure: int = None,
        kind: str = None,
        matched_frame_ms: int = None,
        page: int = None,
        page_size_px: List[int] = None,
        paragraph: int = None,
        slide: int = None,
        start_ms: int = None,
    ):
        # 相对于页面左上角，依次为左、上、右、下边界，无法定位时省略。
        self.box_px = box_px
        # 相对原始媒体起点的毫秒数。
        self.end_ms = end_ms
        # 图片在对应位置的序号，从 1 开始。
        self.figure = figure
        # page 表示页，slide 表示幻灯片，paragraph 表示段落，image 表示整图，time 表示时间区间。
        self.kind = kind
        # 视觉检索命中视频画面的毫秒位置。
        self.matched_frame_ms = matched_frame_ms
        # 从 1 开始，仅在 kind 为 page 时返回。
        self.page = page
        # 依次为宽和高，无法定位页面时省略。
        self.page_size_px = page_size_px
        # 从 1 开始，仅在 kind 为 paragraph 时返回。
        self.paragraph = paragraph
        # 从 1 开始，仅在 kind 为 slide 时返回。
        self.slide = slide
        # 相对原始媒体起点的毫秒数。
        self.start_ms = start_ms

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.box_px is not None:
            result['boxPx'] = self.box_px

        if self.end_ms is not None:
            result['endMs'] = self.end_ms

        if self.figure is not None:
            result['figure'] = self.figure

        if self.kind is not None:
            result['kind'] = self.kind

        if self.matched_frame_ms is not None:
            result['matchedFrameMs'] = self.matched_frame_ms

        if self.page is not None:
            result['page'] = self.page

        if self.page_size_px is not None:
            result['pageSizePx'] = self.page_size_px

        if self.paragraph is not None:
            result['paragraph'] = self.paragraph

        if self.slide is not None:
            result['slide'] = self.slide

        if self.start_ms is not None:
            result['startMs'] = self.start_ms

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('boxPx') is not None:
            self.box_px = m.get('boxPx')

        if m.get('endMs') is not None:
            self.end_ms = m.get('endMs')

        if m.get('figure') is not None:
            self.figure = m.get('figure')

        if m.get('kind') is not None:
            self.kind = m.get('kind')

        if m.get('matchedFrameMs') is not None:
            self.matched_frame_ms = m.get('matchedFrameMs')

        if m.get('page') is not None:
            self.page = m.get('page')

        if m.get('pageSizePx') is not None:
            self.page_size_px = m.get('pageSizePx')

        if m.get('paragraph') is not None:
            self.paragraph = m.get('paragraph')

        if m.get('slide') is not None:
            self.slide = m.get('slide')

        if m.get('startMs') is not None:
            self.start_ms = m.get('startMs')

        return self

