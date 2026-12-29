# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_agentcore20260804 import models as main_models
from darabonba.model import DaraModel

class UpdateAssetRequest(DaraModel):
    def __init__(
        self,
        body: main_models.UpdateAssetRequestBody = None,
    ):
        # At least one of name, enabled, metadata, or chunkConfiguration must be provided.
        # 
        # This parameter is required.
        self.body = body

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

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('body') is not None:
            temp_model = main_models.UpdateAssetRequestBody()
            self.body = temp_model.from_map(m.get('body'))

        return self

class UpdateAssetRequestBody(DaraModel):
    def __init__(
        self,
        chunk_configuration: main_models.UpdateAssetRequestBodyChunkConfiguration = None,
        enabled: bool = None,
        metadata: List[main_models.UpdateAssetRequestBodyMetadata] = None,
        name: str = None,
    ):
        # In the first phase, only AUTO and BY_SEPARATOR are supported. The maxChunkSize ranges from 1 to 6,000 characters. In the UPLOADING state, only the configuration snapshot is updated and used after the upload is confirmed. In the COMPLETED state, the asset is asynchronously reparsed, chunked, and vectorized according to the new policy. Rebuilding chunks overwrites manual text and start/stop modifications. The FAILED state does not support retries. The PENDING, PROCESSING, DELETING, and DELETED states also return InvalidAssetState. Before asynchronous processing succeeds and conditional publication occurs, old results must still pass validation for current permissions, enabled status, and deletion status. If enabled=false is set in the same request, regular reading is stopped immediately.
        self.chunk_configuration = chunk_configuration
        # Specifies whether the asset is enabled. If set to false, the asset is not included in regular viewing, retrieval, and downloading.
        self.enabled = enabled
        # Only fields declared in metadataSchema are allowed. Fields are incrementally merged by key, and unprovided keys are retained. If a value is omitted, null, or an empty string, the key is deleted. An empty array does not modify any keys. Fixed value or system variable fields cannot be overwritten or deleted by customers, and the backend rejects such modifications. Changes that affect retrieval projections are published with the new generation. Before publication, old results are still validated against current permissions, enabled status, and deletion status. If submitted together with chunkConfiguration, the new chunks use the merged metadata.
        self.metadata = metadata
        # The updated display name. The maximum length is 255 characters. The original content is not changed.
        self.name = name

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
        if self.chunk_configuration is not None:
            result['chunkConfiguration'] = self.chunk_configuration.to_map()

        if self.enabled is not None:
            result['enabled'] = self.enabled

        result['metadata'] = []
        if self.metadata is not None:
            for k1 in self.metadata:
                result['metadata'].append(k1.to_map() if k1 else None)

        if self.name is not None:
            result['name'] = self.name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('chunkConfiguration') is not None:
            temp_model = main_models.UpdateAssetRequestBodyChunkConfiguration()
            self.chunk_configuration = temp_model.from_map(m.get('chunkConfiguration'))

        if m.get('enabled') is not None:
            self.enabled = m.get('enabled')

        self.metadata = []
        if m.get('metadata') is not None:
            for k1 in m.get('metadata'):
                temp_model = main_models.UpdateAssetRequestBodyMetadata()
                self.metadata.append(temp_model.from_map(k1))

        if m.get('name') is not None:
            self.name = m.get('name')

        return self

class UpdateAssetRequestBodyMetadata(DaraModel):
    def __init__(
        self,
        key: str = None,
        value: str = None,
    ):
        # The name of the field declared in metadataSchema. The field name must be unique within the same request. Fixed value and system variable fields are generated by the server and cannot be overwritten by customers.
        # 
        # This parameter is required.
        self.key = key
        # The string parsed according to the schema type. If omitted or empty during upload, it indicates no value is assigned and is populated by the schema. In UpdateAsset, if omitted, null, or an empty string, the key is deleted. Unsubmitted keys remain unchanged. For DATETIME, ISO 8601 with time zone, yyyy-MM-dd HH:mm:ss, or yyyy-MM-dd is accepted.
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

class UpdateAssetRequestBodyChunkConfiguration(DaraModel):
    def __init__(
        self,
        heading_level: int = None,
        max_chunk_size: int = None,
        overlap_size: int = None,
        preprocess_rules: main_models.UpdateAssetRequestBodyChunkConfigurationPreprocessRules = None,
        separator: str = None,
        strategy: str = None,
    ):
        # Required for BY_HEADING, with a range of 1 to 6. Headings at or above this level are used as boundaries. Deeper headings are retained in the text. Overlong sections fall back to paragraph or sentence splitting. Documents without headings fall back to intelligent splitting. Ignored for other strategies and validated by the backend according to the strategy.
        self.heading_level = heading_level
        # Ranges from 1 to 6,000 characters. Uses the character length metric of EB, not the token count. If omitted, the server default value is used.
        self.max_chunk_size = max_chunk_size
        # Takes effect only for BY_LENGTH. The unit is characters, and the default value is 0. The valid value must be greater than or equal to 0 and less than the valid maxChunkSize. The length after overlapping must not exceed the maximum chunk size. Ignored for other strategies and validated by the backend according to the strategy.
        self.overlap_size = overlap_size
        # The text preprocessing rules before chunking.
        self.preprocess_rules = preprocess_rules
        # Required and non-empty for BY_SEPARATOR. Matches the literal string as a whole without using regular expressions. Ignored for other strategies.
        self.separator = separator
        # Returns the saved chunking strategy. AUTO indicates automatic chunking, and BY_SEPARATOR indicates delimiter-based chunking. BY_LENGTH and BY_HEADING are returned only for compatibility with historical configurations. When creating or updating a configuration, only AUTO and BY_SEPARATOR are accepted in the first phase.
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
            temp_model = main_models.UpdateAssetRequestBodyChunkConfigurationPreprocessRules()
            self.preprocess_rules = temp_model.from_map(m.get('preprocessRules'))

        if m.get('separator') is not None:
            self.separator = m.get('separator')

        if m.get('strategy') is not None:
            self.strategy = m.get('strategy')

        return self

class UpdateAssetRequestBodyChunkConfigurationPreprocessRules(DaraModel):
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

