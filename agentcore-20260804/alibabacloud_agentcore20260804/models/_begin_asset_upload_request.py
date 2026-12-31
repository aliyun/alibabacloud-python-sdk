# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_agentcore20260804 import models as main_models
from darabonba.model import DaraModel

class BeginAssetUploadRequest(DaraModel):
    def __init__(
        self,
        body: main_models.BeginAssetUploadRequestBody = None,
        client_token: str = None,
    ):
        # Creates or reuses an asset upload session. The file cannot be empty. In a standard platform library, the maximum size of a document, including embedded images, is 150 MiB. The maximum size of a standalone uploaded image, audio, or video is 1 GiB.
        # 
        # This parameter is required.
        self.body = body
        # Optional. If provided, it must be a non-blank string with a maximum length of 128 characters. It is idempotent only for the token saved by the most recent Begin operation for this asset. Subsequent Begin operations, including requests that omit the clientToken, replace the most recent request token. When a match occurs, the same canonicalized request must be used, including the sourceETag. Otherwise, an idempotency conflict is returned. If not provided, it is processed as a new upload intent, and idempotency across request retries is not guaranteed. If the assetId is also not specified, a new asset is created for each request. This is independent of source version deduplication. When an old token replaced by a subsequent Begin operation arrives again, it is processed as a new intent. To overwrite an existing asset, overwrite must be set to true. The current session can be reused according to the sourceETag rules when a stable assetId is specified.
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
            temp_model = main_models.BeginAssetUploadRequestBody()
            self.body = temp_model.from_map(m.get('body'))

        if m.get('clientToken') is not None:
            self.client_token = m.get('clientToken')

        return self

class BeginAssetUploadRequestBody(DaraModel):
    def __init__(
        self,
        asset_id: str = None,
        chunk_configuration: main_models.BeginAssetUploadRequestBodyChunkConfiguration = None,
        content_type: str = None,
        file_name: str = None,
        metadata: List[main_models.BeginAssetUploadRequestBodyMetadata] = None,
        overwrite: bool = None,
        source_etag: str = None,
        source_modified_time: int = None,
        source_uri: str = None,
    ):
        # The optional stable asset identifier, restricted to the current tenant, workspace, and knowledge base. If the assetId is not specified but the clientToken is provided, it is stably derived based on the full resource scope and the clientToken. If neither is provided, a new asset is created for each request. When specifying an existing asset and starting a new session, overwrite must be set to true. Source version deduplication also requires a stable assetId and overwrite set to true.
        self.asset_id = asset_id
        # The chunking policy snapshot that takes effect only for the current asset content. If omitted, the default configurations of the knowledge base are used. The maxChunkSize is measured in characters, ranging from 1 to 6,000. In the first phase, only AUTO and BY_SEPARATOR are supported. For other limits, see KnowledgeBaseChunkConfigurationInput.
        self.chunk_configuration = chunk_configuration
        # The optional MIME type of the original file. If omitted, the platform infers it based on the fileName. The valid type is returned through the response contentType and signed headers. The Content-Type must be carried as-is during upload. CompleteAssetUpload then verifies it against the OSS object.
        self.content_type = content_type
        # The file name of the original file, with a maximum length of 255 characters. It must not contain OSS paths controlled by the client.
        # 
        # This parameter is required.
        self.file_name = file_name
        # The asset-level metadata key-value pairs. Only fields declared in the metadataSchema are allowed. The value is represented as a string and validated according to the field type. If the value is omitted, null, or an empty string, it is considered not provided and is automatically populated with fixed values or system variables in the schema. Explicit client overrides of fixed value or system variable fields are rejected by the backend.
        self.metadata = metadata
        # Specifies whether to overwrite an existing asset. Default value: false. A value of true authorizes overwriting the same assetId but does not force re-importing. If the sourceETag deduplication conditions are met, the current session is reused. Otherwise, a new upload session and processing generation are created. The old published results remain available until the new results are successfully processed. The OSS objects of the old session are not overwritten in place.
        self.overwrite = overwrite
        # The optional opaque version tag of the upstream source, with a maximum length of 1,024 characters. If not null, it must not be an empty string or contain only whitespace, which is validated by the backend. For OSS sources, use the source object ETag. For Lark sources, you can use the millisecond update time string. It is only used for source version equality checks, not compared with the target OSS object ETag, and not used for version sorting. The current session can be reused when a stable assetId is specified, overwrite is set to true, and the source identity, version, import parameters, and valid processing configurations remain unchanged. Providing the clientToken does not affect this rule. If explicitly provided and matching the most recent clientToken, the full canonicalized request must still be identical. Source version deduplication is not enabled when the sourceETag is not provided.
        self.source_etag = source_etag
        # The optional last modification time of the upstream source system in epoch milliseconds. It is declared by the client and not verified by the system. It is used for the SOURCE_MODIFIED_TIME system variable. If not provided, the variable is empty. It is maintained by the system during event stream import.
        self.source_modified_time = source_modified_time
        # The optional upstream source of the original file, with a maximum length of 1,024 characters. It is declared by the client and not verified by the system. It is used for the SOURCE_URI system variable. If not provided, the variable is empty. It is maintained by the system during event stream import.
        self.source_uri = source_uri

    def validate(self):
        if self.chunk_configuration:
            self.chunk_configuration.validate()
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

        if self.content_type is not None:
            result['contentType'] = self.content_type

        if self.file_name is not None:
            result['fileName'] = self.file_name

        result['metadata'] = []
        if self.metadata is not None:
            for k1 in self.metadata:
                result['metadata'].append(k1.to_map() if k1 else None)

        if self.overwrite is not None:
            result['overwrite'] = self.overwrite

        if self.source_etag is not None:
            result['sourceETag'] = self.source_etag

        if self.source_modified_time is not None:
            result['sourceModifiedTime'] = self.source_modified_time

        if self.source_uri is not None:
            result['sourceUri'] = self.source_uri

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('assetId') is not None:
            self.asset_id = m.get('assetId')

        if m.get('chunkConfiguration') is not None:
            temp_model = main_models.BeginAssetUploadRequestBodyChunkConfiguration()
            self.chunk_configuration = temp_model.from_map(m.get('chunkConfiguration'))

        if m.get('contentType') is not None:
            self.content_type = m.get('contentType')

        if m.get('fileName') is not None:
            self.file_name = m.get('fileName')

        self.metadata = []
        if m.get('metadata') is not None:
            for k1 in m.get('metadata'):
                temp_model = main_models.BeginAssetUploadRequestBodyMetadata()
                self.metadata.append(temp_model.from_map(k1))

        if m.get('overwrite') is not None:
            self.overwrite = m.get('overwrite')

        if m.get('sourceETag') is not None:
            self.source_etag = m.get('sourceETag')

        if m.get('sourceModifiedTime') is not None:
            self.source_modified_time = m.get('sourceModifiedTime')

        if m.get('sourceUri') is not None:
            self.source_uri = m.get('sourceUri')

        return self

class BeginAssetUploadRequestBodyMetadata(DaraModel):
    def __init__(
        self,
        key: str = None,
        value: str = None,
    ):
        # The field name declared in the metadataSchema. It must not be duplicated in the same request. Fixed value and system variable fields are generated by the server and do not accept client overrides.
        # 
        # This parameter is required.
        self.key = key
        # The string parsed according to the schema type. If omitted or empty during upload, it indicates no value is assigned and is populated by the schema. In UpdateAsset, an omitted, null, or empty string indicates the deletion of the key, and unsubmitted keys remain unchanged. DATETIME accepts ISO 8601 with time zone, yyyy-MM-dd HH:mm:ss, or yyyy-MM-dd.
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

class BeginAssetUploadRequestBodyChunkConfiguration(DaraModel):
    def __init__(
        self,
        heading_level: int = None,
        max_chunk_size: int = None,
        overlap_size: int = None,
        preprocess_rules: main_models.BeginAssetUploadRequestBodyChunkConfigurationPreprocessRules = None,
        separator: str = None,
        strategy: str = None,
    ):
        # Required for BY_HEADING, with a range of 1 to 6. Headings at or below this level are used as boundaries. Deeper headings are kept in the body text. Overlong sections fall back to paragraphs or sentences. Documents without headings fall back to intelligent chunking. Ignored for other strategies and validated by the backend according to the strategy.
        self.heading_level = heading_level
        # Ranges from 1 to 6,000 characters. It follows the character length metric of EB and is not the token count. If omitted, the server default value is used.
        self.max_chunk_size = max_chunk_size
        # Takes effect only for BY_LENGTH. The unit is characters, and the default value is 0. The valid value must be greater than or equal to 0 and less than the valid maxChunkSize. The length after overlapping must not exceed the maximum chunk size. Ignored for other strategies and validated by the backend according to the strategy.
        self.overlap_size = overlap_size
        # The text preprocessing rules before chunking.
        self.preprocess_rules = preprocess_rules
        # Required and non-empty for BY_SEPARATOR. It matches the literal string as a whole without using regular expressions. Ignored for other strategies.
        self.separator = separator
        # The saved chunking strategy. AUTO indicates automatic chunking, and BY_SEPARATOR indicates chunking by separator. BY_LENGTH and BY_HEADING are returned only for historical configuration compatibility. In the first phase, only AUTO and BY_SEPARATOR are accepted when creating or updating configurations.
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
            temp_model = main_models.BeginAssetUploadRequestBodyChunkConfigurationPreprocessRules()
            self.preprocess_rules = temp_model.from_map(m.get('preprocessRules'))

        if m.get('separator') is not None:
            self.separator = m.get('separator')

        if m.get('strategy') is not None:
            self.strategy = m.get('strategy')

        return self

class BeginAssetUploadRequestBodyChunkConfigurationPreprocessRules(DaraModel):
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

