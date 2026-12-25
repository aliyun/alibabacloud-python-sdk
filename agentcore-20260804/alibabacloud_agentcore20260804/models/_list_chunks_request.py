# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListChunksRequest(DaraModel):
    def __init__(
        self,
        asset_id: str = None,
        chunk_type: str = None,
        enabled: bool = None,
        keyword: str = None,
        max_results: int = None,
        next_token: str = None,
    ):
        # Optional. If specified, only chunks of the current published generation for this asset are queried. If omitted, the entire knowledge base is queried.
        self.asset_id = asset_id
        # If omitted, all chunk types supported by the knowledge base are returned. For plain text knowledge bases, only TEXT is returned. Valid values: TEXT, IMAGE, AUDIO, and VIDEO. Keep this parameter unchanged during pagination.
        self.chunk_type = chunk_type
        # Specifies whether to filter by enabled status. If set to true, only enabled chunks are queried. If set to false, only disabled chunks are queried. If omitted, chunks are not filtered by enabled status.
        self.enabled = enabled
        # Filters chunks by content keywords. The maximum length is 1,024 characters. This parameter is allowed only when assetId is specified. Otherwise, an InvalidParameter error is returned.
        self.keyword = keyword
        # Valid values: 0 to 100. If this parameter is omitted or set to 0, the default value 20 is used.
        self.max_results = max_results
        # The nextToken returned in the previous response. It is bound to the tenant, workspace, knowledge base, filter conditions, and sorting order, and cannot be reused across different scopes. If assetId is specified, it is also bound to the current publish result. If the publish result changes, a VersionConflict (409) error is returned. Cross-asset pagination is sorted by assetId and chunkSeq, and a full-knowledge-base snapshot is not guaranteed.
        self.next_token = next_token

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.asset_id is not None:
            result['assetId'] = self.asset_id

        if self.chunk_type is not None:
            result['chunkType'] = self.chunk_type

        if self.enabled is not None:
            result['enabled'] = self.enabled

        if self.keyword is not None:
            result['keyword'] = self.keyword

        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('assetId') is not None:
            self.asset_id = m.get('assetId')

        if m.get('chunkType') is not None:
            self.chunk_type = m.get('chunkType')

        if m.get('enabled') is not None:
            self.enabled = m.get('enabled')

        if m.get('keyword') is not None:
            self.keyword = m.get('keyword')

        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        return self

