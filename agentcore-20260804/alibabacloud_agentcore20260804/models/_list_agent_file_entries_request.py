# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListAgentFileEntriesRequest(DaraModel):
    def __init__(
        self,
        directory: str = None,
        keyword: str = None,
        kind: str = None,
        max_results: int = None,
        next_token: str = None,
        service_endpoint_id: str = None,
        skip: int = None,
    ):
        # The path of the parent directory in the selected file space. The root directory is /, and subdirectories end with /. If omitted, items are listed from the root directory.
        self.directory = directory
        # Filters the current directory by item name. If omitted, all direct children are listed.
        self.keyword = keyword
        # The item type. Valid values:
        # - FILE: File.
        # - DIRECTORY: Directory.
        # If omitted, both files and directories are listed.
        self.kind = kind
        # The maximum number of items to return in a single request. If omitted or set to 0, the value defaults to 20. If the value exceeds 100, it is capped at 100. Negative values are invalid.
        self.max_results = max_results
        # The pagination token. Omit this parameter for the first request. For subsequent requests, pass the token exactly as returned. The directory, keyword, and type must remain consistent.
        self.next_token = next_token
        # The optional service endpoint ID. If omitted, the workspace of the current agent is selected. If specified, the file space of the endpoint is selected. The pagination token applies only to the original space.
        self.service_endpoint_id = service_endpoint_id
        # The number of matched items to skip. Default value: 0. If a token is specified, items are skipped starting from the position of the token.
        self.skip = skip

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.directory is not None:
            result['directory'] = self.directory

        if self.keyword is not None:
            result['keyword'] = self.keyword

        if self.kind is not None:
            result['kind'] = self.kind

        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        if self.service_endpoint_id is not None:
            result['serviceEndpointId'] = self.service_endpoint_id

        if self.skip is not None:
            result['skip'] = self.skip

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('directory') is not None:
            self.directory = m.get('directory')

        if m.get('keyword') is not None:
            self.keyword = m.get('keyword')

        if m.get('kind') is not None:
            self.kind = m.get('kind')

        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        if m.get('serviceEndpointId') is not None:
            self.service_endpoint_id = m.get('serviceEndpointId')

        if m.get('skip') is not None:
            self.skip = m.get('skip')

        return self

