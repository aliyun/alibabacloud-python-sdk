# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_agentcore20260804 import models as main_models
from darabonba.model import DaraModel

class SearchKnowledgeBaseRequest(DaraModel):
    def __init__(
        self,
        body: main_models.SearchKnowledgeBaseRequestBody = None,
    ):
        # The search text and the search configuration overrides for the current request. If the mode, count, fusion, and reranking parameters are omitted, the knowledge base configuration is used. If the knowledge base is not configured, the system default values specified in each field description are used. If metadataFilter is omitted, no metadata filtering is applied.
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
            temp_model = main_models.SearchKnowledgeBaseRequestBody()
            self.body = temp_model.from_map(m.get('body'))

        return self

class SearchKnowledgeBaseRequestBody(DaraModel):
    def __init__(
        self,
        audios: List[main_models.SearchKnowledgeBaseRequestBodyAudios] = None,
        images: List[main_models.SearchKnowledgeBaseRequestBodyImages] = None,
        media_return_mode: str = None,
        metadata_filter: str = None,
        mode: str = None,
        query: str = None,
        rank_algorithm: str = None,
        rerank: bool = None,
        rerank_model: str = None,
        result_types: List[str] = None,
        rrf_k: int = None,
        tags: main_models.SearchKnowledgeBaseRequestBodyTags = None,
        top_k: int = None,
        vector_weight: float = None,
        videos: List[main_models.SearchKnowledgeBaseRequestBodyVideos] = None,
    ):
        # 提供此项时，须同时提供 format 和纯 Base64 编码的 data。支持 mp3、wav、m4a，解码后不超过 3 MiB，最长 30 秒。
        self.audios = audios
        # 提供此项时，须同时提供 format 和纯 Base64 编码的 data。支持 png 和 jpeg，解码后不超过 5 MiB，像素总数不超过 2000 万。
        self.images = images
        # 默认 REFERENCE。已就绪的媒体结果返回 mediaToken，使用 mediaToken 通过 agentcore:GetChunkMediaUrl 换取媒体下载地址。URL 模式凭检索权限直接返回 mediaUrl、expiresAt 和 contentType。两种模式的令牌和签名地址有效期均为 15 分钟。
        self.media_return_mode = media_return_mode
        # The JSON expression tree used to filter search results by document metadata. The maximum length is 8,192 characters. Logical nodes include {"AndAll":[child nodes...]} (all conditions met), {"OrAll":[child nodes...]} (any condition met), and {"NotAll":[child nodes...]} (no conditions met). Nesting is supported. Leaf nodes are formatted as {"Key":field name,"Operator":operator,"Value":value}. For In and NotIn operators, use "Values":[values...]. Valid operators include Equals, NotEquals, In, NotIn, GreaterThan, GreaterThanOrEqual, LessThan, LessThanOrEqual, StartsWith, and StringContains. Range operators apply only to LONG, DOUBLE, and DATETIME types. String operators apply only to the STRING type. Fields must be declared in the metadataSchema of the knowledge base. The nesting depth cannot exceed 5, and the total number of leaf conditions cannot exceed 20. DATETIME values accept ISO-8601 format with time zones, yyyy-MM-dd HH:mm:ss, or yyyy-MM-dd. OTS DSL, system fields, and tenant control fields are not accepted.
        self.metadata_filter = metadata_filter
        # The retrieve mode. Valid values:
        # - KEYWORD: Keyword retrieve.
        # - VECTOR: Vector retrieve.
        # - HYBRID: Hybrid retrieve.
        # If this parameter is omitted, the knowledge base configuration is used. If the knowledge base is not configured, the default value is HYBRID.
        self.mode = mode
        # The text used for both keyword retrieve and vector retrieve. The maximum length is 4,096 characters.
        self.query = query
        # The fusion algorithm. Valid values:
        # - RRF: Reciprocal rank fusion.
        # - WEIGHTED: Weighted normalization fusion.
        # This parameter takes effect only in HYBRID mode. If WEIGHTED is explicitly passed in a non-HYBRID mode, an InvalidParameter error is returned. If this parameter is omitted, the knowledge base configuration is used. If the knowledge base is not configured, the default value is RRF.
        self.rank_algorithm = rank_algorithm
        # Specifies whether to rerank the results. This parameter applies to the KEYWORD, VECTOR, and HYBRID modes. An explicit value overrides the knowledge base configuration. If this parameter is omitted, the knowledge base configuration is used. If the knowledge base is not configured, the default value is false.
        self.rerank = rerank
        # The reranking model. This parameter takes effect in all search modes when reranking is enabled. Valid values: qwen3-rerank, qwen3.7-text-rerank, gte-rerank-v2, and qwen3-vl-rerank. If this parameter is omitted, the knowledge base configuration is used. If the knowledge base is not configured, the default value is qwen3-rerank. Score distributions across different models are not comparable. Use a fixed model for each knowledge base.
        self.rerank_model = rerank_model
        # 可组合指定 TEXT、IMAGE、AUDIO 或 VIDEO，不允许空数组或重复值。省略时检索知识库支持的全部切片类型，纯文本库仅检索 TEXT。使用图片、音频或视频查询时也可省略。仅检索正文时请指定 TEXT。
        self.result_types = result_types
        # The RRF fusion parameter k that overrides the knowledge base configuration for the current request. This parameter takes effect only in HYBRID mode and must be greater than 0. If this parameter is omitted, the knowledge base configuration is used. If the knowledge base is not configured, the default value is 60.
        self.rrf_k = rrf_k
        # 按文档标签筛选切片。省略时不按标签过滤。指定时只能填写 orAll 和 andAll 中的一项。每项支持 1 至 64 个标签，每个标签为 1 至 128 个字符，重复标签会去重。同时指定 metadataFilter 时，文档必须同时满足标签和元数据过滤条件。
        self.tags = tags
        # The expected number of results. Valid values: 1 to 100. If this parameter is omitted, the knowledge base configuration is used. If the knowledge base is not configured, the default value is 10. The actual number of results may be smaller after permission and filtering verification.
        self.top_k = top_k
        # The vector path weight for WEIGHTED fusion. Valid values: 0 to 1. The keyword path weight is 1 minus this value. If this parameter is omitted, the knowledge base configuration is used. If the knowledge base is not configured, the default value is 0.7.
        self.vector_weight = vector_weight
        # 提供此项时，须同时提供 format 和纯 Base64 编码的 data。支持 mp4、mov、webm，解码后不超过 5 MiB，最长 60 秒。
        self.videos = videos

    def validate(self):
        if self.audios:
            for v1 in self.audios:
                 if v1:
                    v1.validate()
        if self.images:
            for v1 in self.images:
                 if v1:
                    v1.validate()
        if self.tags:
            self.tags.validate()
        if self.videos:
            for v1 in self.videos:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['audios'] = []
        if self.audios is not None:
            for k1 in self.audios:
                result['audios'].append(k1.to_map() if k1 else None)

        result['images'] = []
        if self.images is not None:
            for k1 in self.images:
                result['images'].append(k1.to_map() if k1 else None)

        if self.media_return_mode is not None:
            result['mediaReturnMode'] = self.media_return_mode

        if self.metadata_filter is not None:
            result['metadataFilter'] = self.metadata_filter

        if self.mode is not None:
            result['mode'] = self.mode

        if self.query is not None:
            result['query'] = self.query

        if self.rank_algorithm is not None:
            result['rankAlgorithm'] = self.rank_algorithm

        if self.rerank is not None:
            result['rerank'] = self.rerank

        if self.rerank_model is not None:
            result['rerankModel'] = self.rerank_model

        if self.result_types is not None:
            result['resultTypes'] = self.result_types

        if self.rrf_k is not None:
            result['rrfK'] = self.rrf_k

        if self.tags is not None:
            result['tags'] = self.tags.to_map()

        if self.top_k is not None:
            result['topK'] = self.top_k

        if self.vector_weight is not None:
            result['vectorWeight'] = self.vector_weight

        result['videos'] = []
        if self.videos is not None:
            for k1 in self.videos:
                result['videos'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.audios = []
        if m.get('audios') is not None:
            for k1 in m.get('audios'):
                temp_model = main_models.SearchKnowledgeBaseRequestBodyAudios()
                self.audios.append(temp_model.from_map(k1))

        self.images = []
        if m.get('images') is not None:
            for k1 in m.get('images'):
                temp_model = main_models.SearchKnowledgeBaseRequestBodyImages()
                self.images.append(temp_model.from_map(k1))

        if m.get('mediaReturnMode') is not None:
            self.media_return_mode = m.get('mediaReturnMode')

        if m.get('metadataFilter') is not None:
            self.metadata_filter = m.get('metadataFilter')

        if m.get('mode') is not None:
            self.mode = m.get('mode')

        if m.get('query') is not None:
            self.query = m.get('query')

        if m.get('rankAlgorithm') is not None:
            self.rank_algorithm = m.get('rankAlgorithm')

        if m.get('rerank') is not None:
            self.rerank = m.get('rerank')

        if m.get('rerankModel') is not None:
            self.rerank_model = m.get('rerankModel')

        if m.get('resultTypes') is not None:
            self.result_types = m.get('resultTypes')

        if m.get('rrfK') is not None:
            self.rrf_k = m.get('rrfK')

        if m.get('tags') is not None:
            temp_model = main_models.SearchKnowledgeBaseRequestBodyTags()
            self.tags = temp_model.from_map(m.get('tags'))

        if m.get('topK') is not None:
            self.top_k = m.get('topK')

        if m.get('vectorWeight') is not None:
            self.vector_weight = m.get('vectorWeight')

        self.videos = []
        if m.get('videos') is not None:
            for k1 in m.get('videos'):
                temp_model = main_models.SearchKnowledgeBaseRequestBodyVideos()
                self.videos.append(temp_model.from_map(k1))

        return self

class SearchKnowledgeBaseRequestBodyVideos(DaraModel):
    def __init__(
        self,
        data: str = None,
        format: str = None,
    ):
        # 纯 Base64 编码，解码后不超过 5 MiB，最长 60 秒。禁止传入 URL 或 data URI 前缀。
        self.data = data
        # 支持 mp4、mov、webm。
        self.format = format

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data is not None:
            result['data'] = self.data

        if self.format is not None:
            result['format'] = self.format

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('data') is not None:
            self.data = m.get('data')

        if m.get('format') is not None:
            self.format = m.get('format')

        return self

class SearchKnowledgeBaseRequestBodyTags(DaraModel):
    def __init__(
        self,
        and_all: List[str] = None,
        or_all: List[str] = None,
    ):
        # 文档必须同时包含全部指定标签。
        self.and_all = and_all
        # 文档包含任一指定标签即可。
        self.or_all = or_all

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.and_all is not None:
            result['andAll'] = self.and_all

        if self.or_all is not None:
            result['orAll'] = self.or_all

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('andAll') is not None:
            self.and_all = m.get('andAll')

        if m.get('orAll') is not None:
            self.or_all = m.get('orAll')

        return self

class SearchKnowledgeBaseRequestBodyImages(DaraModel):
    def __init__(
        self,
        data: str = None,
        format: str = None,
    ):
        # 纯 Base64 编码，解码后不超过 5 MiB，像素总数不超过 2000 万。禁止传入 URL 或 data URI 前缀。
        self.data = data
        # 支持 png 和 jpeg。
        self.format = format

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data is not None:
            result['data'] = self.data

        if self.format is not None:
            result['format'] = self.format

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('data') is not None:
            self.data = m.get('data')

        if m.get('format') is not None:
            self.format = m.get('format')

        return self

class SearchKnowledgeBaseRequestBodyAudios(DaraModel):
    def __init__(
        self,
        data: str = None,
        format: str = None,
    ):
        # 纯 Base64 编码，解码后不超过 3 MiB。最长 30 秒。禁止传入 URL 或 data URI 前缀。
        self.data = data
        # 支持 mp3、wav、m4a。
        self.format = format

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data is not None:
            result['data'] = self.data

        if self.format is not None:
            result['format'] = self.format

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('data') is not None:
            self.data = m.get('data')

        if m.get('format') is not None:
            self.format = m.get('format')

        return self

