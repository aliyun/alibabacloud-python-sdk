# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_agentcore20260804 import models as main_models
from darabonba.model import DaraModel

class CreateKnowledgeBaseResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.CreateKnowledgeBaseResponseBodyData = None,
        http_status_code: int = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The stable result code.
        self.code = code
        # The details of the knowledge base that has entered the creation process, including the tenant ownership, status, and lastError. You can call the GetKnowledgeBase or ListKnowledgeBases operation to query the creation result.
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
            temp_model = main_models.CreateKnowledgeBaseResponseBodyData()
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

class CreateKnowledgeBaseResponseBodyData(DaraModel):
    def __init__(
        self,
        asset_tags_enabled: bool = None,
        chunk_configuration: main_models.CreateKnowledgeBaseResponseBodyDataChunkConfiguration = None,
        configuration_mode: str = None,
        created_at: str = None,
        description: str = None,
        embedding_dimension: int = None,
        embedding_model: str = None,
        encryption: main_models.CreateKnowledgeBaseResponseBodyDataEncryption = None,
        knowledge_base_id: str = None,
        last_error: main_models.CreateKnowledgeBaseResponseBodyDataLastError = None,
        metadata_schema: List[main_models.CreateKnowledgeBaseResponseBodyDataMetadataSchema] = None,
        multimodal: main_models.CreateKnowledgeBaseResponseBodyDataMultimodal = None,
        name: str = None,
        region_id: str = None,
        search_configuration: main_models.CreateKnowledgeBaseResponseBodyDataSearchConfiguration = None,
        status: str = None,
        tenant_id: str = None,
        updated_at: str = None,
        workspace_id: str = None,
    ):
        # Specifies whether asset tags can be set and filtered by using the tags parameter of SearchKnowledgeBase.
        self.asset_tags_enabled = asset_tags_enabled
        # The valid configuration with parsed default values. Affects only subsequently newly uploaded or explicitly reprocessed assets.
        self.chunk_configuration = chunk_configuration
        # The configuration mode selected during creation. AUTO indicates intelligent configuration, and CUSTOM indicates custom configuration. This mode cannot be changed after creation.
        self.configuration_mode = configuration_mode
        # The time in ISO 8601 UTC format.
        self.created_at = created_at
        # The description.
        self.description = description
        # The vector dimensions that actually take effect. Default value: 1024. It cannot be modified after creation.
        self.embedding_dimension = embedding_dimension
        # The name of the model that actually takes effect. It cannot be modified after creation. Default value: text-embedding-v4.
        self.embedding_model = embedding_model
        # The encryption configuration of the knowledge base. To query the real-time key status, call GetKnowledgeBase.
        self.encryption = encryption
        # The stable knowledge base ID generated by the platform. It is persistently bound to the tenantId and workspaceId. Queries and modifications must verify all three identifiers simultaneously. Access based solely on the ID is not allowed.
        self.knowledge_base_id = knowledge_base_id
        # The masked error summary when a lifecycle operation fails.
        self.last_error = last_error
        # The metadata field definition determined during creation. It cannot be modified after creation and includes constant or system variable configurations.
        self.metadata_schema = metadata_schema
        # In intelligent mode, only the multimodal switch enabled and the actually allowed file types assetTypes are returned. In custom mode, the text configuration is returned through multimodal.text, and the enabled image, audio, and video configurations are also returned. When creating a knowledge base, if any of embeddingModel, embeddingDimension, or chunkConfiguration is passed at the top level, the response also returns these three items at the top level. Updates do not change the return positions.
        self.multimodal = multimodal
        # The display name of the knowledge base.
        self.name = name
        # The region where the knowledge base is located. This is consistent with the workspace to which it belongs and is maintained by the server.
        self.region_id = region_id
        # The effective search configuration with resolved platform default values. This configuration can be overridden by a single search request.
        self.search_configuration = search_configuration
        # You can call the GetKnowledgeBase and ListKnowledgeBases operations to query the creation progress. Creating indicates that the knowledge base is being created. Active indicates that the creation is successful. CreateFailed indicates that the creation failed. The deletion acceptance response may return Deleting, DeleteFailed, or Deleted. After a deletion is accepted, GetKnowledgeBase returns that the resource does not exist, and ListKnowledgeBases no longer displays the resource while the backend continues the cleanup process. For the cause of a creation failure, see lastError.
        self.status = status
        # The read-only tenant ownership. It is resolved by Magic based on the trusted gateway call identity and bound during creation. It is consistent with the tenant of the workspace to which the knowledge base belongs. Client-specified values or modifications are not accepted.
        self.tenant_id = tenant_id
        # The time in ISO 8601 UTC format.
        self.updated_at = updated_at
        # The AgentCore workspace to which the resource belongs.
        self.workspace_id = workspace_id

    def validate(self):
        if self.chunk_configuration:
            self.chunk_configuration.validate()
        if self.encryption:
            self.encryption.validate()
        if self.last_error:
            self.last_error.validate()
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
        if self.asset_tags_enabled is not None:
            result['assetTagsEnabled'] = self.asset_tags_enabled

        if self.chunk_configuration is not None:
            result['chunkConfiguration'] = self.chunk_configuration.to_map()

        if self.configuration_mode is not None:
            result['configurationMode'] = self.configuration_mode

        if self.created_at is not None:
            result['createdAt'] = self.created_at

        if self.description is not None:
            result['description'] = self.description

        if self.embedding_dimension is not None:
            result['embeddingDimension'] = self.embedding_dimension

        if self.embedding_model is not None:
            result['embeddingModel'] = self.embedding_model

        if self.encryption is not None:
            result['encryption'] = self.encryption.to_map()

        if self.knowledge_base_id is not None:
            result['knowledgeBaseId'] = self.knowledge_base_id

        if self.last_error is not None:
            result['lastError'] = self.last_error.to_map()

        result['metadataSchema'] = []
        if self.metadata_schema is not None:
            for k1 in self.metadata_schema:
                result['metadataSchema'].append(k1.to_map() if k1 else None)

        if self.multimodal is not None:
            result['multimodal'] = self.multimodal.to_map()

        if self.name is not None:
            result['name'] = self.name

        if self.region_id is not None:
            result['regionId'] = self.region_id

        if self.search_configuration is not None:
            result['searchConfiguration'] = self.search_configuration.to_map()

        if self.status is not None:
            result['status'] = self.status

        if self.tenant_id is not None:
            result['tenantId'] = self.tenant_id

        if self.updated_at is not None:
            result['updatedAt'] = self.updated_at

        if self.workspace_id is not None:
            result['workspaceId'] = self.workspace_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('assetTagsEnabled') is not None:
            self.asset_tags_enabled = m.get('assetTagsEnabled')

        if m.get('chunkConfiguration') is not None:
            temp_model = main_models.CreateKnowledgeBaseResponseBodyDataChunkConfiguration()
            self.chunk_configuration = temp_model.from_map(m.get('chunkConfiguration'))

        if m.get('configurationMode') is not None:
            self.configuration_mode = m.get('configurationMode')

        if m.get('createdAt') is not None:
            self.created_at = m.get('createdAt')

        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('embeddingDimension') is not None:
            self.embedding_dimension = m.get('embeddingDimension')

        if m.get('embeddingModel') is not None:
            self.embedding_model = m.get('embeddingModel')

        if m.get('encryption') is not None:
            temp_model = main_models.CreateKnowledgeBaseResponseBodyDataEncryption()
            self.encryption = temp_model.from_map(m.get('encryption'))

        if m.get('knowledgeBaseId') is not None:
            self.knowledge_base_id = m.get('knowledgeBaseId')

        if m.get('lastError') is not None:
            temp_model = main_models.CreateKnowledgeBaseResponseBodyDataLastError()
            self.last_error = temp_model.from_map(m.get('lastError'))

        self.metadata_schema = []
        if m.get('metadataSchema') is not None:
            for k1 in m.get('metadataSchema'):
                temp_model = main_models.CreateKnowledgeBaseResponseBodyDataMetadataSchema()
                self.metadata_schema.append(temp_model.from_map(k1))

        if m.get('multimodal') is not None:
            temp_model = main_models.CreateKnowledgeBaseResponseBodyDataMultimodal()
            self.multimodal = temp_model.from_map(m.get('multimodal'))

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('regionId') is not None:
            self.region_id = m.get('regionId')

        if m.get('searchConfiguration') is not None:
            temp_model = main_models.CreateKnowledgeBaseResponseBodyDataSearchConfiguration()
            self.search_configuration = temp_model.from_map(m.get('searchConfiguration'))

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('tenantId') is not None:
            self.tenant_id = m.get('tenantId')

        if m.get('updatedAt') is not None:
            self.updated_at = m.get('updatedAt')

        if m.get('workspaceId') is not None:
            self.workspace_id = m.get('workspaceId')

        return self

class CreateKnowledgeBaseResponseBodyDataSearchConfiguration(DaraModel):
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
        # KEYWORD indicates keyword retrieve, VECTOR indicates AISearch, and HYBRID indicates hybrid retrieve. The request configuration takes precedence over the knowledge base configuration. If neither is configured, HYBRID is used.
        self.mode = mode
        # The rank fusion algorithm. RRF indicates reciprocal rank fusion, and WEIGHTED indicates weighted normalization fusion. This parameter takes effect only when the search mode is HYBRID. The default value is RRF.
        self.rank_algorithm = rank_algorithm
        # Specifies whether reranking is enabled by default. This parameter applies to all three search modes. The value explicitly specified in the request overrides this configuration. If neither is specified, the default value is false.
        self.rerank_enabled = rerank_enabled
        # The reranking model. Supported models include qwen3-rerank, qwen3.7-text-rerank, gte-rerank-v2, and qwen3-vl-rerank. The value specified in the request takes precedence over this configuration. If neither is specified, qwen3-rerank is used.
        self.rerank_model = rerank_model
        # The k parameter for RRF. The default value is 60. The value must be greater than 0.
        self.rrf_k = rrf_k
        # The default number of results to return. A maximum of 100 results can be returned. The value specified in the request takes precedence over the knowledge base configuration. If neither is specified, 10 is used. The actual number of returned results may be less than this value after permission and published version filtering.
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

class CreateKnowledgeBaseResponseBodyDataMultimodal(DaraModel):
    def __init__(
        self,
        asset_types: List[str] = None,
        audio: main_models.CreateKnowledgeBaseResponseBodyDataMultimodalAudio = None,
        enabled: bool = None,
        image: main_models.CreateKnowledgeBaseResponseBodyDataMultimodalImage = None,
        text: main_models.CreateKnowledgeBaseResponseBodyDataMultimodalText = None,
        video: main_models.CreateKnowledgeBaseResponseBodyDataMultimodalVideo = None,
    ):
        # When multimodal is not enabled, only DOCUMENT is allowed. When enabled, if this parameter is omitted or an empty array is passed, all four types (DOCUMENT, IMAGE, AUDIO, and VIDEO) are supported by default. If a non-empty array is passed, only the listed types can be uploaded, and duplicates are not allowed. Pass ["DOCUMENT"] to allow only documents, or ["IMAGE"] to allow only standalone images. When multimodal is enabled and document uploads are allowed, omitting IMAGE does not affect the extraction and retrieval of embedded images in documents. This setting does not restrict query inputs. The response returns the actual allowed upload types.
        self.asset_types = asset_types
        # Settings are available only when AUDIO uploads are allowed. After audio transcription, the text embedding model is used. Omit audio when using the default configurations.
        self.audio = audio
        # Default value: false. Only the document body is parsed, and images in the document are not extracted separately. If set to true, the processing and retrieval of document illustrations and standalone media are supported. This parameter cannot be modified after creation.
        self.enabled = enabled
        # Applies to images embedded in documents and standalone images. Omit image when using the default configurations.
        self.image = image
        # The text embedding model, dimensions, and chunking configuration in custom mode. This parameter can be omitted during creation. This field is not returned in intelligent mode.
        self.text = text
        # Settings can be configured only when VIDEO uploads are allowed. Omit video when using the default configurations.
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
            temp_model = main_models.CreateKnowledgeBaseResponseBodyDataMultimodalAudio()
            self.audio = temp_model.from_map(m.get('audio'))

        if m.get('enabled') is not None:
            self.enabled = m.get('enabled')

        if m.get('image') is not None:
            temp_model = main_models.CreateKnowledgeBaseResponseBodyDataMultimodalImage()
            self.image = temp_model.from_map(m.get('image'))

        if m.get('text') is not None:
            temp_model = main_models.CreateKnowledgeBaseResponseBodyDataMultimodalText()
            self.text = temp_model.from_map(m.get('text'))

        if m.get('video') is not None:
            temp_model = main_models.CreateKnowledgeBaseResponseBodyDataMultimodalVideo()
            self.video = temp_model.from_map(m.get('video'))

        return self

class CreateKnowledgeBaseResponseBodyDataMultimodalVideo(DaraModel):
    def __init__(
        self,
        chunk_strategy: str = None,
        embedding_dimension: int = None,
        embedding_model: str = None,
        segment_seconds: int = None,
    ):
        # Default value: AUTO. Slices video automatically based on video content. When explicitly set to FIXED_DURATION, slices video by fixed duration, and the last segment retains the remaining duration.
        self.chunk_strategy = chunk_strategy
        # If omitted, the value is selected by the system. Current default value: 1024. qwen3-vl-embedding supports 256, 512, 768, 1024, 1536, 2048, and 2560. qwen2.5-vl-embedding supports 512, 768, 1024, and 2048. tongyi-embedding-vision-plus supports 64, 128, 256, 512, 1024, and 1152.
        self.embedding_dimension = embedding_dimension
        # The embedding model used for video slice frames. If omitted, the model is selected based on the region of the knowledge base. Select a model available in the current region.
        self.embedding_model = embedding_model
        # Required only when chunkStrategy is set to FIXED_DURATION. An integer from 1 to 600, in seconds. Do not pass this parameter for automatic slicing.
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

class CreateKnowledgeBaseResponseBodyDataMultimodalText(DaraModel):
    def __init__(
        self,
        chunk_configuration: main_models.CreateKnowledgeBaseResponseBodyDataMultimodalTextChunkConfiguration = None,
        embedding_dimension: int = None,
        embedding_model: str = None,
    ):
        # Automatic chunking is used by default. Modifications apply to newly uploaded or reprocessed documents.
        self.chunk_configuration = chunk_configuration
        # Default value: 1024. text-embedding-v3 supports 64, 128, 256, 512, 768, and 1024. text-embedding-v4 supports 64, 128, 256, 512, 768, 1024, 1536, and 2048. qwen3.7-text-embedding supports 256, 512, 768, 1024, 1536, 2048, and 2560. qwen3.7-text-embedding-flash supports 256, 512, 768, and 1024. This parameter cannot be modified after creation.
        self.embedding_dimension = embedding_dimension
        # Optional in custom mode. Default value: text-embedding-v4. Omit this parameter in intelligent mode. This parameter cannot be modified after creation.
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
            temp_model = main_models.CreateKnowledgeBaseResponseBodyDataMultimodalTextChunkConfiguration()
            self.chunk_configuration = temp_model.from_map(m.get('chunkConfiguration'))

        if m.get('embeddingDimension') is not None:
            self.embedding_dimension = m.get('embeddingDimension')

        if m.get('embeddingModel') is not None:
            self.embedding_model = m.get('embeddingModel')

        return self

class CreateKnowledgeBaseResponseBodyDataMultimodalTextChunkConfiguration(DaraModel):
    def __init__(
        self,
        heading_level: int = None,
        max_chunk_size: int = None,
        overlap_size: int = None,
        preprocess_rules: main_models.CreateKnowledgeBaseResponseBodyDataMultimodalTextChunkConfigurationPreprocessRules = None,
        separator: str = None,
        strategy: str = None,
    ):
        # Takes effect only when BY_HEADING is used. The heading level ranges from 1 to 6. Headings with a level number less than or equal to this value are used as chunk boundaries.
        self.heading_level = heading_level
        # The maximum number of characters per chunk ranges from 1 to 6000. Default value: 512.
        self.max_chunk_size = max_chunk_size
        # Takes effect only when BY_LENGTH is used. The number of overlapping characters between adjacent chunks. Valid values: greater than or equal to 0 and less than maxChunkSize. Default value: 0.
        self.overlap_size = overlap_size
        # The text preprocessing rules before chunking.
        self.preprocess_rules = preprocess_rules
        # Required and non-empty when the strategy is BY_SEPARATOR. Matches the literal string as a whole without using regular expressions. Ignored for other strategies.
        self.separator = separator
        # Default value: AUTO, which chunks text automatically based on content. BY_SEPARATOR chunks text by separator.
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
            temp_model = main_models.CreateKnowledgeBaseResponseBodyDataMultimodalTextChunkConfigurationPreprocessRules()
            self.preprocess_rules = temp_model.from_map(m.get('preprocessRules'))

        if m.get('separator') is not None:
            self.separator = m.get('separator')

        if m.get('strategy') is not None:
            self.strategy = m.get('strategy')

        return self

class CreateKnowledgeBaseResponseBodyDataMultimodalTextChunkConfigurationPreprocessRules(DaraModel):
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

class CreateKnowledgeBaseResponseBodyDataMultimodalImage(DaraModel):
    def __init__(
        self,
        chunk_strategy: str = None,
        embedding_dimension: int = None,
        embedding_model: str = None,
    ):
        # AUTO allows the system to slice images automatically. SINGLE_IMAGE creates one slice per image. Default value in intelligent mode: AUTO. Default value in custom mode: SINGLE_IMAGE.
        self.chunk_strategy = chunk_strategy
        # If omitted, the value is selected by the system. Current default value: 1024. qwen3-vl-embedding supports 256, 512, 768, 1024, 1536, 2048, and 2560. qwen2.5-vl-embedding supports 512, 768, 1024, and 2048. tongyi-embedding-vision-plus supports 64, 128, 256, 512, 1024, and 1152.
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

class CreateKnowledgeBaseResponseBodyDataMultimodalAudio(DaraModel):
    def __init__(
        self,
        chunk_strategy: str = None,
        segment_seconds: int = None,
    ):
        # AUTO slices audio automatically based on speech content. FIXED_DURATION slices audio by fixed duration. Default value: AUTO.
        self.chunk_strategy = chunk_strategy
        # An integer from 1 to 600, in seconds. Required only when chunkStrategy is set to FIXED_DURATION. Do not pass this parameter for automatic slicing.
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

class CreateKnowledgeBaseResponseBodyDataMetadataSchema(DaraModel):
    def __init__(
        self,
        name: str = None,
        type: str = None,
        value: str = None,
        value_mode: str = None,
    ):
        # The name of the metadata field for the knowledge base in the workspace. It must be unique within the same schema and cannot occupy system-controlled fields.
        # 
        # This parameter is required.
        self.name = name
        # The type of the field. Valid values: STRING, LONG, DOUBLE, BOOLEAN, and DATETIME. Uploaded and updated string values are parsed by the backend according to this type. Nested objects are not accepted.
        # 
        # This parameter is required.
        self.type = type
        # The fixed value or system variable name. The following variables are retained: DOCUMENT_NAME, FILE_TYPE, FILE_SIZE, DOCUMENT_UPLOAD_TIME, SOURCE_TYPE, SOURCE_URI, and SOURCE_MODIFIED_TIME. DOCUMENT_* refers to the original asset in this operation, and the variable names are retained for EB compatibility.
        self.value = value
        # CONSTANT indicates a constant. If the value is not empty, a fixed value is used. If no value is configured, the value is assigned during upload. SYSTEM_VARIABLE indicates that the value is generated by the system and cannot be overwritten by the customer. The value mode cannot be modified after the schema is created.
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

class CreateKnowledgeBaseResponseBodyDataLastError(DaraModel):
    def __init__(
        self,
        code: str = None,
        message: str = None,
    ):
        # The stable product error code. Internal task identifiers, stacks, or storage addresses are not returned.
        self.code = code
        # The masked error summary that can be displayed to users.
        self.message = message

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['code'] = self.code

        if self.message is not None:
            result['message'] = self.message

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')

        if m.get('message') is not None:
            self.message = m.get('message')

        return self

class CreateKnowledgeBaseResponseBodyDataEncryption(DaraModel):
    def __init__(
        self,
        coverage_version: str = None,
        key_status: str = None,
        masked_key_id: str = None,
        mode: str = None,
        protected_processing_enabled: bool = None,
        protected_search_enabled: bool = None,
        scope: str = None,
    ):
        # The version of the verified coverage list.
        self.coverage_version = coverage_version
        # The status of the key based on the current key probe. Valid values: AVAILABLE, ACCESS_DENIED, KEY_DISABLED, KEY_PENDING_DELETION, KEY_NOT_FOUND, and DEPENDENCY_UNAVAILABLE. If real-time probing is not performed, the value is PENDING_VERIFICATION.
        self.key_status = key_status
        # The masked key ID returned for identification purposes only.
        self.masked_key_id = masked_key_id
        # NONE indicates that resource-level KMS encryption is not enabled, PLATFORM_MANAGED indicates platform-managed encryption, and CUSTOMER_MANAGED indicates customer-managed keys.
        self.mode = mode
        # Specifies whether protected processing is enabled for the resource. The key is still verified before processing.
        self.protected_processing_enabled = protected_processing_enabled
        # Specifies whether the published version of the knowledge base can be queried through existing search endpoints. This is independent of the verification status for the physical encryption of index replicas.
        self.protected_search_enabled = protected_search_enabled
        # This field is omitted in NONE mode. UNVERIFIED indicates that the coverage is pending verification. ORIGINALS_ONLY indicates original files. ORIGINALS_AND_PROCESSING indicates original files and processed artifacts. OTS_BASE_TABLES_AND_OSS_BUCKET indicates the default encryption configuration for OTS base tables and OSS buckets.
        self.scope = scope

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.coverage_version is not None:
            result['coverageVersion'] = self.coverage_version

        if self.key_status is not None:
            result['keyStatus'] = self.key_status

        if self.masked_key_id is not None:
            result['maskedKeyId'] = self.masked_key_id

        if self.mode is not None:
            result['mode'] = self.mode

        if self.protected_processing_enabled is not None:
            result['protectedProcessingEnabled'] = self.protected_processing_enabled

        if self.protected_search_enabled is not None:
            result['protectedSearchEnabled'] = self.protected_search_enabled

        if self.scope is not None:
            result['scope'] = self.scope

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('coverageVersion') is not None:
            self.coverage_version = m.get('coverageVersion')

        if m.get('keyStatus') is not None:
            self.key_status = m.get('keyStatus')

        if m.get('maskedKeyId') is not None:
            self.masked_key_id = m.get('maskedKeyId')

        if m.get('mode') is not None:
            self.mode = m.get('mode')

        if m.get('protectedProcessingEnabled') is not None:
            self.protected_processing_enabled = m.get('protectedProcessingEnabled')

        if m.get('protectedSearchEnabled') is not None:
            self.protected_search_enabled = m.get('protectedSearchEnabled')

        if m.get('scope') is not None:
            self.scope = m.get('scope')

        return self

class CreateKnowledgeBaseResponseBodyDataChunkConfiguration(DaraModel):
    def __init__(
        self,
        heading_level: int = None,
        max_chunk_size: int = None,
        overlap_size: int = None,
        preprocess_rules: main_models.CreateKnowledgeBaseResponseBodyDataChunkConfigurationPreprocessRules = None,
        separator: str = None,
        strategy: str = None,
    ):
        # Required for BY_HEADING, ranging from 1 to 6. Headings with a level less than or equal to this value are used as boundaries. Deeper headings are retained in the body text. Overlong sections fall back to paragraphs or sentences. Documents without headings fall back to intelligent chunking. Ignored for other strategies and validated by the backend based on the strategy.
        self.heading_level = heading_level
        # Ranges from 1 to 6000 characters. Uses the character length metric of EB, not the token count. If omitted, the server-side default value is used.
        self.max_chunk_size = max_chunk_size
        # Takes effect only for BY_LENGTH, in characters. Default value: 0. Valid values must be greater than or equal to 0 and less than the effective maxChunkSize, ensuring the length does not exceed the maximum chunk size after overlapping. Ignored for other strategies and validated by the backend based on the strategy.
        self.overlap_size = overlap_size
        # The text preprocessing rules before chunking.
        self.preprocess_rules = preprocess_rules
        # Required and non-empty when the strategy is BY_SEPARATOR. Matches the literal string as a whole without using regular expressions. Ignored for other strategies.
        self.separator = separator
        # Returns the saved chunking strategy. AUTO indicates automatic chunking, and BY_SEPARATOR indicates chunking by separator. BY_LENGTH and BY_HEADING are returned only for compatibility with historical configurations. Only AUTO and BY_SEPARATOR are accepted when creating or updating configurations in the initial phase.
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
            temp_model = main_models.CreateKnowledgeBaseResponseBodyDataChunkConfigurationPreprocessRules()
            self.preprocess_rules = temp_model.from_map(m.get('preprocessRules'))

        if m.get('separator') is not None:
            self.separator = m.get('separator')

        if m.get('strategy') is not None:
            self.strategy = m.get('strategy')

        return self

class CreateKnowledgeBaseResponseBodyDataChunkConfigurationPreprocessRules(DaraModel):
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

