# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_agentloop20260520 import models as main_models
from darabonba.model import DaraModel

class ListLoopieArtifactsResponseBody(DaraModel):
    def __init__(
        self,
        artifacts: List[main_models.ListLoopieArtifactsResponseBodyArtifacts] = None,
        max_results: int = None,
        next_token: str = None,
        request_id: str = None,
    ):
        # The list of files and subdirectories in the current directory.
        self.artifacts = artifacts
        # The maximum number of files and directories to return per page.
        self.max_results = max_results
        # The pagination token for the next page. If this parameter is not returned or is empty, it indicates that the last page is reached.
        self.next_token = next_token
        # The unique identifier of the request, which is used for troubleshooting.
        self.request_id = request_id

    def validate(self):
        if self.artifacts:
            for v1 in self.artifacts:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['artifacts'] = []
        if self.artifacts is not None:
            for k1 in self.artifacts:
                result['artifacts'].append(k1.to_map() if k1 else None)

        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.artifacts = []
        if m.get('artifacts') is not None:
            for k1 in m.get('artifacts'):
                temp_model = main_models.ListLoopieArtifactsResponseBodyArtifacts()
                self.artifacts.append(temp_model.from_map(k1))

        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

class ListLoopieArtifactsResponseBodyArtifacts(DaraModel):
    def __init__(
        self,
        is_directory: bool = None,
        last_modified: str = None,
        path: str = None,
        size: int = None,
    ):
        # Indicates whether the item is a directory. A value of true indicates a directory, and a value of false indicates a file.
        self.is_directory = is_directory
        # The last modified time of the file. An empty string may be returned for a directory.
        self.last_modified = last_modified
        # The relative path of the file or directory. When downloading a file, pass the file path as the artifactPath parameter.
        self.path = path
        # The size of the file, in bytes.
        self.size = size

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.is_directory is not None:
            result['isDirectory'] = self.is_directory

        if self.last_modified is not None:
            result['lastModified'] = self.last_modified

        if self.path is not None:
            result['path'] = self.path

        if self.size is not None:
            result['size'] = self.size

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('isDirectory') is not None:
            self.is_directory = m.get('isDirectory')

        if m.get('lastModified') is not None:
            self.last_modified = m.get('lastModified')

        if m.get('path') is not None:
            self.path = m.get('path')

        if m.get('size') is not None:
            self.size = m.get('size')

        return self

