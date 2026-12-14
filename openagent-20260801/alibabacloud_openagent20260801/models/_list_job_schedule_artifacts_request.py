# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListJobScheduleArtifactsRequest(DaraModel):
    def __init__(
        self,
        file_types: str = None,
        keyword: str = None,
        max_results: int = None,
        next_token: str = None,
    ):
        # Filters artifacts by file type. Separate multiple types with commas to form a union. Valid values: image (images), document (documents), spreadsheet (spreadsheets), ppt (presentations), html (web pages), code (code files), and other (others). If this parameter is not specified or is empty, no filtering by type is applied.
        self.file_types = file_types
        # Filters artifacts by a literal substring of the actual file name. The path and source name are not matched. The maximum length is 1,024 characters. If this parameter is not specified or is an empty string, no filtering by file name is applied.
        self.keyword = keyword
        # The maximum number of records to return per page. Valid values: 1 to 100. Default value: 20.
        self.max_results = max_results
        # The pagination cursor. The maximum length is 2,048 characters. Do not specify this parameter for the first query. For subsequent queries, keep the filter conditions unchanged and pass the non-empty nextToken returned in the previous response as is.
        self.next_token = next_token

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.file_types is not None:
            result['fileTypes'] = self.file_types

        if self.keyword is not None:
            result['keyword'] = self.keyword

        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('fileTypes') is not None:
            self.file_types = m.get('fileTypes')

        if m.get('keyword') is not None:
            self.keyword = m.get('keyword')

        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        return self

