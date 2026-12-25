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
        # The currently published chunks. Chunks are sorted by chunkSeq within a single asset, and by assetId and chunkSeq across multiple assets.
        self.items = items
        # The page size used for this request.
        self.max_results = max_results
        # The description of the masking result.
        self.message = message
        # The token used to retrieve the next page of results. Pass the nextToken value from the previous response to continue pagination. If the value is empty, all results have been returned.
        self.next_token = next_token
        # The request trace ID.
        self.request_id = request_id
        # Indicates whether the request is successful.
        self.success = success
        # The total number of chunks that match the filter conditions in the currently published generation of the asset. This parameter is returned only when assetId is specified and is not returned for cross-asset queries.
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
        chunk_type: str = None,
        content: str = None,
        content_source: str = None,
        created_at: str = None,
        enabled: bool = None,
        file_name: str = None,
        location: main_models.ListChunksResponseBodyItemsLocation = None,
        media_token: str = None,
        source_location: str = None,
        title_path: str = None,
        updated_at: str = None,
    ):
        # The asset to which the chunk belongs.
        self.asset_id = asset_id
        # The logical sequence number starting from 1 within the published asset. Re-chunking may change the sequence number. You must pass back the chunkToken of this item when editing.
        self.chunk_seq = chunk_seq
        # The number of UTF-16 code units in the chunk content, following the ChunkSize metric of EB.
        self.chunk_size = chunk_size
        # The opaque token that must be passed back exactly as received during updates. The token is validated against the current published results at the beginning of the request. An error is returned if the token has expired. The token does not track new concurrently published results after a simple start or stop operation. Do not parse or generate this token.
        self.chunk_token = chunk_token
        # TEXT indicates body text, IMAGE indicates a standalone image or an image in a document, and AUDIO and VIDEO indicate audio and video clips.
        self.chunk_type = chunk_type
        # The content of the currently published chunk.
        self.content = content
        # OCR indicates recognized text, CAPTION indicates an image caption, OCR_AND_CAPTION indicates a combination of both, ASR indicates transcription, SUBTITLE indicates a subtitle, MIXED indicates multiple sources, and NONE indicates no text.
        self.content_source = content_source
        # The creation time in ISO 8601 UTC format.
        self.created_at = created_at
        # Disabled chunks are not included in searches. Administrative permissions are still required for chunk O&M queries.
        self.enabled = enabled
        # The name of the original file corresponding to the published chunk.
        self.file_name = file_name
        # The document page number, paragraph, full image, or the start and end time of the audio or video.
        self.location = location
        # The token is valid for 15 minutes. Users with the agentcore:GetChunkMediaUrl permission on the target knowledge base can pass this token exactly as received to GetChunkMediaUrl to obtain the signed media URL for the chunk. Query again if the token expires.
        self.media_token = media_token
        # The location in the original file, following the EB format, such as p.3 for PDF, s.2 for PPT, or the worksheet name for spreadsheets. The old location is not returned if manual editing invalidates the mapping.
        self.source_location = source_location
        # The hierarchical title path where the chunk is located. This parameter is not returned if the location cannot be determined.
        self.title_path = title_path
        # The creation time in ISO 8601 UTC format.
        self.updated_at = updated_at

    def validate(self):
        if self.location:
            self.location.validate()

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

        if self.chunk_type is not None:
            result['chunkType'] = self.chunk_type

        if self.content is not None:
            result['content'] = self.content

        if self.content_source is not None:
            result['contentSource'] = self.content_source

        if self.created_at is not None:
            result['createdAt'] = self.created_at

        if self.enabled is not None:
            result['enabled'] = self.enabled

        if self.file_name is not None:
            result['fileName'] = self.file_name

        if self.location is not None:
            result['location'] = self.location.to_map()

        if self.media_token is not None:
            result['mediaToken'] = self.media_token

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

        if m.get('chunkType') is not None:
            self.chunk_type = m.get('chunkType')

        if m.get('content') is not None:
            self.content = m.get('content')

        if m.get('contentSource') is not None:
            self.content_source = m.get('contentSource')

        if m.get('createdAt') is not None:
            self.created_at = m.get('createdAt')

        if m.get('enabled') is not None:
            self.enabled = m.get('enabled')

        if m.get('fileName') is not None:
            self.file_name = m.get('fileName')

        if m.get('location') is not None:
            temp_model = main_models.ListChunksResponseBodyItemsLocation()
            self.location = temp_model.from_map(m.get('location'))

        if m.get('mediaToken') is not None:
            self.media_token = m.get('mediaToken')

        if m.get('sourceLocation') is not None:
            self.source_location = m.get('sourceLocation')

        if m.get('titlePath') is not None:
            self.title_path = m.get('titlePath')

        if m.get('updatedAt') is not None:
            self.updated_at = m.get('updatedAt')

        return self

class ListChunksResponseBodyItemsLocation(DaraModel):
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
        # The left, top, right, and bottom boundaries relative to the upper-left corner of the page. This parameter is omitted if the image cannot be located.
        self.box_px = box_px
        # The start time in milliseconds relative to the beginning of the original media.
        self.end_ms = end_ms
        # The sequence number of the image at the corresponding location, starting from 1.
        self.figure = figure
        # page indicates a page, slide indicates a slide, paragraph indicates a paragraph, image indicates a full image, and time indicates a time interval.
        self.kind = kind
        # The time in milliseconds of the video frame matched by visual search.
        self.matched_frame_ms = matched_frame_ms
        # The page number starting from 1. This parameter is returned only when kind is set to page.
        self.page = page
        # The width and height of the page in pixels. This parameter is omitted if the page cannot be located.
        self.page_size_px = page_size_px
        # The paragraph number starting from 1. This parameter is returned only when kind is set to paragraph.
        self.paragraph = paragraph
        # The slide number starting from 1. This parameter is returned only when kind is set to slide.
        self.slide = slide
        # The start time in milliseconds relative to the beginning of the original media.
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

