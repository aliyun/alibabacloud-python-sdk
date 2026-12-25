# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_agentcore20260804 import models as main_models
from darabonba.model import DaraModel

class UpdateKnowledgeBaseRequest(DaraModel):
    def __init__(
        self,
        body: main_models.UpdateKnowledgeBaseRequestBody = None,
        client_token: str = None,
    ):
        # The request body for updating a knowledge base. You must specify at least one field to update. Unspecified fields remain unchanged. To clear the description, pass an empty string to the description field. If the description field is omitted, the description is not modified.
        # 
        # This parameter is required.
        self.body = body
        # Optional. The client token for idempotency. If a retry is performed on the same knowledge base with the same client token and the same update content, the accepted result is returned without further modifications. If the content is different, an IdempotencyConflict error is returned.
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
            temp_model = main_models.UpdateKnowledgeBaseRequestBody()
            self.body = temp_model.from_map(m.get('body'))

        if m.get('clientToken') is not None:
            self.client_token = m.get('clientToken')

        return self

class UpdateKnowledgeBaseRequestBody(DaraModel):
    def __init__(
        self,
        chunk_configuration: main_models.UpdateKnowledgeBaseRequestBodyChunkConfiguration = None,
        description: str = None,
        multimodal: main_models.UpdateKnowledgeBaseRequestBodyMultimodal = None,
        name: str = None,
        search_configuration: main_models.UpdateKnowledgeBaseRequestBodySearchConfiguration = None,
    ):
        # The valid configuration with parsed default values. This configuration affects only subsequently uploaded or explicitly reprocessed assets.
        self.chunk_configuration = chunk_configuration
        # The description of the knowledge base.
        self.description = description
        # The multimodal configuration. This configuration can be modified only in custom mode (CUSTOM). Use multimodal.text.chunkConfiguration to set text chunking rules, multimodal.image.chunkStrategy to set the image chunking strategy, and multimodal.video.chunkStrategy and multimodal.video.segmentSeconds to set the video chunking strategy and segment duration.
        self.multimodal = multimodal
        # The updated name of the knowledge base.
        self.name = name
        # Updates the default search configuration at the knowledge base level, which takes effect immediately for subsequent search requests. If omitted, the configuration is not modified.
        self.search_configuration = search_configuration

    def validate(self):
        if self.chunk_configuration:
            self.chunk_configuration.validate()
        if self.multimodal:
            self.multimodal.validate()
        if self.search_configuration:
            self.search_configuration.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.chunk_configuration is not None:
            result['chunkConfiguration'] = self.chunk_configuration.to_map()

        if self.description is not None:
            result['description'] = self.description

        if self.multimodal is not None:
            result['multimodal'] = self.multimodal.to_map()

        if self.name is not None:
            result['name'] = self.name

        if self.search_configuration is not None:
            result['searchConfiguration'] = self.search_configuration.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('chunkConfiguration') is not None:
            temp_model = main_models.UpdateKnowledgeBaseRequestBodyChunkConfiguration()
            self.chunk_configuration = temp_model.from_map(m.get('chunkConfiguration'))

        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('multimodal') is not None:
            temp_model = main_models.UpdateKnowledgeBaseRequestBodyMultimodal()
            self.multimodal = temp_model.from_map(m.get('multimodal'))

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('searchConfiguration') is not None:
            temp_model = main_models.UpdateKnowledgeBaseRequestBodySearchConfiguration()
            self.search_configuration = temp_model.from_map(m.get('searchConfiguration'))

        return self

class UpdateKnowledgeBaseRequestBodySearchConfiguration(DaraModel):
    def __init__(
        self,
        mode: str = None,
        rank_algorithm: str = None,
        rerank_enabled: bool = None,
        rerank_model: str = None,
        rrf_k: int = None,
        top_k: int = None,
        vector_weight: float = None,
    ):
        # The retrieve mode. KEYWORD indicates keyword retrieve, VECTOR indicates vector retrieve, and HYBRID indicates hybrid retrieve. The request parameter takes precedence over the knowledge base configuration. If neither is configured, HYBRID is used.
        self.mode = mode
        # The fusion algorithm. RRF indicates reciprocal rank fusion, and WEIGHTED indicates weighted normalization fusion. This parameter takes effect only when the search mode is HYBRID. The default value is RRF.
        self.rank_algorithm = rank_algorithm
        # Specifies whether reranking is enabled by default. This parameter applies to all three search modes. If explicitly specified in the request, the request parameter overrides this configuration. If neither is configured, the default value is false.
        self.rerank_enabled = rerank_enabled
        # The reranking model. Supported models include qwen3-rerank, qwen3.7-text-rerank, gte-rerank-v2, and qwen3-vl-rerank. The request parameter takes precedence over this configuration. If neither is configured, qwen3-rerank is used.
        self.rerank_model = rerank_model
        # The k parameter for RRF. The default value is 60. The value must be greater than 0.
        self.rrf_k = rrf_k
        # The default number of results to return. A maximum of 100 results can be returned. The request parameter takes precedence over the knowledge base configuration. If neither is configured, 10 is used. The actual number of returned results may be less than this value after filtering by permissions and published versions.
        self.top_k = top_k
        # The vector path weight for WEIGHTED. The default value is 0.7. The keyword path weight is 1 minus this value.
        self.vector_weight = vector_weight

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.mode is not None:
            result['mode'] = self.mode

        if self.rank_algorithm is not None:
            result['rankAlgorithm'] = self.rank_algorithm

        if self.rerank_enabled is not None:
            result['rerankEnabled'] = self.rerank_enabled

        if self.rerank_model is not None:
            result['rerankModel'] = self.rerank_model

        if self.rrf_k is not None:
            result['rrfK'] = self.rrf_k

        if self.top_k is not None:
            result['topK'] = self.top_k

        if self.vector_weight is not None:
            result['vectorWeight'] = self.vector_weight

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('mode') is not None:
            self.mode = m.get('mode')

        if m.get('rankAlgorithm') is not None:
            self.rank_algorithm = m.get('rankAlgorithm')

        if m.get('rerankEnabled') is not None:
            self.rerank_enabled = m.get('rerankEnabled')

        if m.get('rerankModel') is not None:
            self.rerank_model = m.get('rerankModel')

        if m.get('rrfK') is not None:
            self.rrf_k = m.get('rrfK')

        if m.get('topK') is not None:
            self.top_k = m.get('topK')

        if m.get('vectorWeight') is not None:
            self.vector_weight = m.get('vectorWeight')

        return self

class UpdateKnowledgeBaseRequestBodyMultimodal(DaraModel):
    def __init__(
        self,
        image: main_models.UpdateKnowledgeBaseRequestBodyMultimodalImage = None,
        text: main_models.UpdateKnowledgeBaseRequestBodyMultimodalText = None,
        video: main_models.UpdateKnowledgeBaseRequestBodyMultimodalVideo = None,
    ):
        # Modifies the chunking strategy for embedded and standalone images in documents.
        self.image = image
        # Modifies the default text chunking configuration for documents.
        self.text = text
        # The video processing configuration. You can modify the video chunking strategy or segment duration only when the assetTypes parameter of the knowledge base includes VIDEO.
        self.video = video

    def validate(self):
        if self.image:
            self.image.validate()
        if self.text:
            self.text.validate()
        if self.video:
            self.video.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.image is not None:
            result['image'] = self.image.to_map()

        if self.text is not None:
            result['text'] = self.text.to_map()

        if self.video is not None:
            result['video'] = self.video.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('image') is not None:
            temp_model = main_models.UpdateKnowledgeBaseRequestBodyMultimodalImage()
            self.image = temp_model.from_map(m.get('image'))

        if m.get('text') is not None:
            temp_model = main_models.UpdateKnowledgeBaseRequestBodyMultimodalText()
            self.text = temp_model.from_map(m.get('text'))

        if m.get('video') is not None:
            temp_model = main_models.UpdateKnowledgeBaseRequestBodyMultimodalVideo()
            self.video = temp_model.from_map(m.get('video'))

        return self

class UpdateKnowledgeBaseRequestBodyMultimodalVideo(DaraModel):
    def __init__(
        self,
        chunk_strategy: str = None,
        segment_seconds: int = None,
    ):
        # The video chunking strategy. Valid values: AUTO (chunks videos automatically based on content) and FIXED_DURATION (chunks videos based on a fixed duration). If omitted, the current chunking strategy is retained.
        self.chunk_strategy = chunk_strategy
        # The duration of each video segment, in seconds. Valid values: integers from 1 to 600. This parameter is required when the strategy is switched to FIXED_DURATION. If the current strategy is already FIXED_DURATION, you can modify this parameter independently. Do not specify this parameter when the strategy is set to AUTO.
        self.segment_seconds = segment_seconds

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.chunk_strategy is not None:
            result['chunkStrategy'] = self.chunk_strategy

        if self.segment_seconds is not None:
            result['segmentSeconds'] = self.segment_seconds

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('chunkStrategy') is not None:
            self.chunk_strategy = m.get('chunkStrategy')

        if m.get('segmentSeconds') is not None:
            self.segment_seconds = m.get('segmentSeconds')

        return self

class UpdateKnowledgeBaseRequestBodyMultimodalText(DaraModel):
    def __init__(
        self,
        chunk_configuration: main_models.UpdateKnowledgeBaseRequestBodyMultimodalTextChunkConfiguration = None,
    ):
        # The default chunking configuration for documents. This configuration can be modified only in custom mode.
        self.chunk_configuration = chunk_configuration

    def validate(self):
        if self.chunk_configuration:
            self.chunk_configuration.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.chunk_configuration is not None:
            result['chunkConfiguration'] = self.chunk_configuration.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('chunkConfiguration') is not None:
            temp_model = main_models.UpdateKnowledgeBaseRequestBodyMultimodalTextChunkConfiguration()
            self.chunk_configuration = temp_model.from_map(m.get('chunkConfiguration'))

        return self

class UpdateKnowledgeBaseRequestBodyMultimodalTextChunkConfiguration(DaraModel):
    def __init__(
        self,
        heading_level: int = None,
        max_chunk_size: int = None,
        overlap_size: int = None,
        preprocess_rules: main_models.UpdateKnowledgeBaseRequestBodyMultimodalTextChunkConfigurationPreprocessRules = None,
        separator: str = None,
        strategy: str = None,
    ):
        # The heading level used as chunk boundaries. This parameter takes effect only when the strategy is set to BY_HEADING. Valid values: 1 to 6. Headings with a level less than or equal to this value are used as chunk boundaries.
        self.heading_level = heading_level
        # The maximum number of characters in a chunk. Valid values: 1 to 6000. Default value: 512.
        self.max_chunk_size = max_chunk_size
        # The number of overlapping characters between adjacent chunks. This parameter takes effect only when the strategy is set to BY_LENGTH. Valid values: 0 to a value less than maxChunkSize. Default value: 0.
        self.overlap_size = overlap_size
        # The text preprocessing rules applied before chunking.
        self.preprocess_rules = preprocess_rules
        # The separator. This parameter is required and cannot be empty when the strategy is set to BY_SEPARATOR. The system matches the separator as a literal string without using regular expressions. This parameter is ignored for other strategies.
        self.separator = separator
        # The chunking strategy. If omitted, the default value is AUTO, which chunks text automatically based on content. BY_SEPARATOR chunks text based on separators.
        self.strategy = strategy

    def validate(self):
        if self.preprocess_rules:
            self.preprocess_rules.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.heading_level is not None:
            result['headingLevel'] = self.heading_level

        if self.max_chunk_size is not None:
            result['maxChunkSize'] = self.max_chunk_size

        if self.overlap_size is not None:
            result['overlapSize'] = self.overlap_size

        if self.preprocess_rules is not None:
            result['preprocessRules'] = self.preprocess_rules.to_map()

        if self.separator is not None:
            result['separator'] = self.separator

        if self.strategy is not None:
            result['strategy'] = self.strategy

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('headingLevel') is not None:
            self.heading_level = m.get('headingLevel')

        if m.get('maxChunkSize') is not None:
            self.max_chunk_size = m.get('maxChunkSize')

        if m.get('overlapSize') is not None:
            self.overlap_size = m.get('overlapSize')

        if m.get('preprocessRules') is not None:
            temp_model = main_models.UpdateKnowledgeBaseRequestBodyMultimodalTextChunkConfigurationPreprocessRules()
            self.preprocess_rules = temp_model.from_map(m.get('preprocessRules'))

        if m.get('separator') is not None:
            self.separator = m.get('separator')

        if m.get('strategy') is not None:
            self.strategy = m.get('strategy')

        return self

class UpdateKnowledgeBaseRequestBodyMultimodalTextChunkConfigurationPreprocessRules(DaraModel):
    def __init__(
        self,
        remove_urls_and_emails: bool = None,
        replace_consecutive_whitespace: bool = None,
    ):
        # Specifies whether to remove URLs and email addresses during parsing.
        self.remove_urls_and_emails = remove_urls_and_emails
        # Specifies whether to replace consecutive spaces, line breaks, and tabs with a single space.
        self.replace_consecutive_whitespace = replace_consecutive_whitespace

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.remove_urls_and_emails is not None:
            result['removeUrlsAndEmails'] = self.remove_urls_and_emails

        if self.replace_consecutive_whitespace is not None:
            result['replaceConsecutiveWhitespace'] = self.replace_consecutive_whitespace

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('removeUrlsAndEmails') is not None:
            self.remove_urls_and_emails = m.get('removeUrlsAndEmails')

        if m.get('replaceConsecutiveWhitespace') is not None:
            self.replace_consecutive_whitespace = m.get('replaceConsecutiveWhitespace')

        return self

class UpdateKnowledgeBaseRequestBodyMultimodalImage(DaraModel):
    def __init__(
        self,
        chunk_strategy: str = None,
    ):
        # The image chunking strategy. Valid values: AUTO (the system automatically chunks images) and SINGLE_IMAGE (each image is processed as a single chunk).
        self.chunk_strategy = chunk_strategy

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.chunk_strategy is not None:
            result['chunkStrategy'] = self.chunk_strategy

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('chunkStrategy') is not None:
            self.chunk_strategy = m.get('chunkStrategy')

        return self

class UpdateKnowledgeBaseRequestBodyChunkConfiguration(DaraModel):
    def __init__(
        self,
        heading_level: int = None,
        max_chunk_size: int = None,
        overlap_size: int = None,
        preprocess_rules: main_models.UpdateKnowledgeBaseRequestBodyChunkConfigurationPreprocessRules = None,
        separator: str = None,
        strategy: str = None,
    ):
        # The heading level used as chunk boundaries. This parameter is required when the strategy is set to BY_HEADING. Valid values: 1 to 6. Headings with a level less than or equal to this value are used as boundaries. Deeper headings are retained in the body text. Overlong sections fall back to paragraph or sentence chunking. Documents without headings fall back to intelligent chunking. This parameter is ignored for other strategies and is validated by the backend based on the strategy.
        self.heading_level = heading_level
        # The maximum number of characters in a chunk. Valid values: 1 to 6000. The length is measured in characters rather than tokens. If omitted, the server-side default value is used.
        self.max_chunk_size = max_chunk_size
        # The number of overlapping characters between adjacent chunks. This parameter takes effect only when the strategy is set to BY_LENGTH. The unit is characters. Default value: 0. Valid values: 0 to a value less than the effective maxChunkSize, ensuring that the total length after overlapping does not exceed the maximum chunk size. This parameter is ignored for other strategies and is validated by the backend based on the strategy.
        self.overlap_size = overlap_size
        # The text preprocessing rules applied before chunking.
        self.preprocess_rules = preprocess_rules
        # The separator. This parameter is required and cannot be empty when the strategy is set to BY_SEPARATOR. The system matches the separator as a literal string without using regular expressions. This parameter is ignored for other strategies.
        self.separator = separator
        # The saved chunking strategy. AUTO indicates automatic chunking, and BY_SEPARATOR indicates chunking by separator. BY_LENGTH and BY_HEADING are returned only for backward compatibility with historical configurations. Only AUTO and BY_SEPARATOR are accepted when you create or update a configuration in the first phase.
        # 
        # This parameter is required.
        self.strategy = strategy

    def validate(self):
        if self.preprocess_rules:
            self.preprocess_rules.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.heading_level is not None:
            result['headingLevel'] = self.heading_level

        if self.max_chunk_size is not None:
            result['maxChunkSize'] = self.max_chunk_size

        if self.overlap_size is not None:
            result['overlapSize'] = self.overlap_size

        if self.preprocess_rules is not None:
            result['preprocessRules'] = self.preprocess_rules.to_map()

        if self.separator is not None:
            result['separator'] = self.separator

        if self.strategy is not None:
            result['strategy'] = self.strategy

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('headingLevel') is not None:
            self.heading_level = m.get('headingLevel')

        if m.get('maxChunkSize') is not None:
            self.max_chunk_size = m.get('maxChunkSize')

        if m.get('overlapSize') is not None:
            self.overlap_size = m.get('overlapSize')

        if m.get('preprocessRules') is not None:
            temp_model = main_models.UpdateKnowledgeBaseRequestBodyChunkConfigurationPreprocessRules()
            self.preprocess_rules = temp_model.from_map(m.get('preprocessRules'))

        if m.get('separator') is not None:
            self.separator = m.get('separator')

        if m.get('strategy') is not None:
            self.strategy = m.get('strategy')

        return self

class UpdateKnowledgeBaseRequestBodyChunkConfigurationPreprocessRules(DaraModel):
    def __init__(
        self,
        remove_urls_and_emails: bool = None,
        replace_consecutive_whitespace: bool = None,
    ):
        # Specifies whether to remove URLs and email addresses during parsing.
        self.remove_urls_and_emails = remove_urls_and_emails
        # Specifies whether to replace consecutive spaces, line breaks, and tabs with a single space.
        self.replace_consecutive_whitespace = replace_consecutive_whitespace

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.remove_urls_and_emails is not None:
            result['removeUrlsAndEmails'] = self.remove_urls_and_emails

        if self.replace_consecutive_whitespace is not None:
            result['replaceConsecutiveWhitespace'] = self.replace_consecutive_whitespace

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('removeUrlsAndEmails') is not None:
            self.remove_urls_and_emails = m.get('removeUrlsAndEmails')

        if m.get('replaceConsecutiveWhitespace') is not None:
            self.replace_consecutive_whitespace = m.get('replaceConsecutiveWhitespace')

        return self

