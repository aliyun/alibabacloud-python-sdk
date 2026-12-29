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
        # The published results that the caller has permission to access.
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
        # The final authorized and published candidates. The number of candidates may be less than topK. If a backend failure occurs, an error is returned instead of a fake success with empty results.
        self.chunks = chunks
        # The actual final ranking stage, such as keyword, vector, rrf, weighted, or rerank. This does not replace the detailed scores.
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
        # The logical sequence number starting from 1 within the published asset.
        self.chunk_seq = chunk_seq
        # The opaque token passed back as-is during updates. It is verified against the current published results at the beginning of the request, and an error is reported if it has expired. After a simple start/stop operation, it does not follow newly published concurrent results, and must not be parsed or generated manually.
        self.chunk_token = chunk_token
        # The type of the chunk. TEXT indicates body text, IMAGE indicates a standalone image or an image in a document, and AUDIO and VIDEO indicate audio and video segments. If omitted, it is processed as TEXT.
        self.chunk_type = chunk_type
        # The chunk content that has passed the permission, enablement status, and published version verification.
        self.content = content
        # The source of the text. OCR indicates recognized text, CAPTION indicates image captions, OCR_AND_CAPTION indicates a combination of both, ASR indicates transcription, SUBTITLE indicates subtitles, MIXED indicates multiple sources, and NONE indicates no text.
        self.content_source = content_source
        # The MIME type of the media file corresponding to the signed URL.
        self.content_type = content_type
        # The UTC time when the signed media URL expires.
        self.expires_at = expires_at
        # The file name consistent with the published original file, which is not affected by changes to the asset display name.
        self.file_name = file_name
        # The location of the chunk, such as the document page number, paragraph, full image, or the start and end time of an audio or video segment.
        self.location = location
        # The token is valid for 15 minutes. Users with the agentcore:GetChunkMediaUrl permission for the target knowledge base can pass this token as-is to GetChunkMediaUrl to obtain the signed media URL for the chunk. Query again after the token expires.
        self.media_token = media_token
        # The signed media URL returned directly in URL mode. It is valid for 15 minutes, subject to expiresAt. Do not persist or log this URL.
        self.media_url = media_url
        # The ranking score interpreted by scoreType. Normalization is not guaranteed, and scores cannot be directly compared across different modes or queries.
        self.score = score
        # The detailed normalized scores for the vector, keyword, fusion, and reranking stages. Stages that are not involved are not returned.
        self.scores = scores
        # The source location, such as p.3 for a PDF page, s.2 for a PPT slide, or a worksheet name. This field is not returned if the location cannot be mapped.
        self.source_location = source_location
        # The title hierarchy to which the matched chunk belongs. This field is not returned if the hierarchy cannot be located.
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
        # The normalized score of the fusion stage. This score is not returned if the stage is not used.
        self.fusion = fusion
        # The normalized score of the keyword channel. This score is not returned if the channel is not used.
        self.keyword = keyword
        # The normalized score of the reranking stage. This score is not returned if the stage is not used.
        self.rerank = rerank
        # The normalized score for the vector channel. This field is not returned if the vector channel is not involved.
        self.vector = vector
        # The normalized score of the visual vector channel for the image-text model. This score is returned only when a visual vector match occurs.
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
        # The left, top, right, and bottom boundaries relative to the upper-left corner of the page. This field is omitted if the image cannot be located.
        self.box_px = box_px
        # The start time of the segment in milliseconds relative to the beginning of the original media.
        self.end_ms = end_ms
        # The sequence number of the image at the corresponding location, starting from 1.
        self.figure = figure
        # The type of location. page indicates a page, slide indicates a slide, paragraph indicates a paragraph, image indicates a full image, and time indicates a time interval.
        self.kind = kind
        # The timestamp in milliseconds of the video frame matched by visual retrieval.
        self.matched_frame_ms = matched_frame_ms
        # The page number starting from 1. This field is returned only when kind is page.
        self.page = page
        # The width and height of the page in pixels. This field is omitted if the page cannot be located.
        self.page_size_px = page_size_px
        # The paragraph number starting from 1. This field is returned only when kind is paragraph.
        self.paragraph = paragraph
        # The slide number starting from 1. This field is returned only when kind is slide.
        self.slide = slide
        # The start time of the segment in milliseconds relative to the beginning of the original media.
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

