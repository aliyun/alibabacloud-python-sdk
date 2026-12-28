# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_agentcore20260804 import models as main_models
from darabonba.model import DaraModel

class ListKnowledgeBasesResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        http_status_code: int = None,
        items: List[main_models.ListKnowledgeBasesResponseBodyItems] = None,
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
        # The list of knowledge bases returned on the current page.
        self.items = items
        # The page size used for the current request.
        self.max_results = max_results
        # The description of the data masking result.
        self.message = message
        # The token used to retrieve the next page of results. Pass the nextToken value from the previous response as is to continue pagination. An empty value indicates the end of pagination.
        self.next_token = next_token
        # The request tracking ID.
        self.request_id = request_id
        # Indicates whether the request is successful.
        self.success = success
        # The total number of knowledge bases in the current workspace. Pagination ends when nextToken is empty.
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
                temp_model = main_models.ListKnowledgeBasesResponseBodyItems()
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

class ListKnowledgeBasesResponseBodyItems(DaraModel):
    def __init__(
        self,
        asset_tags_enabled: bool = None,
        chunk_configuration: main_models.ListKnowledgeBasesResponseBodyItemsChunkConfiguration = None,
        configuration_mode: str = None,
        created_at: str = None,
        description: str = None,
        embedding_dimension: int = None,
        embedding_model: str = None,
        encryption: main_models.ListKnowledgeBasesResponseBodyItemsEncryption = None,
        knowledge_base_id: str = None,
        last_error: main_models.ListKnowledgeBasesResponseBodyItemsLastError = None,
        metadata_schema: List[main_models.ListKnowledgeBasesResponseBodyItemsMetadataSchema] = None,
        multimodal: main_models.ListKnowledgeBasesResponseBodyItemsMultimodal = None,
        name: str = None,
        region_id: str = None,
        search_configuration: main_models.ListKnowledgeBasesResponseBodyItemsSearchConfiguration = None,
        status: str = None,
        tenant_id: str = None,
        updated_at: str = None,
        workspace_id: str = None,
    ):
        # Specifies whether asset tags can be set and filtered by using the tags parameter of SearchKnowledgeBase.
        self.asset_tags_enabled = asset_tags_enabled
        # The valid configuration with default values resolved. This configuration affects only subsequently uploaded or explicitly reprocessed assets.
        self.chunk_configuration = chunk_configuration
        # The configuration mode selected during creation. AUTO indicates intelligent configuration, and CUSTOM indicates custom configuration. The mode cannot be changed after creation.
        self.configuration_mode = configuration_mode
        # The creation time in ISO 8601 UTC format.
        self.created_at = created_at
        # The description.
        self.description = description
        # The vector dimensions that actually take effect. Default value: 1024. It cannot be modified after creation.
        self.embedding_dimension = embedding_dimension
        # The name of the model that actually takes effect. It cannot be modified after creation. Default value: text-embedding-v4.
        self.embedding_model = embedding_model
        # The encryption configuration of the knowledge base. To query the real-time key usage status, call GetKnowledgeBase.
        self.encryption = encryption
        # The stable knowledge base ID generated by the platform. It is persistently bound to the tenantId and workspaceId. Queries and modifications must verify all three identifiers simultaneously. Access based solely on the ID is not allowed.
        self.knowledge_base_id = knowledge_base_id
        # The desensitized error summary when a lifecycle operation fails.
        self.last_error = last_error
        # The metadata schema. It is determined upon creation and cannot be modified afterwards. It includes constant or system variable configurations.
        self.metadata_schema = metadata_schema
        # In intelligent mode, only the multimodal switch enabled and the actually allowed file types assetTypes are returned. In custom mode, text configurations are returned through multimodal.text, and enabled image, audio, and video configurations are also returned. When creating a knowledge base, if any of embeddingModel, embeddingDimension, or chunkConfiguration is passed at the top level, the response also returns these three items at the top level. Updates do not change the return location.
        self.multimodal = multimodal
        # The display name of the knowledge base.
        self.name = name
        # The region where the knowledge base resides. This is consistent with the workspace to which the knowledge base belongs and is maintained by the server.
        self.region_id = region_id
        # The valid search configuration with platform default values resolved. This configuration can be overridden by a single search request.
        self.search_configuration = search_configuration
        # You can query the creation progress by using GetKnowledgeBase and ListKnowledgeBases. Creating indicates that the knowledge base is being created, Active indicates that the creation is successful, and CreateFailed indicates that the creation failed. A deletion acceptance response may return Deleting, DeleteFailed, or Deleted. After a deletion is accepted, GetKnowledgeBase returns that the resource does not exist, ListKnowledgeBases no longer displays the resource, and the system continues to clean up the resource in the background. For the cause of a creation failure, see lastError.
        self.status = status
        # The read-only tenant ownership. It is resolved by Magic based on the trusted gateway call identity and bound during creation. It matches the tenant of the associated workspace. Client-specified or modified values are not accepted.
        self.tenant_id = tenant_id
        # The creation time in ISO 8601 UTC format.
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
            temp_model = main_models.ListKnowledgeBasesResponseBodyItemsChunkConfiguration()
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
            temp_model = main_models.ListKnowledgeBasesResponseBodyItemsEncryption()
            self.encryption = temp_model.from_map(m.get('encryption'))

        if m.get('knowledgeBaseId') is not None:
            self.knowledge_base_id = m.get('knowledgeBaseId')

        if m.get('lastError') is not None:
            temp_model = main_models.ListKnowledgeBasesResponseBodyItemsLastError()
            self.last_error = temp_model.from_map(m.get('lastError'))

        self.metadata_schema = []
        if m.get('metadataSchema') is not None:
            for k1 in m.get('metadataSchema'):
                temp_model = main_models.ListKnowledgeBasesResponseBodyItemsMetadataSchema()
                self.metadata_schema.append(temp_model.from_map(k1))

        if m.get('multimodal') is not None:
            temp_model = main_models.ListKnowledgeBasesResponseBodyItemsMultimodal()
            self.multimodal = temp_model.from_map(m.get('multimodal'))

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('regionId') is not None:
            self.region_id = m.get('regionId')

        if m.get('searchConfiguration') is not None:
            temp_model = main_models.ListKnowledgeBasesResponseBodyItemsSearchConfiguration()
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

class ListKnowledgeBasesResponseBodyItemsSearchConfiguration(DaraModel):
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
        # The retrieve mode. Valid values:
        # - KEYWORD: Keyword retrieve.
        # - VECTOR: Vector retrieve.
        # - HYBRID: Hybrid retrieve.
        # The request parameter takes precedence over the knowledge base configuration. If neither is configured, HYBRID is used.
        self.mode = mode
        # The fusion algorithm. Valid values:
        # - RRF: Reciprocal rank fusion.
        # - WEIGHTED: Weighted normalization fusion.
        # This parameter takes effect only when the search mode is HYBRID. Default value: RRF.
        self.rank_algorithm = rank_algorithm
        # Specifies whether reranking is enabled by default. This parameter applies to all three search modes. The request parameter overrides this configuration if explicitly specified. If neither is configured, the value is false.
        self.rerank_enabled = rerank_enabled
        # The reranking model. Valid values: qwen3-rerank, qwen3.7-text-rerank, gte-rerank-v2, and qwen3-vl-rerank. The request parameter takes precedence over this configuration. If neither is configured, qwen3-rerank is used.
        self.rerank_model = rerank_model
        # The k parameter for RRF. The value must be greater than 0. Default value: 60.
        self.rrf_k = rrf_k
        # The default number of results to return. Maximum value: 100. The request parameter takes precedence over the knowledge base configuration. If neither is configured, 10 is used. The actual number of results may be less than this value after permission and published version filtering.
        self.top_k = top_k
        # The vector path weight for WEIGHTED fusion. Default value: 0.7. The keyword path weight is 1 minus this value.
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

class ListKnowledgeBasesResponseBodyItemsMultimodal(DaraModel):
    def __init__(
        self,
        asset_types: List[str] = None,
        audio: main_models.ListKnowledgeBasesResponseBodyItemsMultimodalAudio = None,
        enabled: bool = None,
        image: main_models.ListKnowledgeBasesResponseBodyItemsMultimodalImage = None,
        text: main_models.ListKnowledgeBasesResponseBodyItemsMultimodalText = None,
        video: main_models.ListKnowledgeBasesResponseBodyItemsMultimodalVideo = None,
    ):
        # If multimodal capabilities are disabled, only DOCUMENT is allowed. If multimodal capabilities are enabled and this parameter is omitted or an empty array is passed, all four types (DOCUMENT, IMAGE, AUDIO, and VIDEO) are supported by default. If a non-empty array is passed, only the listed types can be uploaded, and duplicates are not allowed. Pass ["DOCUMENT"] to allow only documents, or ["IMAGE"] to allow only independent images. When multimodal capabilities are enabled and document uploads are allowed, omitting IMAGE does not affect the extraction and retrieval of embedded images in documents. This setting does not restrict query inputs. The response returns the actual allowed upload types.
        self.asset_types = asset_types
        # The audio processing configuration. Settings are available only when AUDIO uploads are allowed. A text embedding model is used after audio transcription. Omit audio to use the default configurations.
        self.audio = audio
        # Specifies whether to enable multimodal capabilities. Default value: false. If set to false, only the document body is parsed, and images in the document are not extracted separately. If set to true, the processing and retrieval of document illustrations and independent media are supported. This parameter cannot be modified after creation.
        self.enabled = enabled
        # Applies to both embedded images in documents and independent images. Omit the image parameter when using the default configurations.
        self.image = image
        # The text embedding model, dimension, and chunking configuration in custom mode. This parameter can be omitted during creation. This field is not returned in intelligent mode.
        self.text = text
        # The video processing configuration. Settings are available only when VIDEO uploads are allowed. Omit video to use the default configurations.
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
            temp_model = main_models.ListKnowledgeBasesResponseBodyItemsMultimodalAudio()
            self.audio = temp_model.from_map(m.get('audio'))

        if m.get('enabled') is not None:
            self.enabled = m.get('enabled')

        if m.get('image') is not None:
            temp_model = main_models.ListKnowledgeBasesResponseBodyItemsMultimodalImage()
            self.image = temp_model.from_map(m.get('image'))

        if m.get('text') is not None:
            temp_model = main_models.ListKnowledgeBasesResponseBodyItemsMultimodalText()
            self.text = temp_model.from_map(m.get('text'))

        if m.get('video') is not None:
            temp_model = main_models.ListKnowledgeBasesResponseBodyItemsMultimodalVideo()
            self.video = temp_model.from_map(m.get('video'))

        return self

class ListKnowledgeBasesResponseBodyItemsMultimodalVideo(DaraModel):
    def __init__(
        self,
        chunk_strategy: str = None,
        embedding_dimension: int = None,
        embedding_model: str = None,
        segment_seconds: int = None,
    ):
        # The video chunking strategy. Valid values:
        # - AUTO: Automatically chunks video based on video content. This is the default value.
        # - FIXED_DURATION: Chunks video by a fixed duration. The last chunk retains the remaining duration.
        # Default value: AUTO.
        self.chunk_strategy = chunk_strategy
        # If omitted, the value is selected by the system. Current default value: 1024. qwen3-vl-embedding supports 256, 512, 768, 1024, 1536, 2048, and 2560. qwen2.5-vl-embedding supports 512, 768, 1024, and 2048. tongyi-embedding-vision-plus supports 64, 128, 256, 512, 1024, and 1152.
        self.embedding_dimension = embedding_dimension
        # The embedding model used for video chunk frames. If omitted, the model is selected based on the region of the knowledge base. Select a model available in the current region.
        self.embedding_model = embedding_model
        # The video chunk duration in seconds. Valid values: an integer from 1 to 600. This parameter is required only when chunkStrategy is set to FIXED_DURATION. Do not specify this parameter for automatic chunking.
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

class ListKnowledgeBasesResponseBodyItemsMultimodalText(DaraModel):
    def __init__(
        self,
        chunk_configuration: main_models.ListKnowledgeBasesResponseBodyItemsMultimodalTextChunkConfiguration = None,
        embedding_dimension: int = None,
        embedding_model: str = None,
    ):
        # Automatic chunking is used by default. Modifications apply to newly uploaded or reprocessed documents.
        self.chunk_configuration = chunk_configuration
        # Default value: 1024. text-embedding-v3 supports 64, 128, 256, 512, 768, and 1024. text-embedding-v4 supports 64, 128, 256, 512, 768, 1024, 1536, and 2048. qwen3.7-text-embedding supports 256, 512, 768, 1024, 1536, 2048, and 2560. qwen3.7-text-embedding-flash supports 256, 512, 768, and 1024. It cannot be modified after creation.
        self.embedding_dimension = embedding_dimension
        # Optional in custom mode. If omitted, the default value is text-embedding-v4. Omit this parameter in intelligent mode. It cannot be modified after creation.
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
            temp_model = main_models.ListKnowledgeBasesResponseBodyItemsMultimodalTextChunkConfiguration()
            self.chunk_configuration = temp_model.from_map(m.get('chunkConfiguration'))

        if m.get('embeddingDimension') is not None:
            self.embedding_dimension = m.get('embeddingDimension')

        if m.get('embeddingModel') is not None:
            self.embedding_model = m.get('embeddingModel')

        return self

class ListKnowledgeBasesResponseBodyItemsMultimodalTextChunkConfiguration(DaraModel):
    def __init__(
        self,
        heading_level: int = None,
        max_chunk_size: int = None,
        overlap_size: int = None,
        preprocess_rules: main_models.ListKnowledgeBasesResponseBodyItemsMultimodalTextChunkConfigurationPreprocessRules = None,
        separator: str = None,
        strategy: str = None,
    ):
        # This parameter takes effect only when the strategy is BY_HEADING. The heading level ranges from 1 to 6. Headings with a level number less than or equal to this value are used as chunk boundaries.
        self.heading_level = heading_level
        # The maximum number of characters per chunk. Valid values: 1 to 6000. Default value: 512.
        self.max_chunk_size = max_chunk_size
        # This parameter takes effect only when the strategy is BY_LENGTH. The number of overlapping characters between adjacent chunks. The value must be greater than or equal to 0 and less than maxChunkSize. Default value: 0.
        self.overlap_size = overlap_size
        # The text preprocessing rules applied before chunking.
        self.preprocess_rules = preprocess_rules
        # Required and non-empty when the strategy is BY_SEPARATOR. It matches the literal string as a whole without using regular expressions. This parameter is ignored for other strategies.
        self.separator = separator
        # If omitted, the default value is AUTO, which indicates automatic chunking based on content. BY_SEPARATOR indicates chunking by separator.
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
            temp_model = main_models.ListKnowledgeBasesResponseBodyItemsMultimodalTextChunkConfigurationPreprocessRules()
            self.preprocess_rules = temp_model.from_map(m.get('preprocessRules'))

        if m.get('separator') is not None:
            self.separator = m.get('separator')

        if m.get('strategy') is not None:
            self.strategy = m.get('strategy')

        return self

class ListKnowledgeBasesResponseBodyItemsMultimodalTextChunkConfigurationPreprocessRules(DaraModel):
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

class ListKnowledgeBasesResponseBodyItemsMultimodalImage(DaraModel):
    def __init__(
        self,
        chunk_strategy: str = None,
        embedding_dimension: int = None,
        embedding_model: str = None,
    ):
        # AUTO indicates automatic slicing by the system. SINGLE_IMAGE indicates one slice per image. The default value is AUTO in intelligent mode and SINGLE_IMAGE in custom mode.
        self.chunk_strategy = chunk_strategy
        # If omitted, the value is selected by the system. Current default value: 1024. qwen3-vl-embedding supports 256, 512, 768, 1024, 1536, 2048, and 2560. qwen2.5-vl-embedding supports 512, 768, 1024, and 2048. tongyi-embedding-vision-plus supports 64, 128, 256, 512, 1024, and 1152.
        self.embedding_dimension = embedding_dimension
        # The vector model shared by embedded images in documents and independent images. If omitted, the model is selected based on the region where the knowledge base is located. Select a model available in the current region.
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

class ListKnowledgeBasesResponseBodyItemsMultimodalAudio(DaraModel):
    def __init__(
        self,
        chunk_strategy: str = None,
        segment_seconds: int = None,
    ):
        # The audio chunking strategy. Valid values:
        # - AUTO: Automatically chunks audio based on speech content.
        # - FIXED_DURATION: Chunks audio by a fixed duration.
        # Default value: AUTO.
        self.chunk_strategy = chunk_strategy
        # The audio chunk duration in seconds. Valid values: an integer from 1 to 600. This parameter is required only when chunkStrategy is set to FIXED_DURATION. Do not specify this parameter for automatic chunking.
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

class ListKnowledgeBasesResponseBodyItemsMetadataSchema(DaraModel):
    def __init__(
        self,
        name: str = None,
        type: str = None,
        value: str = None,
        value_mode: str = None,
    ):
        # The name of the metadata field for the knowledge base in the workspace. The name must be unique within the same schema and cannot occupy system control fields.
        # 
        # This parameter is required.
        self.name = name
        # The data type of the field. Valid values: STRING, LONG, DOUBLE, BOOLEAN, and DATETIME. Uploaded and updated string values are parsed by the backend based on this type. Nested objects are not accepted.
        # 
        # This parameter is required.
        self.type = type
        # The fixed value or system variable name. Supported system variables include DOCUMENT_NAME, FILE_TYPE, FILE_SIZE, DOCUMENT_UPLOAD_TIME, SOURCE_TYPE, SOURCE_URI, and SOURCE_MODIFIED_TIME. In this operation, DOCUMENT_* refers to the original asset. The variable names are retained for EB compatibility.
        self.value = value
        # The value mode. Valid values: CONSTANT (indicates a constant; if the value is not empty, a fixed value is used, and if no value is configured, the value is assigned during upload) and SYSTEM_VARIABLE (indicates that the value is generated by the system and cannot be overwritten by users). The value mode cannot be modified after the schema is created.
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

class ListKnowledgeBasesResponseBodyItemsLastError(DaraModel):
    def __init__(
        self,
        code: str = None,
        message: str = None,
    ):
        # The stable product error code. Internal task identifiers, stack traces, and storage addresses are not returned.
        self.code = code
        # The desensitized error summary that can be displayed to users.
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

class ListKnowledgeBasesResponseBodyItemsEncryption(DaraModel):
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
        # The key status returned by the current key probe. Valid values: AVAILABLE, ACCESS_DENIED, KEY_DISABLED, KEY_PENDING_DELETION, KEY_NOT_FOUND, and DEPENDENCY_UNAVAILABLE. If real-time probing is not performed, the value is PENDING_VERIFICATION.
        self.key_status = key_status
        # The masked key ID returned for identification purposes.
        self.masked_key_id = masked_key_id
        # The encryption mode. Valid values:
        # - NONE: Resource-level KMS encryption is disabled.
        # - PLATFORM_MANAGED: Platform-managed encryption.
        # - CUSTOMER_MANAGED: Customer-managed key encryption.
        self.mode = mode
        # Specifies whether protected processing is enabled for the resource. The key is still verified before processing.
        self.protected_processing_enabled = protected_processing_enabled
        # Specifies whether you can query published versions of the knowledge base through existing search portals. This is independent of the verification status of physical encryption for index replicas.
        self.protected_search_enabled = protected_search_enabled
        # The encryption scope. This field is omitted when the mode is NONE. Valid values:
        # - UNVERIFIED: Coverage pending verification.
        # - ORIGINALS_ONLY: Original files only.
        # - ORIGINALS_AND_PROCESSING: Original files and processed artifacts.
        # - OTS_BASE_TABLES_AND_OSS_BUCKET: Default encryption configuration for OTS base tables and OSS buckets.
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

class ListKnowledgeBasesResponseBodyItemsChunkConfiguration(DaraModel):
    def __init__(
        self,
        heading_level: int = None,
        max_chunk_size: int = None,
        overlap_size: int = None,
        preprocess_rules: main_models.ListKnowledgeBasesResponseBodyItemsChunkConfigurationPreprocessRules = None,
        separator: str = None,
        strategy: str = None,
    ):
        # The heading level. This parameter is required when the strategy is BY_HEADING. Valid values: an integer from 1 to 6. Headings at or above this level are used as boundaries. Deeper headings are retained in the body text. Overlong sections fall back to paragraph or sentence chunking. Documents without headings fall back to intelligent chunking. This parameter is ignored for other strategies and validated by the backend based on the strategy.
        self.heading_level = heading_level
        # The maximum chunk size. Valid values: an integer from 1 to 6000. The unit is characters, not tokens, following the EB character length standard. If omitted, the server default value is used.
        self.max_chunk_size = max_chunk_size
        # The overlap size in characters. This parameter takes effect only when the strategy is BY_LENGTH. Default value: 0. Valid values: an integer greater than or equal to 0 and less than the effective maxChunkSize. The chunk size after overlapping must not exceed the maximum chunk length. This parameter is ignored for other strategies and validated by the backend based on the strategy.
        self.overlap_size = overlap_size
        # The text preprocessing rules applied before chunking.
        self.preprocess_rules = preprocess_rules
        # Required and non-empty when the strategy is BY_SEPARATOR. It matches the literal string as a whole without using regular expressions. This parameter is ignored for other strategies.
        self.separator = separator
        # The saved chunking strategy. Valid values:
        # - AUTO: Automatic chunking.
        # - BY_SEPARATOR: Chunking by separator.
        # - BY_LENGTH: Chunking by length. This value is returned only for backward compatibility with historical configurations.
        # - BY_HEADING: Chunking by heading. This value is returned only for backward compatibility with historical configurations.
        # Only AUTO and BY_SEPARATOR are accepted when you create or update a configuration.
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
            temp_model = main_models.ListKnowledgeBasesResponseBodyItemsChunkConfigurationPreprocessRules()
            self.preprocess_rules = temp_model.from_map(m.get('preprocessRules'))

        if m.get('separator') is not None:
            self.separator = m.get('separator')

        if m.get('strategy') is not None:
            self.strategy = m.get('strategy')

        return self

class ListKnowledgeBasesResponseBodyItemsChunkConfigurationPreprocessRules(DaraModel):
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

