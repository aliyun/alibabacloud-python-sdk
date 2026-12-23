# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListLoopieArtifactsRequest(DaraModel):
    def __init__(
        self,
        artifact_path: str = None,
        max_results: int = None,
        next_token: str = None,
    ):
        # The path of the folder to list. You can specify threads/{threadId}/ or upload/ and their subdirectories. The maximum length of the path is 1,024 bytes.
        # 
        # This parameter is required.
        self.artifact_path = artifact_path
        # The maximum number of files and folders to return per page.
        self.max_results = max_results
        # The pagination token. Omit this parameter for the first query. For subsequent queries in the same folder, pass the nextToken value from the previous response.
        self.next_token = next_token

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.artifact_path is not None:
            result['artifactPath'] = self.artifact_path

        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('artifactPath') is not None:
            self.artifact_path = m.get('artifactPath')

        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        return self

