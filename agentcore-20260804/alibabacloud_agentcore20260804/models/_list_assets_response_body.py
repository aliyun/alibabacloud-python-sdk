# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_agentcore20260804 import models as main_models
from darabonba.model import DaraModel

class ListAssetsResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        http_status_code: int = None,
        items: List[main_models.ListAssetsResponseBodyItems] = None,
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
        # The asset details on the current page, sorted in descending order by the most recent upload acceptance time and assetId. Asynchronous index updates may cause a brief delay in sorting after new uploads or overwrites.
        self.items = items
        # The page size used in the current request.
        self.max_results = max_results
        # The description of the data masking result.
        self.message = message
        # Pass this value as is to continue pagination. If this value is empty, pagination ends. Do not use totalCount to determine the next page. Cross-page snapshots are not guaranteed during concurrent uploads, overwrites, deletions, or status changes.
        self.next_token = next_token
        # The request tracking ID.
        self.request_id = request_id
        # Indicates whether the request is successful.
        self.success = success
        # The count of undeleted assets that meet the file name prefix and status filter conditions of the current request. This count is cached for 60 seconds based on the resource scope and filter conditions, and may be briefly stale. The first request after a cold cache or expiration synchronously scans the count. Concurrent scans do not guarantee transactional snapshots or exact consistency with the current page, and cannot be used for quota validation or determining the next page.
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
                temp_model = main_models.ListAssetsResponseBodyItems()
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

class ListAssetsResponseBodyItems(DaraModel):
    def __init__(
        self,
        asset_id: str = None,
        audio_chunk_count: int = None,
        chunk_configuration: main_models.ListAssetsResponseBodyItemsChunkConfiguration = None,
        chunk_count: int = None,
        content_type: str = None,
        created_at: str = None,
        duration_ms: int = None,
        enabled: bool = None,
        file_name: str = None,
        image_chunk_count: int = None,
        knowledge_base_id: str = None,
        last_error: main_models.ListAssetsResponseBodyItemsLastError = None,
        metadata: List[main_models.ListAssetsResponseBodyItemsMetadata] = None,
        name: str = None,
        published_result_available: bool = None,
        size_bytes: int = None,
        source_modified_time: int = None,
        source_type: str = None,
        source_uri: str = None,
        status: str = None,
        updated_at: str = None,
        video_chunk_count: int = None,
        workspace_id: str = None,
    ):
        # The stable ID of the asset. You can specify this ID when creating an asset. If assetId is not specified but clientToken is provided, the platform stably derives the ID based on the resource scope and clientToken. If neither is provided, a new asset is created for each request. Setting overwrite=true allows you to register a new upload session for the same asset, and the old published version continues to be used before the new result is published.
        self.asset_id = asset_id
        # The number of currently published audio chunks.
        self.audio_chunk_count = audio_chunk_count
        # The effective chunk configuration used for the current asset processing. Explicit upload configurations take precedence over the knowledge base defaults. Subsequent modifications to the knowledge base configuration do not change this snapshot.
        self.chunk_configuration = chunk_configuration
        # The total number of chunks in the currently published result. This value is 0 before the first publication. During rechunking or editing, the published result is still counted.
        self.chunk_count = chunk_count
        # The MIME type of the uploaded original file for the asset.
        self.content_type = content_type
        # The time in ISO 8601 UTC format.
        self.created_at = created_at
        # The total duration of the audio or video in milliseconds.
        self.duration_ms = duration_ms
        # When disabled, the asset is excluded from regular viewing, retrieval, and downloading. Management APIs remain subject to management permissions.
        self.enabled = enabled
        # The file name of the currently uploaded original file. Modifying the display name does not change this value.
        self.file_name = file_name
        # The number of chunks for standalone images and document-embedded images in the currently published result. This value is 0 when no images are published.
        self.image_chunk_count = image_chunk_count
        # The knowledge base to which the asset belongs.
        self.knowledge_base_id = knowledge_base_id
        # The data masking error for the current upload or processing. This error does not contain internal credentials, paths, or run IDs.
        self.last_error = last_error
        # The complete list of effective metadata key-value pairs, including constants and system variable results. Patches involving retrieval projections do not overwrite old effective values until new results are published.
        self.metadata = metadata
        # The default value is the uploaded file name. You can call the UpdateAsset operation to modify the display name.
        self.name = name
        # Indicates whether a published version exists and the asset is neither disabled nor deleted. This value may still be true if rechunking or editing fails, and is false if the first processing fails.
        self.published_result_available = published_result_available
        # The size of the current original file in bytes. This value is not returned before the upload is confirmed. After confirmation, the actual size verified by the OSS HEAD request is returned.
        self.size_bytes = size_bytes
        # The last modification time of the source file in UTC epoch milliseconds. This value is not returned if it is not provided.
        self.source_modified_time = source_modified_time
        # The import channel of the asset, such as UPLOAD or OSS. This value is recorded by the platform based on the trusted access path and is not used to grant access permissions.
        self.source_type = source_type
        # The URI of the original file source. This value is used only for tracing, does not authorize downloads, and does not trigger server-side fetching.
        self.source_uri = source_uri
        # The current upload or processing status of the document. Uploads, rebuilds, and chunk body edits are polled through GetAsset. PENDING indicates waiting for processing, PROCESSING indicates processing, COMPLETED indicates that publication is complete, and FAILED indicates a final failure and returns lastError. This status does not represent the result of a specific historical request. No readable result is available if the first processing fails. During overwrite uploads, rebuilds, or edits, and after failures, published results remain readable if the enabled and deleted statuses allow it.
        self.status = status
        # The time in ISO 8601 UTC format.
        self.updated_at = updated_at
        # The number of published video chunks. Representative frames are not counted separately.
        self.video_chunk_count = video_chunk_count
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

        if self.audio_chunk_count is not None:
            result['audioChunkCount'] = self.audio_chunk_count

        if self.chunk_configuration is not None:
            result['chunkConfiguration'] = self.chunk_configuration.to_map()

        if self.chunk_count is not None:
            result['chunkCount'] = self.chunk_count

        if self.content_type is not None:
            result['contentType'] = self.content_type

        if self.created_at is not None:
            result['createdAt'] = self.created_at

        if self.duration_ms is not None:
            result['durationMs'] = self.duration_ms

        if self.enabled is not None:
            result['enabled'] = self.enabled

        if self.file_name is not None:
            result['fileName'] = self.file_name

        if self.image_chunk_count is not None:
            result['imageChunkCount'] = self.image_chunk_count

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

        if self.video_chunk_count is not None:
            result['videoChunkCount'] = self.video_chunk_count

        if self.workspace_id is not None:
            result['workspaceId'] = self.workspace_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('assetId') is not None:
            self.asset_id = m.get('assetId')

        if m.get('audioChunkCount') is not None:
            self.audio_chunk_count = m.get('audioChunkCount')

        if m.get('chunkConfiguration') is not None:
            temp_model = main_models.ListAssetsResponseBodyItemsChunkConfiguration()
            self.chunk_configuration = temp_model.from_map(m.get('chunkConfiguration'))

        if m.get('chunkCount') is not None:
            self.chunk_count = m.get('chunkCount')

        if m.get('contentType') is not None:
            self.content_type = m.get('contentType')

        if m.get('createdAt') is not None:
            self.created_at = m.get('createdAt')

        if m.get('durationMs') is not None:
            self.duration_ms = m.get('durationMs')

        if m.get('enabled') is not None:
            self.enabled = m.get('enabled')

        if m.get('fileName') is not None:
            self.file_name = m.get('fileName')

        if m.get('imageChunkCount') is not None:
            self.image_chunk_count = m.get('imageChunkCount')

        if m.get('knowledgeBaseId') is not None:
            self.knowledge_base_id = m.get('knowledgeBaseId')

        if m.get('lastError') is not None:
            temp_model = main_models.ListAssetsResponseBodyItemsLastError()
            self.last_error = temp_model.from_map(m.get('lastError'))

        self.metadata = []
        if m.get('metadata') is not None:
            for k1 in m.get('metadata'):
                temp_model = main_models.ListAssetsResponseBodyItemsMetadata()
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

        if m.get('videoChunkCount') is not None:
            self.video_chunk_count = m.get('videoChunkCount')

        if m.get('workspaceId') is not None:
            self.workspace_id = m.get('workspaceId')

        return self

class ListAssetsResponseBodyItemsMetadata(DaraModel):
    def __init__(
        self,
        key: str = None,
        value: str = None,
    ):
        # The field name declared in metadataSchema. It must not be duplicated in the same request. The server generates fixed value and system variable fields. Customers cannot overwrite these fields.
        # 
        # This parameter is required.
        self.key = key
        # The string parsed according to the schema type. If you omit this field or leave it empty during upload, no value is assigned and the schema populates it. In UpdateAsset, omitting the field, setting it to null, or using an empty string deletes the key. Unsubmitted keys remain unchanged. DATETIME accepts ISO 8601 with a time zone, yyyy-MM-dd HH:mm:ss, or yyyy-MM-dd.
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

class ListAssetsResponseBodyItemsLastError(DaraModel):
    def __init__(
        self,
        code: str = None,
        message: str = None,
    ):
        # The stable product error code. It does not return internal task identifiers, stack traces, or storage addresses.
        self.code = code
        # The sanitized error summary that can be displayed to users.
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

class ListAssetsResponseBodyItemsChunkConfiguration(DaraModel):
    def __init__(
        self,
        heading_level: int = None,
        max_chunk_size: int = None,
        overlap_size: int = None,
        preprocess_rules: main_models.ListAssetsResponseBodyItemsChunkConfigurationPreprocessRules = None,
        separator: str = None,
        strategy: str = None,
    ):
        # This parameter is required when the strategy is BY_HEADING, and the value ranges from 1 to 6. Headings at or above this level are used as boundaries. Deeper headings are retained in the body text. Overlong sections fall back to paragraph or sentence splitting. Documents without headings fall back to intelligent splitting. This parameter is ignored for other strategies and is validated by the backend based on the strategy.
        self.heading_level = heading_level
        # The value ranges from 1 to 6000 characters, following the character length standard of EB, not the number of tokens. If this parameter is omitted, the server-side default value is used.
        self.max_chunk_size = max_chunk_size
        # This parameter takes effect only when the strategy is BY_LENGTH. The unit is characters, and the default value is 0. A valid value must be greater than or equal to 0 and less than the valid maxChunkSize, ensuring that the length after overlapping does not exceed the maximum chunk length. This parameter is ignored for other strategies and is validated by the backend based on the strategy.
        self.overlap_size = overlap_size
        # The text preprocessing rules applied before splitting.
        self.preprocess_rules = preprocess_rules
        # This parameter is required and cannot be empty when the strategy is BY_SEPARATOR. It matches the entire literal string and does not use regular expressions. This parameter is ignored for other strategies.
        self.separator = separator
        # The saved chunking strategy. AUTO indicates automatic chunking, and BY_SEPARATOR indicates chunking by separator. BY_LENGTH and BY_HEADING are returned only for backward compatibility with historical configurations. Only AUTO and BY_SEPARATOR are accepted when creating or updating configurations in the first phase.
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
            temp_model = main_models.ListAssetsResponseBodyItemsChunkConfigurationPreprocessRules()
            self.preprocess_rules = temp_model.from_map(m.get('preprocessRules'))

        if m.get('separator') is not None:
            self.separator = m.get('separator')

        if m.get('strategy') is not None:
            self.strategy = m.get('strategy')

        return self

class ListAssetsResponseBodyItemsChunkConfigurationPreprocessRules(DaraModel):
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

