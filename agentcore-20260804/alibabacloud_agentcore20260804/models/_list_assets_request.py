# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListAssetsRequest(DaraModel):
    def __init__(
        self,
        file_name_prefix: str = None,
        max_results: int = None,
        next_token: str = None,
        status: str = None,
    ):
        # The prefix of the original file name used for filtering. The maximum length is 255 characters. If this parameter is omitted or an empty string is provided, no filtering is applied.
        self.file_name_prefix = file_name_prefix
        # The maximum number of assets to return per page. The maximum value is 100. If this parameter is omitted or set to 0, the default value 20 is used.
        self.max_results = max_results
        # The opaque nextToken returned in the previous response. It is a composite cursor based on the upload time and assetId, and is bound to the resource scope and filter conditions. Do not pass this parameter for the first request. If you change the resource or filter conditions, start from the first page. Do not parse or modify the token. If a legacy or cross-scope token is used, an InvalidParameter error is returned. In this case, clear the token and query again. Overwriting an upload changes its sorting position, and pagination does not guarantee cross-page snapshots.
        self.next_token = next_token
        # The current processing status used to filter assets. If this parameter is omitted, no filtering is applied. Deleted assets are not included in the list. If the status is set to DELETED, an empty list is returned.
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.file_name_prefix is not None:
            result['fileNamePrefix'] = self.file_name_prefix

        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        if self.status is not None:
            result['status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('fileNamePrefix') is not None:
            self.file_name_prefix = m.get('fileNamePrefix')

        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        if m.get('status') is not None:
            self.status = m.get('status')

        return self

