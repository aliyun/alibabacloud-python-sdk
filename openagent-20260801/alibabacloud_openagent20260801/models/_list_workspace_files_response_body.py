# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_openagent20260801 import models as main_models
from darabonba.model import DaraModel

class ListWorkspaceFilesResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.ListWorkspaceFilesResponseBodyData = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The list of session workspace files and pagination information.
        # 
        # This parameter is required.
        self.data = data
        # The request ID, which is used to locate and troubleshoot issues.
        # 
        # This parameter is required.
        self.request_id = request_id
        # Indicates whether the request is successful. A value of true indicates success.
        # 
        # This parameter is required.
        self.success = success

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data is not None:
            result['data'] = self.data.to_map()

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.success is not None:
            result['success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('data') is not None:
            temp_model = main_models.ListWorkspaceFilesResponseBodyData()
            self.data = temp_model.from_map(m.get('data'))

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('success') is not None:
            self.success = m.get('success')

        return self

class ListWorkspaceFilesResponseBodyData(DaraModel):
    def __init__(
        self,
        files: List[main_models.ListWorkspaceFilesResponseBodyDataFiles] = None,
        max_results: int = None,
        next_token: str = None,
        session_id: str = None,
    ):
        # The list of workspace file entries.
        self.files = files
        # The maximum number of entries returned on a single page for the current query.
        # 
        # This parameter is required.
        self.max_results = max_results
        # The pagination cursor for the next page. If this parameter is empty or not returned, the last page has been reached.
        self.next_token = next_token
        # The session ID. You can obtain the session ID by calling CreateSession or ListSessions.
        # 
        # This parameter is required.
        self.session_id = session_id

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

        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        if self.session_id is not None:
            result['sessionId'] = self.session_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.files = []
        if m.get('files') is not None:
            for k1 in m.get('files'):
                temp_model = main_models.ListWorkspaceFilesResponseBodyDataFiles()
                self.files.append(temp_model.from_map(k1))

        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        if m.get('sessionId') is not None:
            self.session_id = m.get('sessionId')

        return self

class ListWorkspaceFilesResponseBodyDataFiles(DaraModel):
    def __init__(
        self,
        path: str = None,
        size_bytes: int = None,
        updated_at: str = None,
    ):
        # The relative path of the file in the workspace.
        # 
        # This parameter is required.
        self.path = path
        # The size of the file, in bytes.
        self.size_bytes = size_bytes
        # The last update time of the file, in ISO 8601 format (UTC).
        self.updated_at = updated_at

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.path is not None:
            result['path'] = self.path

        if self.size_bytes is not None:
            result['sizeBytes'] = self.size_bytes

        if self.updated_at is not None:
            result['updatedAt'] = self.updated_at

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('path') is not None:
            self.path = m.get('path')

        if m.get('sizeBytes') is not None:
            self.size_bytes = m.get('sizeBytes')

        if m.get('updatedAt') is not None:
            self.updated_at = m.get('updatedAt')

        return self

