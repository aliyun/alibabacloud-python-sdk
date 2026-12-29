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
        # Provide at least one field to be updated. Fields that are not provided remain unchanged. You can pass an empty string to the description field to clear the description, or omit it to keep the description unchanged.
        # 
        # This parameter is required.
        self.body = body
        # Optional. For the same knowledge base, a retry with the same clientToken and identical update content returns the accepted result without performing the modification again. If the content is different, an IdempotencyConflict error is returned.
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
        # The valid configuration with parsed default values. This configuration affects only subsequently newly uploaded or explicitly reprocessed assets.
        self.chunk_configuration = chunk_configuration
        # The description of the knowledge base.
        self.description = description
        # Can be modified only in custom mode (CUSTOM). Use multimodal.text.chunkConfiguration to set text chunking rules, multimodal.image.chunkStrategy to set the image chunking strategy, and the chunkStrategy and segmentSeconds parameters under multimodal.audio or multimodal.video to set the audio or video chunking strategy and duration.
        self.multimodal = multimodal
        # The updated name of the knowledge base.
        self.name = name
        # Updates the default search configuration at the knowledge base level, which takes effect immediately for subsequent search requests. If omitted, the configuration remains unchanged.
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
        # KEYWORD indicates keyword retrieval, VECTOR indicates vector retrieval, and HYBRID indicates hybrid retrieval. The request parameter takes precedence over the knowledge base configuration. If neither is configured, HYBRID is used.
        self.mode = mode
        # The fusion algorithm. RRF indicates reciprocal rank fusion, and WEIGHTED indicates weighted normalization fusion. This parameter takes effect only in HYBRID mode. The default value is RRF.
        self.rank_algorithm = rank_algorithm
        # Specifies whether reranking is enabled by default. This applies to all three search modes. An explicit value in the request overrides this configuration. If neither is configured, the default value is false.
        self.rerank_enabled = rerank_enabled
        # The reranking model. Supported models include qwen3-rerank, qwen3.7-text-rerank, gte-rerank-v2, and qwen3-vl-rerank. The request parameter takes precedence over this configuration. If neither is configured, qwen3-rerank is used.
        self.rerank_model = rerank_model
        # The k parameter for RRF. The default value is 60. The value must be greater than 0.
        self.rrf_k = rrf_k
        # The maximum number of results to return is 100. The request parameter takes precedence over the knowledge base configuration. If neither is configured, 10 is used. The actual number of results may be less than this value after filtering by permissions and published versions.
        self.top_k = top_k
        # The vector path weight for WEIGHTED fusion. The default value is 0.7. The keyword path weight is 1 minus this value.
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
        audio: main_models.UpdateKnowledgeBaseRequestBodyMultimodalAudio = None,
        image: main_models.UpdateKnowledgeBaseRequestBodyMultimodalImage = None,
        text: main_models.UpdateKnowledgeBaseRequestBodyMultimodalText = None,
        video: main_models.UpdateKnowledgeBaseRequestBodyMultimodalVideo = None,
    ):
        # The audio chunking strategy or duration can be modified only when the assetTypes of the knowledge base includes AUDIO.
        self.audio = audio
        # Modifies the chunking strategy for inline and standalone images in documents.
        self.image = image
        # Modifies the default text chunking configuration for documents.
        self.text = text
        # The video chunking strategy or duration can be modified only when the assetTypes of the knowledge base includes VIDEO.
        self.video = video

    def validate(self):
        if self.audio:
            self.audio.validate()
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
        if self.audio is not None:
            result['audio'] = self.audio.to_map()

        if self.image is not None:
            result['image'] = self.image.to_map()

        if self.text is not None:
            result['text'] = self.text.to_map()

        if self.video is not None:
            result['video'] = self.video.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('audio') is not None:
            temp_model = main_models.UpdateKnowledgeBaseRequestBodyMultimodalAudio()
            self.audio = temp_model.from_map(m.get('audio'))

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
        # AUTO chunks video automatically based on video content. FIXED_DURATION chunks video by a fixed duration. If omitted, the current chunking strategy is retained.
        self.chunk_strategy = chunk_strategy
        # The duration of each audio chunk, in seconds. Valid values: integers from 1 to 600. This parameter must be specified when switching to FIXED_DURATION. If the current strategy is already FIXED_DURATION, this parameter can be modified independently. This parameter cannot be specified when AUTO is used.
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
        # The default chunking configuration for documents. Can be modified only in custom mode.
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
        # Takes effect only when the strategy is BY_HEADING. The heading level ranges from 1 to 6. Headings with a level number less than or equal to this value are used as chunk boundaries.
        self.heading_level = heading_level
        # The maximum number of characters per chunk. Valid values: 1 to 6000. Default value: 512.
        self.max_chunk_size = max_chunk_size
        # Takes effect only when the strategy is BY_LENGTH. The number of overlapping characters between adjacent chunks. Valid values: greater than or equal to 0 and less than maxChunkSize. Default value: 0.
        self.overlap_size = overlap_size
        # The text preprocessing rules applied before chunking.
        self.preprocess_rules = preprocess_rules
        # Required and cannot be empty when the strategy is BY_SEPARATOR. Matches the literal string as a whole without using regular expressions. Ignored for other strategies.
        self.separator = separator
        # Defaults to AUTO if omitted, which chunks content automatically. BY_SEPARATOR indicates chunking by separator.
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
        # AUTO allows the system to chunk images automatically. SINGLE_IMAGE creates one chunk per image.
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

class UpdateKnowledgeBaseRequestBodyMultimodalAudio(DaraModel):
    def __init__(
        self,
        chunk_strategy: str = None,
        segment_seconds: int = None,
    ):
        # AUTO chunks audio automatically based on speech content. FIXED_DURATION chunks audio by a fixed duration. If omitted, the current chunking strategy is retained.
        self.chunk_strategy = chunk_strategy
        # The duration of each audio chunk, in seconds. Valid values: integers from 1 to 600. This parameter must be specified when switching to FIXED_DURATION. If the current strategy is already FIXED_DURATION, this parameter can be modified independently. This parameter cannot be specified when AUTO is used.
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
        # Required when the strategy is BY_HEADING. Valid values: 1 to 6. Headings with a level less than or equal to this value are used as boundaries. Deeper headings are retained in the body text. Overlong sections fall back to paragraph or sentence chunking. Documents without headings fall back to intelligent chunking. Ignored for other strategies and validated by the backend based on the strategy.
        self.heading_level = heading_level
        # The maximum number of characters per chunk, ranging from 1 to 6000. This value follows the character length metric of EB and is not the token count. If omitted, the server-side default value is used.
        self.max_chunk_size = max_chunk_size
        # Takes effect only when the strategy is BY_LENGTH. The unit is characters. Default value: 0. Valid values must be greater than or equal to 0 and less than the valid maxChunkSize, ensuring that the chunk length does not exceed the maximum limit after overlapping. Ignored for other strategies and validated by the backend based on the strategy.
        self.overlap_size = overlap_size
        # The text preprocessing rules applied before chunking.
        self.preprocess_rules = preprocess_rules
        # Required and cannot be empty when the strategy is BY_SEPARATOR. Matches the literal string as a whole without using regular expressions. Ignored for other strategies.
        self.separator = separator
        # Returns the saved chunking strategy. AUTO indicates automatic chunking, and BY_SEPARATOR indicates chunking by separator. BY_LENGTH and BY_HEADING are returned only for backward compatibility with historical configurations. Only AUTO and BY_SEPARATOR are accepted when creating or updating configurations in the first phase.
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

