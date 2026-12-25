# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_agentcore20260804 import models as main_models
from darabonba.model import DaraModel

class UpdateAssetResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.UpdateAssetResponseBodyData = None,
        http_status_code: int = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The stable result code.
        self.code = code
        # The management attributes, chunking configuration snapshot, and processing status. Metadata is returned based on the effective view. Patches that affect retrieval return the previous effective values until asynchronous publishing is complete. Acceptance does not indicate that the new result is published. Poll the status in GetAsset until it reaches COMPLETED or FAILED. For the cause of failure, refer to lastError.
        self.data = data
        # The actual HTTP status code.
        self.http_status_code = http_status_code
        # The description of the data masking result.
        self.message = message
        # The request ID.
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
            temp_model = main_models.UpdateAssetResponseBodyData()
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

class UpdateAssetResponseBodyData(DaraModel):
    def __init__(
        self,
        asset_id: str = None,
        audio_chunk_count: int = None,
        chunk_configuration: main_models.UpdateAssetResponseBodyDataChunkConfiguration = None,
        chunk_count: int = None,
        content_type: str = None,
        created_at: str = None,
        duration_ms: int = None,
        enabled: bool = None,
        file_name: str = None,
        image_chunk_count: int = None,
        knowledge_base_id: str = None,
        last_error: main_models.UpdateAssetResponseBodyDataLastError = None,
        metadata: List[main_models.UpdateAssetResponseBodyDataMetadata] = None,
        name: str = None,
        published_result_available: bool = None,
        size_bytes: int = None,
        source_modified_time: int = None,
        source_type: str = None,
        source_uri: str = None,
        status: str = None,
        tags: List[str] = None,
        updated_at: str = None,
        video_chunk_count: int = None,
        workspace_id: str = None,
    ):
        # The stable ID of the asset. You can specify this ID when creating an asset. If assetId is not specified but clientToken is provided, the platform stably derives the ID based on the resource scope and clientToken. If neither is provided, a new asset is created for each request. Setting overwrite=true allows you to register a new upload session for the same asset, and the previously published version continues to be used until the new result is published.
        self.asset_id = asset_id
        # The number of currently published audio chunks.
        self.audio_chunk_count = audio_chunk_count
        # The effective chunking configuration used for the current asset processing. Explicitly uploaded configurations take precedence over the knowledge base default values. Subsequent modifications to the knowledge base configuration do not change this snapshot.
        self.chunk_configuration = chunk_configuration
        # The total number of chunks in the currently published result. This value is 0 before the first publishing. During re-chunking or editing, the count still reflects the published result.
        self.chunk_count = chunk_count
        # The MIME type of the uploaded original file for the asset.
        self.content_type = content_type
        # The time in ISO 8601 UTC format.
        self.created_at = created_at
        # The total duration of the audio or video in milliseconds.
        self.duration_ms = duration_ms
        # Indicates whether the asset is enabled. If disabled, the asset is excluded from normal viewing, retrieval, and downloading. Management APIs remain subject to management permissions.
        self.enabled = enabled
        # The file name of the currently uploaded original file. Modifying the display name does not change this value.
        self.file_name = file_name
        # The number of chunks for standalone images and document-embedded images in the currently published result. This value is 0 when no images are published.
        self.image_chunk_count = image_chunk_count
        # The knowledge base to which the asset belongs.
        self.knowledge_base_id = knowledge_base_id
        # The data masking error for the current upload or processing. This does not include internal credentials, paths, and run IDs.
        self.last_error = last_error
        # The complete list of effective metadata key-value pairs, including constants and system variable results. Patches involving retrieval projections do not overwrite previous effective values until new results are published.
        self.metadata = metadata
        # The display name of the asset. By default, the uploaded file name is used. You can modify the display name by calling UpdateAsset.
        self.name = name
        # Indicates whether the published result is available. This value is true if a published version exists and the asset is neither disabled nor deleted. This value may still be true if re-chunking or editing fails, and is false if the first processing fails.
        self.published_result_available = published_result_available
        # The size of the current original file in bytes. This value is not returned before the upload is confirmed. After confirmation, the actual size verified by the OSS HEAD request is returned.
        self.size_bytes = size_bytes
        # The last modification time of the source file in UTC epoch milliseconds. This value is not returned if it is not provided.
        self.source_modified_time = source_modified_time
        # The import channel of the asset, such as UPLOAD or OSS. This is recorded by the platform based on the trusted access path and is not used to grant access permissions.
        self.source_type = source_type
        # The URI of the original source. This is used only for tracing, does not authorize downloads, and does not trigger server-side fetching.
        self.source_uri = source_uri
        # The current upload or processing status of the document. Poll GetAsset for upload, rebuild, and chunk text editing operations. PENDING indicates waiting for processing, PROCESSING indicates processing in progress, COMPLETED indicates that publishing is complete, and FAILED indicates a final failure with the cause returned in lastError. This does not represent the result of a specific historical request. No readable result is available if the first processing fails. During overwrite upload, rebuild, or editing, and after a failure, the published result remains readable if the enabled and deletion statuses allow it.
        self.status = status
        # The currently published tags of the asset. This is an empty array if no tags are added.
        self.tags = tags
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

        if self.tags is not None:
            result['tags'] = self.tags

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
            temp_model = main_models.UpdateAssetResponseBodyDataChunkConfiguration()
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
            temp_model = main_models.UpdateAssetResponseBodyDataLastError()
            self.last_error = temp_model.from_map(m.get('lastError'))

        self.metadata = []
        if m.get('metadata') is not None:
            for k1 in m.get('metadata'):
                temp_model = main_models.UpdateAssetResponseBodyDataMetadata()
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

        if m.get('tags') is not None:
            self.tags = m.get('tags')

        if m.get('updatedAt') is not None:
            self.updated_at = m.get('updatedAt')

        if m.get('videoChunkCount') is not None:
            self.video_chunk_count = m.get('videoChunkCount')

        if m.get('workspaceId') is not None:
            self.workspace_id = m.get('workspaceId')

        return self

class UpdateAssetResponseBodyDataMetadata(DaraModel):
    def __init__(
        self,
        key: str = None,
        value: str = None,
    ):
        # The name of the field declared in metadataSchema. The field name must be unique within the same request. Fixed value and system variable fields are generated by the server and cannot be overwritten by customers.
        # 
        # This parameter is required.
        self.key = key
        # The string parsed according to the schema type. If omitted or empty during upload, it indicates that no value is assigned and the field is populated by the schema. In UpdateAsset, if the value is omitted, null, or an empty string, the key is deleted. Unsubmitted keys remain unchanged. For DATETIME, ISO 8601 format with time zone, yyyy-MM-dd HH:mm:ss, or yyyy-MM-dd is accepted.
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

class UpdateAssetResponseBodyDataLastError(DaraModel):
    def __init__(
        self,
        code: str = None,
        message: str = None,
    ):
        # The stable product error code. It does not return internal task identifiers, call stacks, or storage addresses.
        self.code = code
        # The redacted error summary that can be displayed to users.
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

class UpdateAssetResponseBodyDataChunkConfiguration(DaraModel):
    def __init__(
        self,
        heading_level: int = None,
        max_chunk_size: int = None,
        overlap_size: int = None,
        preprocess_rules: main_models.UpdateAssetResponseBodyDataChunkConfigurationPreprocessRules = None,
        separator: str = None,
        strategy: str = None,
    ):
        # Required for the BY_HEADING strategy. The value ranges from 1 to 6. Headings at or above this level are used as boundaries. Deeper headings are retained in the text. Overlong sections fall back to paragraph or sentence chunking. Documents without headings fall back to intelligent chunking. This field is ignored for other strategies and is validated by the backend according to the strategy.
        self.heading_level = heading_level
        # The maximum chunk size ranges from 1 to 6000 characters. This follows the character length metric of EB and is not the number of tokens. If omitted, the server default value is used.
        self.max_chunk_size = max_chunk_size
        # Valid only for the BY_LENGTH strategy. The unit is characters, and the default value is 0. The valid value must be greater than or equal to 0 and less than the valid maxChunkSize. The total length after overlapping must not exceed the maximum chunk size. This field is ignored for other strategies and is validated by the backend according to the strategy.
        self.overlap_size = overlap_size
        # The text preprocessing rules applied before chunking.
        self.preprocess_rules = preprocess_rules
        # Required and non-empty when the strategy is BY_SEPARATOR. The separator is matched as a whole literal string without using regular expressions. This field is ignored for other strategies.
        self.separator = separator
        # The saved chunking strategy. AUTO indicates automatic chunking, and BY_SEPARATOR indicates chunking by separator. BY_LENGTH and BY_HEADING are returned only for compatibility with historical configurations. When creating or updating a configuration in the first phase, only AUTO and BY_SEPARATOR are accepted.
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
            temp_model = main_models.UpdateAssetResponseBodyDataChunkConfigurationPreprocessRules()
            self.preprocess_rules = temp_model.from_map(m.get('preprocessRules'))

        if m.get('separator') is not None:
            self.separator = m.get('separator')

        if m.get('strategy') is not None:
            self.strategy = m.get('strategy')

        return self

class UpdateAssetResponseBodyDataChunkConfigurationPreprocessRules(DaraModel):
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

