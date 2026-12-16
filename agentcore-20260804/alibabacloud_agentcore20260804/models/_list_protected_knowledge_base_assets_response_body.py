# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_agentcore20260804 import models as main_models
from darabonba.model import DaraModel

class ListProtectedKnowledgeBaseAssetsResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        http_status_code: int = None,
        items: List[main_models.ListProtectedKnowledgeBaseAssetsResponseBodyItems] = None,
        max_results: int = None,
        message: str = None,
        next_token: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The business status code. SUCCESS is returned if the request succeeds, and the corresponding error code is returned if the request fails.
        self.code = code
        # The HTTP status code returned for the request.
        self.http_status_code = http_status_code
        # The protected assets that are verified and visible on the current page.
        self.items = items
        # The page size used for the request.
        self.max_results = max_results
        # The processing result of the request. If the request fails, check the cause based on the code parameter.
        self.message = message
        # The token used to continue pagination. Pass this token as is to retrieve the next page. If it is empty, pagination ends. Do not use totalCount to determine the next page. Cross-page snapshots are not guaranteed during concurrent uploads, overwrites, deletions, or status changes.
        self.next_token = next_token
        # The unique identifier of the request. Provide this ID when troubleshooting issues.
        self.request_id = request_id
        # Indicates whether the request is successful.
        self.success = success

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
                temp_model = main_models.ListProtectedKnowledgeBaseAssetsResponseBodyItems()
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

        return self

class ListProtectedKnowledgeBaseAssetsResponseBodyItems(DaraModel):
    def __init__(
        self,
        asset_id: str = None,
        chunk_configuration: main_models.ListProtectedKnowledgeBaseAssetsResponseBodyItemsChunkConfiguration = None,
        chunk_count: int = None,
        content_type: str = None,
        created_at: str = None,
        enabled: bool = None,
        file_name: str = None,
        knowledge_base_id: str = None,
        last_error: main_models.ListProtectedKnowledgeBaseAssetsResponseBodyItemsLastError = None,
        metadata: List[main_models.ListProtectedKnowledgeBaseAssetsResponseBodyItemsMetadata] = None,
        name: str = None,
        published_result_available: bool = None,
        size_bytes: int = None,
        source_modified_time: int = None,
        source_type: str = None,
        source_uri: str = None,
        status: str = None,
        updated_at: str = None,
        workspace_id: str = None,
    ):
        # The stable ID of the asset. You can specify it when creating an asset. If assetId is not specified but clientToken is provided, the platform stably derives it based on the resource scope and clientToken. If neither is provided, a new asset is created for each request. If overwrite is set to true, a new upload session can be registered for the same asset, and the old published version continues to be used before the new result is published.
        self.asset_id = asset_id
        # The effective chunk configuration used for the current asset processing. The explicit configuration uploaded takes precedence over the knowledge base default value. Subsequent modifications to the knowledge base configuration do not change this snapshot.
        self.chunk_configuration = chunk_configuration
        # The total number of chunks in the currently published result. The value is 0 before the first publication. During re-chunking or editing, the published result is still counted.
        self.chunk_count = chunk_count
        # The MIME type of the uploaded original file for the asset.
        self.content_type = content_type
        # The creation time in ISO 8601 UTC format.
        self.created_at = created_at
        # Indicates whether the asset is enabled. If disabled, it is excluded from normal viewing, retrieval, and downloading. Management APIs remain subject to management permissions.
        self.enabled = enabled
        # The file name of the currently uploaded original file. Modifying the display name does not change this value.
        self.file_name = file_name
        # The knowledge base to which the asset belongs.
        self.knowledge_base_id = knowledge_base_id
        # The desensitized error of the current upload or processing. It does not contain internal credentials, paths, or run identifiers.
        self.last_error = last_error
        # The complete list of effective metadata key-value pairs, including constants and system variable results. Patches involving retrieval projections do not overwrite old effective values before new results are published.
        self.metadata = metadata
        # The display name of the asset. The default value is the uploaded file name. You can call UpdateAsset to modify the display name.
        self.name = name
        # Indicates whether the published result is available. The value is true if a published version exists and the asset is not disabled or deleted. It may still be true if re-chunking or editing fails, and is false if the first processing fails.
        self.published_result_available = published_result_available
        # The size of the current original file in bytes. This parameter is not returned before the upload is confirmed. After confirmation, the actual size verified by the OSS HEAD request is returned.
        self.size_bytes = size_bytes
        # The last modification time of the source file in UTC epoch milliseconds. This parameter is not returned if it is not provided.
        self.source_modified_time = source_modified_time
        # The import channel of the asset, such as UPLOAD or OSS. It is recorded by the platform based on the trusted access path and is not used to grant access permissions.
        self.source_type = source_type
        # The URI of the original file source. It is used only for tracing, not for download authorization, and does not trigger server-side fetching.
        self.source_uri = source_uri
        # The current upload or processing status of the document. Uploads, rebuilds, and chunk body edits are polled through GetAsset. PENDING indicates waiting for processing, PROCESSING indicates processing, COMPLETED indicates that the publication is complete, and FAILED indicates that the final processing failed and lastError is returned. It does not represent the result of a historical request. There is no readable result if the first processing fails. During overwrite uploads, rebuilds, or edits, and after failures, the published result remains readable if the enabled and deleted statuses allow it.
        self.status = status
        # The creation time in ISO 8601 UTC format.
        self.updated_at = updated_at
        # The workspace to which the asset belongs.
        self.workspace_id = workspace_id

    def validate(self):
        if self.chunk_configuration:
            self.chunk_configuration.validate()
        if self.last_error:
            self.last_error.validate()
        if self.metadata:
            for v1 in self.metadata:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.asset_id is not None:
            result['assetId'] = self.asset_id

        if self.chunk_configuration is not None:
            result['chunkConfiguration'] = self.chunk_configuration.to_map()

        if self.chunk_count is not None:
            result['chunkCount'] = self.chunk_count

        if self.content_type is not None:
            result['contentType'] = self.content_type

        if self.created_at is not None:
            result['createdAt'] = self.created_at

        if self.enabled is not None:
            result['enabled'] = self.enabled

        if self.file_name is not None:
            result['fileName'] = self.file_name

        if self.knowledge_base_id is not None:
            result['knowledgeBaseId'] = self.knowledge_base_id

        if self.last_error is not None:
            result['lastError'] = self.last_error.to_map()

        result['metadata'] = []
        if self.metadata is not None:
            for k1 in self.metadata:
                result['metadata'].append(k1.to_map() if k1 else None)

        if self.name is not None:
            result['name'] = self.name

        if self.published_result_available is not None:
            result['publishedResultAvailable'] = self.published_result_available

        if self.size_bytes is not None:
            result['sizeBytes'] = self.size_bytes

        if self.source_modified_time is not None:
            result['sourceModifiedTime'] = self.source_modified_time

        if self.source_type is not None:
            result['sourceType'] = self.source_type

        if self.source_uri is not None:
            result['sourceUri'] = self.source_uri

        if self.status is not None:
            result['status'] = self.status

        if self.updated_at is not None:
            result['updatedAt'] = self.updated_at

        if self.workspace_id is not None:
            result['workspaceId'] = self.workspace_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('assetId') is not None:
            self.asset_id = m.get('assetId')

        if m.get('chunkConfiguration') is not None:
            temp_model = main_models.ListProtectedKnowledgeBaseAssetsResponseBodyItemsChunkConfiguration()
            self.chunk_configuration = temp_model.from_map(m.get('chunkConfiguration'))

        if m.get('chunkCount') is not None:
            self.chunk_count = m.get('chunkCount')

        if m.get('contentType') is not None:
            self.content_type = m.get('contentType')

        if m.get('createdAt') is not None:
            self.created_at = m.get('createdAt')

        if m.get('enabled') is not None:
            self.enabled = m.get('enabled')

        if m.get('fileName') is not None:
            self.file_name = m.get('fileName')

        if m.get('knowledgeBaseId') is not None:
            self.knowledge_base_id = m.get('knowledgeBaseId')

        if m.get('lastError') is not None:
            temp_model = main_models.ListProtectedKnowledgeBaseAssetsResponseBodyItemsLastError()
            self.last_error = temp_model.from_map(m.get('lastError'))

        self.metadata = []
        if m.get('metadata') is not None:
            for k1 in m.get('metadata'):
                temp_model = main_models.ListProtectedKnowledgeBaseAssetsResponseBodyItemsMetadata()
                self.metadata.append(temp_model.from_map(k1))

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('publishedResultAvailable') is not None:
            self.published_result_available = m.get('publishedResultAvailable')

        if m.get('sizeBytes') is not None:
            self.size_bytes = m.get('sizeBytes')

        if m.get('sourceModifiedTime') is not None:
            self.source_modified_time = m.get('sourceModifiedTime')

        if m.get('sourceType') is not None:
            self.source_type = m.get('sourceType')

        if m.get('sourceUri') is not None:
            self.source_uri = m.get('sourceUri')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('updatedAt') is not None:
            self.updated_at = m.get('updatedAt')

        if m.get('workspaceId') is not None:
            self.workspace_id = m.get('workspaceId')

        return self

class ListProtectedKnowledgeBaseAssetsResponseBodyItemsMetadata(DaraModel):
    def __init__(
        self,
        key: str = None,
        value: str = None,
    ):
        # The field name declared in metadataSchema. It must be unique within the same request. Fixed value and system variable fields are generated by the server and cannot be overwritten by customers.
        # 
        # This parameter is required.
        self.key = key
        # The string parsed according to the schema type. If omitted or empty during upload, it indicates that no value is assigned and it is filled by the schema. If omitted, null, or an empty string in UpdateAsset, it indicates that the key is deleted, and unsubmitted keys remain unchanged. DATETIME accepts ISO 8601 with time zone, yyyy-MM-dd HH:mm:ss, or yyyy-MM-dd.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.key is not None:
            result['key'] = self.key

        if self.value is not None:
            result['value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('key') is not None:
            self.key = m.get('key')

        if m.get('value') is not None:
            self.value = m.get('value')

        return self

class ListProtectedKnowledgeBaseAssetsResponseBodyItemsLastError(DaraModel):
    def __init__(
        self,
        code: str = None,
        message: str = None,
    ):
        # The stable product error code. It does not return internal task identifiers, stacks, or storage addresses.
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

class ListProtectedKnowledgeBaseAssetsResponseBodyItemsChunkConfiguration(DaraModel):
    def __init__(
        self,
        heading_level: int = None,
        max_chunk_size: int = None,
        overlap_size: int = None,
        preprocess_rules: main_models.ListProtectedKnowledgeBaseAssetsResponseBodyItemsChunkConfigurationPreprocessRules = None,
        separator: str = None,
        strategy: str = None,
    ):
        # The heading split level. This parameter is required when the strategy is BY_HEADING, and the value ranges from 1 to 6. Headings at or below this level are used as boundaries. Deeper headings are kept in the body text. Overlong sections fall back to paragraphs or sentences. Documents without headings fall back to intelligent splitting. It is ignored for other strategies and verified by the backend based on the strategy.
        self.heading_level = heading_level
        # The maximum chunk length. The value ranges from 1 to 6000 characters. It follows the character length standard of EB and is not the number of tokens. If omitted, the server default value is used.
        self.max_chunk_size = max_chunk_size
        # The overlap length. This parameter takes effect only when the strategy is BY_LENGTH. The unit is characters, and the default value is 0. The valid value must be greater than or equal to 0 and less than the valid maxChunkSize. The length after overlapping still does not exceed the maximum chunk length. It is ignored for other strategies and verified by the backend based on the strategy.
        self.overlap_size = overlap_size
        # The text preprocessing rules before splitting.
        self.preprocess_rules = preprocess_rules
        # The separator. This parameter is required and cannot be empty when the strategy is BY_SEPARATOR. It matches the literal string as a whole and does not use regular expressions. It is ignored for other strategies.
        self.separator = separator
        # The saved chunking strategy. AUTO indicates automatic chunking, and BY_SEPARATOR indicates chunking by separator. BY_LENGTH and BY_HEADING are returned only for compatibility with historical configurations. Only AUTO and BY_SEPARATOR are accepted when creating or updating configurations in the first phase.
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
            temp_model = main_models.ListProtectedKnowledgeBaseAssetsResponseBodyItemsChunkConfigurationPreprocessRules()
            self.preprocess_rules = temp_model.from_map(m.get('preprocessRules'))

        if m.get('separator') is not None:
            self.separator = m.get('separator')

        if m.get('strategy') is not None:
            self.strategy = m.get('strategy')

        return self

class ListProtectedKnowledgeBaseAssetsResponseBodyItemsChunkConfigurationPreprocessRules(DaraModel):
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

