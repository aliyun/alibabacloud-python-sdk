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
        # The page size used in the current request.
        self.max_results = max_results
        # The description of the data masking result.
        self.message = message
        # The token used to retrieve the next page of results. Pass the nextToken value from the previous response to continue pagination. An empty value indicates that no more results are available.
        self.next_token = next_token
        # The request ID.
        self.request_id = request_id
        # Indicates whether the request is successful.
        self.success = success
        # The total number of knowledge bases in the current workspace. Pagination ends when the nextToken value is empty.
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
        chunk_configuration: main_models.ListKnowledgeBasesResponseBodyItemsChunkConfiguration = None,
        created_at: str = None,
        description: str = None,
        embedding_dimension: int = None,
        embedding_model: str = None,
        encryption: main_models.ListKnowledgeBasesResponseBodyItemsEncryption = None,
        knowledge_base_id: str = None,
        last_error: main_models.ListKnowledgeBasesResponseBodyItemsLastError = None,
        metadata_schema: List[main_models.ListKnowledgeBasesResponseBodyItemsMetadataSchema] = None,
        name: str = None,
        region_id: str = None,
        search_configuration: main_models.ListKnowledgeBasesResponseBodyItemsSearchConfiguration = None,
        status: str = None,
        tenant_id: str = None,
        updated_at: str = None,
        workspace_id: str = None,
    ):
        # The valid configuration with parsed default values. This configuration only affects subsequently uploaded or explicitly reprocessed assets.
        self.chunk_configuration = chunk_configuration
        # The ISO 8601 UTC time.
        self.created_at = created_at
        # The description.
        self.description = description
        # The effective vector dimensions. Default value: 1024. This value cannot be modified after creation.
        self.embedding_dimension = embedding_dimension
        # The name of the effective model. This value cannot be modified after creation. Default value: text-embedding-v4.
        self.embedding_model = embedding_model
        # The masked configuration for the customer-managed key knowledge base. Query the details for the real-time key usage status.
        self.encryption = encryption
        # The stable knowledge base ID generated by the platform. This ID is persistently bound to the tenantId and workspaceId. Queries and modifications must validate all three identifiers simultaneously. Access based solely on the ID is not allowed.
        self.knowledge_base_id = knowledge_base_id
        # The masked error summary when a lifecycle operation fails.
        self.last_error = last_error
        # The metadata schema is determined upon creation and cannot be modified after creation. It includes constant or system variable configurations.
        self.metadata_schema = metadata_schema
        # The display name of the knowledge base.
        self.name = name
        # The region where the knowledge base is located. It is consistent with the workspace to which it belongs and is maintained by the server.
        self.region_id = region_id
        # The valid search configuration with parsed platform default values. This configuration can be overridden by a single search request.
        self.search_configuration = search_configuration
        # The lifecycle status. You can call the GetKnowledgeBase and ListKnowledgeBases operations to query the creation progress: Creating indicates that the creation is in progress, Active indicates that the creation is successful, and CreateFailed indicates that the creation failed. A deletion acceptance response may return Deleting, DeleteFailed, or Deleted. After a deletion is accepted, GetKnowledgeBase returns a resource not found error, ListKnowledgeBases no longer displays the resource, and the backend continues the cleanup process. For the cause of a creation failure, refer to lastError.
        self.status = status
        # The read-only tenant ownership. This value is parsed by Magic based on the trusted gateway call identity and bound during creation. It matches the tenant of the associated workspace. Client-specified values or modifications are not accepted.
        self.tenant_id = tenant_id
        # The ISO 8601 UTC time.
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
        if self.search_configuration:
            self.search_configuration.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.chunk_configuration is not None:
            result['chunkConfiguration'] = self.chunk_configuration.to_map()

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
        if m.get('chunkConfiguration') is not None:
            temp_model = main_models.ListKnowledgeBasesResponseBodyItemsChunkConfiguration()
            self.chunk_configuration = temp_model.from_map(m.get('chunkConfiguration'))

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
        # KEYWORD indicates keyword retrieval, VECTOR indicates vector retrieval, and HYBRID indicates hybrid retrieval. The request configuration takes precedence over the knowledge base configuration. If neither is configured, HYBRID is used.
        self.mode = mode
        # The fusion algorithm. RRF indicates reciprocal rank fusion, and WEIGHTED indicates weighted normalization fusion. This parameter takes effect only when the search mode is HYBRID. The system default value is RRF.
        self.rank_algorithm = rank_algorithm
        # This parameter applies to all three search modes. An explicit specification in the request overrides this configuration. If neither is configured, the value is false.
        self.rerank_enabled = rerank_enabled
        # Supports qwen3-rerank, qwen3.7-text-rerank, gte-rerank-v2, and qwen3-vl-rerank. The request configuration takes precedence over this configuration. If neither is configured, qwen3-rerank is used.
        self.rerank_model = rerank_model
        # The k parameter for RRF. The system default value is 60. The value must be greater than 0.
        self.rrf_k = rrf_k
        # The maximum number of results to return is 100. The request configuration takes precedence over the knowledge base configuration. If neither is configured, 10 is used. The actual number of results may be less than this value after filtering by permissions and published versions.
        self.top_k = top_k
        # The vector branch weight for WEIGHTED. The system default value is 0.7. The keyword branch weight is 1 minus this value.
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

class ListKnowledgeBasesResponseBodyItemsMetadataSchema(DaraModel):
    def __init__(
        self,
        name: str = None,
        type: str = None,
        value: str = None,
        value_mode: str = None,
    ):
        # The metadata field name of the knowledge base in the workspace. It must be unique within the same schema and cannot occupy system-reserved fields.
        # 
        # This parameter is required.
        self.name = name
        # STRING, LONG, DOUBLE, BOOLEAN, or DATETIME. Uploaded and updated string values are parsed by the backend based on this type. Nested objects are not accepted.
        # 
        # This parameter is required.
        self.type = type
        # The fixed value or system variable name. The following variables are retained: DOCUMENT_NAME, FILE_TYPE, FILE_SIZE, DOCUMENT_UPLOAD_TIME, SOURCE_TYPE, SOURCE_URI, and SOURCE_MODIFIED_TIME. DOCUMENT_* refers to the original asset in this operation, and the variable names are retained for EB compatibility.
        self.value = value
        # CONSTANT indicates a constant: a fixed value is used when the value is not empty, and the value is assigned by the upload when no value is configured. SYSTEM_VARIABLE indicates that the value is generated by the system and cannot be overwritten by the customer. The schema cannot be modified after creation.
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
        # The details return AVAILABLE, ACCESS_DENIED, KEY_DISABLED, KEY_PENDING_DELETION, KEY_NOT_FOUND, or DEPENDENCY_UNAVAILABLE based on the current key usage probe. If real-time probing is not performed, PENDING_VERIFICATION is returned.
        self.key_status = key_status
        # Only the masked key ID used for identification is returned.
        self.masked_key_id = masked_key_id
        # NONE indicates that resource-level KMS encryption is not enabled. PLATFORM_MANAGED indicates platform-managed encryption. CUSTOMER_MANAGED indicates customer-managed keys.
        self.mode = mode
        # Specifies whether protected processing is enabled for the resource. The key is still verified before processing.
        self.protected_processing_enabled = protected_processing_enabled
        # Specifies whether the published version of the knowledge base can be queried through the existing search endpoint. This is independent of the verification status of the physical encryption of index replicas.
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
        # This parameter is required when the strategy is set to BY_HEADING, and the valid values range from 1 to 6. Headings at or above this level are used as boundaries. Deeper headings are retained in the body text. Overlong sections fall back to paragraph or sentence splitting. Documents without headings fall back to intelligent splitting. This parameter is ignored for other strategies and is validated by the backend based on the strategy.
        self.heading_level = heading_level
        # The maximum chunk size ranges from 1 to 6,000 characters. This value follows the character length metric of EB and is not the number of tokens. If this parameter is omitted, the server-side default value is used.
        self.max_chunk_size = max_chunk_size
        # This parameter takes effect only when the strategy is set to BY_LENGTH. The unit is characters, and the default value is 0. A valid value must be greater than or equal to 0 and less than the valid maxChunkSize. The total length after overlapping must not exceed the maximum chunk size. This parameter is ignored for other strategies and is validated by the backend based on the strategy.
        self.overlap_size = overlap_size
        # The text preprocessing rules applied before splitting.
        self.preprocess_rules = preprocess_rules
        # This parameter is required and cannot be empty when the strategy is set to BY_SEPARATOR. The separator is matched as a whole literal string without using regular expressions. This parameter is ignored for other strategies.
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

