# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_agentcore20260804 import models as main_models
from darabonba.model import DaraModel

class ListAgentFileEntriesResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        http_status_code: int = None,
        items: List[main_models.ListAgentFileEntriesResponseBodyItems] = None,
        max_results: int = None,
        message: str = None,
        next_token: str = None,
        request_id: str = None,
        success: bool = None,
        total_count: int = None,
    ):
        # The business result code.
        self.code = code
        # The HTTP status code returned by the operation.
        self.http_status_code = http_status_code
        # The items on the current page that meet the conditions, including only the direct children of the current directory.
        self.items = items
        # The actual number of items per page.
        self.max_results = max_results
        # The result description of the call.
        self.message = message
        # The token for the next page. This parameter is empty for the last page.
        self.next_token = next_token
        # The unique identifier of the request, which can be used to locate the call record.
        self.request_id = request_id
        # Indicates whether the call was successful.
        self.success = success
        # The total number of direct children in the current directory that meet the filter conditions.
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
                temp_model = main_models.ListAgentFileEntriesResponseBodyItems()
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

class ListAgentFileEntriesResponseBodyItems(DaraModel):
    def __init__(
        self,
        kind: str = None,
        last_modified: str = None,
        name: str = None,
        path: str = None,
        previewable: bool = None,
        size_bytes: int = None,
    ):
        # The item type. Valid values:
        # - FILE: File.
        # - DIRECTORY: Directory.
        self.kind = kind
        # The time when the item was last modified, in RFC 3339 format.
        self.last_modified = last_modified
        # The display name of the item.
        self.name = name
        # The path of the item in the selected file space. Directory paths end with /.
        self.path = path
        # Specifies whether the file supports text preview.
        self.previewable = previewable
        # The size of the file, in bytes.
        self.size_bytes = size_bytes

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.kind is not None:
            result['kind'] = self.kind

        if self.last_modified is not None:
            result['lastModified'] = self.last_modified

        if self.name is not None:
            result['name'] = self.name

        if self.path is not None:
            result['path'] = self.path

        if self.previewable is not None:
            result['previewable'] = self.previewable

        if self.size_bytes is not None:
            result['sizeBytes'] = self.size_bytes

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('kind') is not None:
            self.kind = m.get('kind')

        if m.get('lastModified') is not None:
            self.last_modified = m.get('lastModified')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('path') is not None:
            self.path = m.get('path')

        if m.get('previewable') is not None:
            self.previewable = m.get('previewable')

        if m.get('sizeBytes') is not None:
            self.size_bytes = m.get('sizeBytes')

        return self

