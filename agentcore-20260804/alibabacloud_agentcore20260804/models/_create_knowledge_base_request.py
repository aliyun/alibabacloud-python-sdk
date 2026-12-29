# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_agentcore20260804 import models as main_models
from darabonba.model import DaraModel

class CreateKnowledgeBaseRequest(DaraModel):
    def __init__(
        self,
        body: main_models.CreateKnowledgeBaseRequestBody = None,
        client_token: str = None,
    ):
        # The request parameters for creating a knowledge base.
        # 
        # This parameter is required.
        self.body = body
        # The optional idempotency token for the creation request. If provided, it must be a non-blank string with a maximum length of 128 characters. Within the same workspace, the same token and identical request return the original result, while a different request returns IdempotencyConflict. If not provided, each call is processed as a new request, and idempotency across request retries is not guaranteed. Creation with the same name is still subject to the name uniqueness constraint.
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
            temp_model = main_models.CreateKnowledgeBaseRequestBody()
            self.body = temp_model.from_map(m.get('body'))

        if m.get('clientToken') is not None:
            self.client_token = m.get('clientToken')

        return self

class CreateKnowledgeBaseRequestBody(DaraModel):
    def __init__(
        self,
        chunk_configuration: main_models.CreateKnowledgeBaseRequestBodyChunkConfiguration = None,
        configuration_mode: str = None,
        description: str = None,
        embedding_dimension: int = None,
        embedding_model: str = None,
        encryption: main_models.CreateKnowledgeBaseRequestBodyEncryption = None,
        metadata_schema: List[main_models.CreateKnowledgeBaseRequestBodyMetadataSchema] = None,
        multimodal: main_models.CreateKnowledgeBaseRequestBodyMultimodal = None,
        name: str = None,
        search_configuration: main_models.CreateKnowledgeBaseRequestBodySearchConfiguration = None,
    ):
        # The valid configuration with parsed default values. This configuration affects only subsequently newly uploaded or explicitly reprocessed assets.
        self.chunk_configuration = chunk_configuration
        # Specifies the configuration mode of the knowledge base. Valid values:
        # - AUTO: The system selects the model, dimensions, chunking, and retrieval strategies. You can specify the multimodal switch, upload type, metadata, and number of returned results.
        # - CUSTOM: You can configure each parameter individually.
        # If omitted, CUSTOM is used. The mode cannot be changed after creation.
        self.configuration_mode = configuration_mode
        # The description of the knowledge base.
        self.description = description
        # If omitted, the default model dimension of 1024 is used. text-embedding-v3 supports 64, 128, 256, 512, 768, and 1024. text-embedding-v4 supports 64, 128, 256, 512, 768, 1024, 1536, and 2048. qwen3.7-text-embedding supports 256, 512, 768, 1024, 1536, 2048, and 2560. qwen3.7-text-embedding-flash supports 256, 512, 768, and 1024. The dimension cannot be modified after creation.
        self.embedding_dimension = embedding_dimension
        # Only the listed Model Studio Qwen series models are supported. If omitted, the default value is text-embedding-v4. The model cannot be modified after creation. To change the model, you must rebuild the knowledge base.
        self.embedding_model = embedding_model
        # The data encryption configuration. When creating a knowledge base, you can choose no encryption, platform-managed encryption, or customer-managed keys. If the encryption parameter is omitted, the default value is NONE, which means KMS encryption is not enabled for the knowledge base. The customer-managed key must belong to the same account and region as the workspace.
        self.encryption = encryption
        # Declares the metadata fields that can be used by assets. The fields cannot be modified after creation. If omitted, user metadata is not used.
        self.metadata_schema = metadata_schema
        # The multimodal configuration. If multimodal is omitted or enabled is set to false, only document uploads and text queries are supported, and images in documents are ignored. Images, audio, and video can be configured only when enabled is explicitly set to true. When enabled, images in documents are extracted by default, and you can upload documents, images, audio, and video. If assetTypes is omitted or an empty array is passed, all four types are supported. TEXT, IMAGE, AUDIO, and VIDEO queries are not restricted by assetTypes. In intelligent mode, only enabled and assetTypes can be set. In custom mode, you can configure each content type separately by using text, image, audio, and video. The switch, upload types, embedding model, and dimensions cannot be modified after creation.
        self.multimodal = multimodal
        # The name of the knowledge base within the workspace.
        # 
        # This parameter is required.
        self.name = name
        # The default search configuration at the knowledge base level. It takes effect when the corresponding parameters are not specified in the search request and can be modified by calling UpdateKnowledgeBase.
        self.search_configuration = search_configuration

    def validate(self):
        if self.chunk_configuration:
            self.chunk_configuration.validate()
        if self.encryption:
            self.encryption.validate()
        if self.metadata_schema:
            for v1 in self.metadata_schema:
                 if v1:
                    v1.validate()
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

        if self.configuration_mode is not None:
            result['configurationMode'] = self.configuration_mode

        if self.description is not None:
            result['description'] = self.description

        if self.embedding_dimension is not None:
            result['embeddingDimension'] = self.embedding_dimension

        if self.embedding_model is not None:
            result['embeddingModel'] = self.embedding_model

        if self.encryption is not None:
            result['encryption'] = self.encryption.to_map()

        result['metadataSchema'] = []
        if self.metadata_schema is not None:
            for k1 in self.metadata_schema:
                result['metadataSchema'].append(k1.to_map() if k1 else None)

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
            temp_model = main_models.CreateKnowledgeBaseRequestBodyChunkConfiguration()
            self.chunk_configuration = temp_model.from_map(m.get('chunkConfiguration'))

        if m.get('configurationMode') is not None:
            self.configuration_mode = m.get('configurationMode')

        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('embeddingDimension') is not None:
            self.embedding_dimension = m.get('embeddingDimension')

        if m.get('embeddingModel') is not None:
            self.embedding_model = m.get('embeddingModel')

        if m.get('encryption') is not None:
            temp_model = main_models.CreateKnowledgeBaseRequestBodyEncryption()
            self.encryption = temp_model.from_map(m.get('encryption'))

        self.metadata_schema = []
        if m.get('metadataSchema') is not None:
            for k1 in m.get('metadataSchema'):
                temp_model = main_models.CreateKnowledgeBaseRequestBodyMetadataSchema()
                self.metadata_schema.append(temp_model.from_map(k1))

        if m.get('multimodal') is not None:
            temp_model = main_models.CreateKnowledgeBaseRequestBodyMultimodal()
            self.multimodal = temp_model.from_map(m.get('multimodal'))

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('searchConfiguration') is not None:
            temp_model = main_models.CreateKnowledgeBaseRequestBodySearchConfiguration()
            self.search_configuration = temp_model.from_map(m.get('searchConfiguration'))

        return self

class CreateKnowledgeBaseRequestBodySearchConfiguration(DaraModel):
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
        # The search mode. KEYWORD indicates keyword retrieval, VECTOR indicates vector retrieval, and HYBRID indicates hybrid retrieval. The value specified in the request takes precedence over the knowledge base configuration. If neither is specified, HYBRID is used.
        self.mode = mode
        # The rank fusion algorithm. RRF indicates reciprocal rank fusion, and WEIGHTED indicates weighted normalized fusion. This parameter takes effect only when the search mode is HYBRID. The default value is RRF.
        self.rank_algorithm = rank_algorithm
        # Specifies whether to enable reranking by default. This parameter applies to all three search modes. The value explicitly specified in the request overrides this configuration. If neither is specified, the default value is false.
        self.rerank_enabled = rerank_enabled
        # The reranking model. Supported models include qwen3-rerank, qwen3.7-text-rerank, gte-rerank-v2, and qwen3-vl-rerank. The value specified in the request takes precedence over this configuration. If neither is specified, qwen3-rerank is used.
        self.rerank_model = rerank_model
        # The k parameter for RRF. The default value is 60. The value must be greater than 0.
        self.rrf_k = rrf_k
        # The default number of results to return. A maximum of 100 results can be returned. The value specified in the request takes precedence over the knowledge base configuration. If neither is specified, 10 is used. The actual number of returned results may be less than this value after permission and published version filtering.
        self.top_k = top_k
        # The vector weight for the WEIGHTED algorithm. The default value is 0.7. The keyword weight is 1 minus this value.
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

class CreateKnowledgeBaseRequestBodyMultimodal(DaraModel):
    def __init__(
        self,
        asset_types: List[str] = None,
        audio: main_models.CreateKnowledgeBaseRequestBodyMultimodalAudio = None,
        enabled: bool = None,
        image: main_models.CreateKnowledgeBaseRequestBodyMultimodalImage = None,
        text: main_models.CreateKnowledgeBaseRequestBodyMultimodalText = None,
        video: main_models.CreateKnowledgeBaseRequestBodyMultimodalVideo = None,
    ):
        # The allowed file types for upload. When multimodal is disabled, only DOCUMENT is allowed. When multimodal is enabled and this parameter is omitted or an empty array is passed, all four types (DOCUMENT, IMAGE, AUDIO, and VIDEO) are supported by default. If a non-empty array is passed, only the listed types can be uploaded, and duplicates are not allowed. Pass ["DOCUMENT"] to allow only documents, or ["IMAGE"] to allow only standalone images. When multimodal is enabled and document uploads are allowed, omitting IMAGE does not affect the extraction and retrieval of embedded images in documents. This setting does not restrict query inputs. The response returns the actual allowed upload types.
        self.asset_types = asset_types
        # The audio processing configuration. Settings can be configured only when AUDIO uploads are allowed. After audio transcription, the text embedding model is used. Omit the audio parameter to use the default configurations.
        self.audio = audio
        # Specifies whether multimodal is enabled. Default value: false. If set to false, only the document body is parsed, and images in the document are not extracted separately. If set to true, the processing and retrieval of document illustrations and standalone media are supported. This parameter cannot be modified after creation.
        self.enabled = enabled
        # The image processing configuration. This configuration applies to both embedded images in documents and standalone images. Omit the image parameter to use the default configurations.
        self.image = image
        # The text embedding model, dimensions, and chunking configuration in custom mode. This parameter can be omitted during creation. This field is not returned in intelligent mode.
        self.text = text
        # The video processing configuration. Settings can be configured only when VIDEO uploads are allowed. Omit the video parameter to use the default configurations.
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
        if self.asset_types is not None:
            result['assetTypes'] = self.asset_types

        if self.audio is not None:
            result['audio'] = self.audio.to_map()

        if self.enabled is not None:
            result['enabled'] = self.enabled

        if self.image is not None:
            result['image'] = self.image.to_map()

        if self.text is not None:
            result['text'] = self.text.to_map()

        if self.video is not None:
            result['video'] = self.video.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('assetTypes') is not None:
            self.asset_types = m.get('assetTypes')

        if m.get('audio') is not None:
            temp_model = main_models.CreateKnowledgeBaseRequestBodyMultimodalAudio()
            self.audio = temp_model.from_map(m.get('audio'))

        if m.get('enabled') is not None:
            self.enabled = m.get('enabled')

        if m.get('image') is not None:
            temp_model = main_models.CreateKnowledgeBaseRequestBodyMultimodalImage()
            self.image = temp_model.from_map(m.get('image'))

        if m.get('text') is not None:
            temp_model = main_models.CreateKnowledgeBaseRequestBodyMultimodalText()
            self.text = temp_model.from_map(m.get('text'))

        if m.get('video') is not None:
            temp_model = main_models.CreateKnowledgeBaseRequestBodyMultimodalVideo()
            self.video = temp_model.from_map(m.get('video'))

        return self

class CreateKnowledgeBaseRequestBodyMultimodalVideo(DaraModel):
    def __init__(
        self,
        chunk_strategy: str = None,
        embedding_dimension: int = None,
        embedding_model: str = None,
        segment_seconds: int = None,
    ):
        # The video slicing strategy. Default value: AUTO, which slices video content automatically. When explicitly set to FIXED_DURATION, the video is sliced by fixed duration, and the last slice retains the remaining duration.
        self.chunk_strategy = chunk_strategy
        # The image embedding dimension. If omitted, the value is selected by the system. Current default value: 1024. qwen3-vl-embedding supports 256, 512, 768, 1024, 1536, 2048, and 2560. qwen2.5-vl-embedding supports 512, 768, 1024, and 2048. tongyi-embedding-vision-plus supports 64, 128, 256, 512, 1024, and 1152.
        self.embedding_dimension = embedding_dimension
        # The embedding model used for video slice frames. If omitted, the model is selected based on the region of the knowledge base. Select a model available in the current region.
        self.embedding_model = embedding_model
        # The duration of each video slice in seconds. This parameter is required only when chunkStrategy is set to FIXED_DURATION. Valid values: integers from 1 to 600. Do not pass this parameter when automatic slicing is used.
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

        if self.embedding_dimension is not None:
            result['embeddingDimension'] = self.embedding_dimension

        if self.embedding_model is not None:
            result['embeddingModel'] = self.embedding_model

        if self.segment_seconds is not None:
            result['segmentSeconds'] = self.segment_seconds

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('chunkStrategy') is not None:
            self.chunk_strategy = m.get('chunkStrategy')

        if m.get('embeddingDimension') is not None:
            self.embedding_dimension = m.get('embeddingDimension')

        if m.get('embeddingModel') is not None:
            self.embedding_model = m.get('embeddingModel')

        if m.get('segmentSeconds') is not None:
            self.segment_seconds = m.get('segmentSeconds')

        return self

class CreateKnowledgeBaseRequestBodyMultimodalText(DaraModel):
    def __init__(
        self,
        chunk_configuration: main_models.CreateKnowledgeBaseRequestBodyMultimodalTextChunkConfiguration = None,
        embedding_dimension: int = None,
        embedding_model: str = None,
    ):
        # The text chunking configuration. By default, automatic chunking is used. Modifications apply to newly uploaded or reprocessed documents.
        self.chunk_configuration = chunk_configuration
        # The text embedding dimension. Default value: 1024. text-embedding-v3 supports 64, 128, 256, 512, 768, and 1024. text-embedding-v4 supports 64, 128, 256, 512, 768, 1024, 1536, and 2048. qwen3.7-text-embedding supports 256, 512, 768, 1024, 1536, 2048, and 2560. qwen3.7-text-embedding-flash supports 256, 512, 768, and 1024. This parameter cannot be modified after creation.
        self.embedding_dimension = embedding_dimension
        # The text embedding model. This parameter is optional in custom mode. If omitted, the default value is text-embedding-v4. Omit this parameter in intelligent mode. This parameter cannot be modified after creation.
        self.embedding_model = embedding_model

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

        if self.embedding_dimension is not None:
            result['embeddingDimension'] = self.embedding_dimension

        if self.embedding_model is not None:
            result['embeddingModel'] = self.embedding_model

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('chunkConfiguration') is not None:
            temp_model = main_models.CreateKnowledgeBaseRequestBodyMultimodalTextChunkConfiguration()
            self.chunk_configuration = temp_model.from_map(m.get('chunkConfiguration'))

        if m.get('embeddingDimension') is not None:
            self.embedding_dimension = m.get('embeddingDimension')

        if m.get('embeddingModel') is not None:
            self.embedding_model = m.get('embeddingModel')

        return self

class CreateKnowledgeBaseRequestBodyMultimodalTextChunkConfiguration(DaraModel):
    def __init__(
        self,
        heading_level: int = None,
        max_chunk_size: int = None,
        overlap_size: int = None,
        preprocess_rules: main_models.CreateKnowledgeBaseRequestBodyMultimodalTextChunkConfigurationPreprocessRules = None,
        separator: str = None,
        strategy: str = None,
    ):
        # The heading level for chunking. This parameter takes effect only when the strategy is BY_HEADING. Valid values: 1 to 6. Headings with a level less than or equal to this value are used as chunk boundaries.
        self.heading_level = heading_level
        # The maximum number of characters per chunk. Valid values: 1 to 6000. Default value: 512.
        self.max_chunk_size = max_chunk_size
        # The number of overlapping characters between adjacent chunks. This parameter takes effect only when the strategy is BY_LENGTH. The value must be greater than or equal to 0 and less than maxChunkSize. Default value: 0.
        self.overlap_size = overlap_size
        # The text preprocessing rules applied before chunking.
        self.preprocess_rules = preprocess_rules
        # The separator. This parameter is required and cannot be empty when the strategy is BY_SEPARATOR. It matches the literal string as a whole without using regular expressions. This parameter is ignored for other strategies.
        self.separator = separator
        # The chunking strategy. If omitted, the default value is AUTO, which chunks content automatically. BY_SEPARATOR indicates chunking by separator.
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
            temp_model = main_models.CreateKnowledgeBaseRequestBodyMultimodalTextChunkConfigurationPreprocessRules()
            self.preprocess_rules = temp_model.from_map(m.get('preprocessRules'))

        if m.get('separator') is not None:
            self.separator = m.get('separator')

        if m.get('strategy') is not None:
            self.strategy = m.get('strategy')

        return self

class CreateKnowledgeBaseRequestBodyMultimodalTextChunkConfigurationPreprocessRules(DaraModel):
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

class CreateKnowledgeBaseRequestBodyMultimodalImage(DaraModel):
    def __init__(
        self,
        chunk_strategy: str = None,
        embedding_dimension: int = None,
        embedding_model: str = None,
    ):
        # The image slicing strategy. AUTO indicates automatic slicing by the system. SINGLE_IMAGE indicates one slice per image. Default value in intelligent mode: AUTO. Default value in custom mode: SINGLE_IMAGE.
        self.chunk_strategy = chunk_strategy
        # The image embedding dimension. If omitted, the value is selected by the system. Current default value: 1024. qwen3-vl-embedding supports 256, 512, 768, 1024, 1536, 2048, and 2560. qwen2.5-vl-embedding supports 512, 768, 1024, and 2048. tongyi-embedding-vision-plus supports 64, 128, 256, 512, 1024, and 1152.
        self.embedding_dimension = embedding_dimension
        # The embedding model shared by embedded images in documents and standalone images. If omitted, the model is selected based on the region of the knowledge base. Select a model available in the current region.
        self.embedding_model = embedding_model

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.chunk_strategy is not None:
            result['chunkStrategy'] = self.chunk_strategy

        if self.embedding_dimension is not None:
            result['embeddingDimension'] = self.embedding_dimension

        if self.embedding_model is not None:
            result['embeddingModel'] = self.embedding_model

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('chunkStrategy') is not None:
            self.chunk_strategy = m.get('chunkStrategy')

        if m.get('embeddingDimension') is not None:
            self.embedding_dimension = m.get('embeddingDimension')

        if m.get('embeddingModel') is not None:
            self.embedding_model = m.get('embeddingModel')

        return self

class CreateKnowledgeBaseRequestBodyMultimodalAudio(DaraModel):
    def __init__(
        self,
        chunk_strategy: str = None,
        segment_seconds: int = None,
    ):
        # The audio slicing strategy. AUTO indicates automatic slicing based on speech content. FIXED_DURATION indicates slicing by fixed duration. Default value: AUTO.
        self.chunk_strategy = chunk_strategy
        # The duration of each audio slice in seconds. Valid values: integers from 1 to 600. This parameter is required only when chunkStrategy is set to FIXED_DURATION. Do not pass this parameter when automatic slicing is used.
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

class CreateKnowledgeBaseRequestBodyMetadataSchema(DaraModel):
    def __init__(
        self,
        name: str = None,
        type: str = None,
        value: str = None,
        value_mode: str = None,
    ):
        # The name of the metadata field for the knowledge base within the workspace. It must be unique within the same schema and cannot occupy system-controlled fields.
        # 
        # This parameter is required.
        self.name = name
        # The type of the field. Valid values: STRING, LONG, DOUBLE, BOOLEAN, or DATETIME. Uploaded and updated string values are parsed by the backend according to this type. Nested objects are not accepted.
        # 
        # This parameter is required.
        self.type = type
        # The fixed value or system variable name. The following variables are retained: DOCUMENT_NAME, FILE_TYPE, FILE_SIZE, DOCUMENT_UPLOAD_TIME, SOURCE_TYPE, SOURCE_URI, and SOURCE_MODIFIED_TIME. DOCUMENT_* refers to the original asset in this operation, and the variable names are retained for EB compatibility.
        self.value = value
        # Specifies the value mode. Valid values:
        # - CONSTANT: Indicates a constant. If the value is not empty, a fixed value is used. If no value is configured, the value is assigned during upload.
        # - SYSTEM_VARIABLE: Indicates that the value is generated by the system and cannot be overwritten by the customer.
        # The mode cannot be modified after the schema is created.
        # 
        # This parameter is required.
        self.value_mode = value_mode

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.name is not None:
            result['name'] = self.name

        if self.type is not None:
            result['type'] = self.type

        if self.value is not None:
            result['value'] = self.value

        if self.value_mode is not None:
            result['valueMode'] = self.value_mode

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('type') is not None:
            self.type = m.get('type')

        if m.get('value') is not None:
            self.value = m.get('value')

        if m.get('valueMode') is not None:
            self.value_mode = m.get('valueMode')

        return self

class CreateKnowledgeBaseRequestBodyEncryption(DaraModel):
    def __init__(
        self,
        kms_instance_ref: str = None,
        kms_key_id: str = None,
        mode: str = None,
    ):
        # The ID of the KMS instance. Provide this parameter only when the KMS instance to which the bound key belongs needs to be explicitly located.
        self.kms_instance_ref = kms_instance_ref
        # Key ID of the customer-managed key. This parameter is required when you select a customer-managed key. The value must be key ID or ARN of an immutable KMS key in the same account and region.
        self.kms_key_id = kms_key_id
        # The encryption pattern. NONE indicates that resource-level KMS encryption is not enabled and the default configurations of the shared OSS bucket are used. PLATFORM_MANAGED indicates platform-managed encryption. CUSTOMER_MANAGED indicates customer-managed keys. You can pass the key parameter only in the CUSTOMER_MANAGED pattern.
        self.mode = mode

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.kms_instance_ref is not None:
            result['kmsInstanceRef'] = self.kms_instance_ref

        if self.kms_key_id is not None:
            result['kmsKeyId'] = self.kms_key_id

        if self.mode is not None:
            result['mode'] = self.mode

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('kmsInstanceRef') is not None:
            self.kms_instance_ref = m.get('kmsInstanceRef')

        if m.get('kmsKeyId') is not None:
            self.kms_key_id = m.get('kmsKeyId')

        if m.get('mode') is not None:
            self.mode = m.get('mode')

        return self

class CreateKnowledgeBaseRequestBodyChunkConfiguration(DaraModel):
    def __init__(
        self,
        heading_level: int = None,
        max_chunk_size: int = None,
        overlap_size: int = None,
        preprocess_rules: main_models.CreateKnowledgeBaseRequestBodyChunkConfigurationPreprocessRules = None,
        separator: str = None,
        strategy: str = None,
    ):
        # The heading level. This parameter is required when the strategy is BY_HEADING. Valid values: 1 to 6. Headings with a level less than or equal to this value are used as boundaries. Deeper headings are retained in the body text. Overlong sections fall back to paragraph or sentence chunking. Documents without headings fall back to intelligent chunking. This parameter is ignored for other strategies and is validated by the backend based on the strategy.
        self.heading_level = heading_level
        # The maximum chunk size. Valid values: 1 to 6000 characters. This parameter uses the character length metric of EB, not the token count. If omitted, the server-side default value is used.
        self.max_chunk_size = max_chunk_size
        # The overlap size in characters. This parameter takes effect only when the strategy is BY_LENGTH. Default value: 0. The valid value must be greater than or equal to 0 and less than the valid maxChunkSize, ensuring that the chunk size does not exceed the maximum limit after overlapping. This parameter is ignored for other strategies and is validated by the backend based on the strategy.
        self.overlap_size = overlap_size
        # The text preprocessing rules applied before chunking.
        self.preprocess_rules = preprocess_rules
        # The separator. This parameter is required and cannot be empty when the strategy is BY_SEPARATOR. It matches the literal string as a whole without using regular expressions. This parameter is ignored for other strategies.
        self.separator = separator
        # The saved chunking strategy. AUTO indicates automatic chunking, and BY_SEPARATOR indicates chunking by separator. BY_LENGTH and BY_HEADING are returned only for backward compatibility with historical configurations. Only AUTO and BY_SEPARATOR are accepted when creating or updating configurations in the current phase.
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
            temp_model = main_models.CreateKnowledgeBaseRequestBodyChunkConfigurationPreprocessRules()
            self.preprocess_rules = temp_model.from_map(m.get('preprocessRules'))

        if m.get('separator') is not None:
            self.separator = m.get('separator')

        if m.get('strategy') is not None:
            self.strategy = m.get('strategy')

        return self

class CreateKnowledgeBaseRequestBodyChunkConfigurationPreprocessRules(DaraModel):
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

