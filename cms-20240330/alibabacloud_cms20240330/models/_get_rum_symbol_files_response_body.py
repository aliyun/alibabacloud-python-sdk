# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class GetRumSymbolFilesResponseBody(DaraModel):
    def __init__(
        self,
        files: List[main_models.GetRumSymbolFilesResponseBodyFiles] = None,
        has_more: bool = None,
        next_token: str = None,
        page_size: int = None,
        request_id: str = None,
    ):
        # The list of symbol files.
        self.files = files
        # Indicates whether more data is available.
        self.has_more = has_more
        # The pagination token for the next page. The example value is for illustration only and cannot be used for actual queries. To query the next page, use the actual value returned in the response.
        self.next_token = next_token
        # The number of entries returned on the current page.
        self.page_size = page_size
        # The request ID.
        self.request_id = request_id

    def validate(self):
        if self.files:
            for v1 in self.files:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['files'] = []
        if self.files is not None:
            for k1 in self.files:
                result['files'].append(k1.to_map() if k1 else None)

        if self.has_more is not None:
            result['hasMore'] = self.has_more

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        if self.page_size is not None:
            result['pageSize'] = self.page_size

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.files = []
        if m.get('files') is not None:
            for k1 in m.get('files'):
                temp_model = main_models.GetRumSymbolFilesResponseBodyFiles()
                self.files.append(temp_model.from_map(k1))

        if m.get('hasMore') is not None:
            self.has_more = m.get('hasMore')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

class GetRumSymbolFilesResponseBodyFiles(DaraModel):
    def __init__(
        self,
        artifact_path: str = None,
        artifact_type: str = None,
        file_name: str = None,
        matched_keywords: List[str] = None,
        platform: str = None,
        size: int = None,
        source: str = None,
        update_time: int = None,
        uuid: str = None,
        version: str = None,
    ):
        # The object path of the symbol file.
        self.artifact_path = artifact_path
        # The type of the symbol file.
        self.artifact_type = artifact_type
        # The name of the symbol file.
        self.file_name = file_name
        # The list of matched search keywords.
        self.matched_keywords = matched_keywords
        # The platform type to which the symbol file belongs.
        self.platform = platform
        # The size of the file in bytes.
        self.size = size
        # The source of the symbol file. The current query API returns only symbol files uploaded by users, which is fixed to user. The value system is reserved for platform internal system symbol sources.
        self.source = source
        # The timestamp when the file was last updated, in milliseconds.
        self.update_time = update_time
        # The UUID or Debug ID of the symbol file.
        self.uuid = uuid
        # The associated application version number.
        self.version = version

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.artifact_path is not None:
            result['artifactPath'] = self.artifact_path

        if self.artifact_type is not None:
            result['artifactType'] = self.artifact_type

        if self.file_name is not None:
            result['fileName'] = self.file_name

        if self.matched_keywords is not None:
            result['matchedKeywords'] = self.matched_keywords

        if self.platform is not None:
            result['platform'] = self.platform

        if self.size is not None:
            result['size'] = self.size

        if self.source is not None:
            result['source'] = self.source

        if self.update_time is not None:
            result['updateTime'] = self.update_time

        if self.uuid is not None:
            result['uuid'] = self.uuid

        if self.version is not None:
            result['version'] = self.version

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('artifactPath') is not None:
            self.artifact_path = m.get('artifactPath')

        if m.get('artifactType') is not None:
            self.artifact_type = m.get('artifactType')

        if m.get('fileName') is not None:
            self.file_name = m.get('fileName')

        if m.get('matchedKeywords') is not None:
            self.matched_keywords = m.get('matchedKeywords')

        if m.get('platform') is not None:
            self.platform = m.get('platform')

        if m.get('size') is not None:
            self.size = m.get('size')

        if m.get('source') is not None:
            self.source = m.get('source')

        if m.get('updateTime') is not None:
            self.update_time = m.get('updateTime')

        if m.get('uuid') is not None:
            self.uuid = m.get('uuid')

        if m.get('version') is not None:
            self.version = m.get('version')

        return self

