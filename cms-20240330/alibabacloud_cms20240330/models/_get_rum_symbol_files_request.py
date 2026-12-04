# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class GetRumSymbolFilesRequest(DaraModel):
    def __init__(
        self,
        artifact_type: str = None,
        keywords: List[str] = None,
        next_token: str = None,
        page_size: int = None,
        platform: str = None,
        service_id: str = None,
        version: str = None,
        workspace: str = None,
    ):
        # The symbol file type filter. Valid values: map, dsym, txt, so, sym, pdb, and json. This parameter is used for query filtering and has a different value dimension from the fileKind parameter in the upload API GetRumSymbolFileParams. For example, uploading a dsym file (.dSYM.zip) corresponds to artifactType=dsym. Filtering by artifactType is not supported for standard symbol-zip files (.zip).
        self.artifact_type = artifact_type
        # The list of search keywords. You can specify up to 50 keywords to match file names, UUIDs, version numbers, and more.
        self.keywords = keywords
        # The pagination token for a paged query. To query the next page, specify the nextToken value returned in the previous response. The example value is for illustration only and cannot be used for actual queries.
        self.next_token = next_token
        # The number of entries to return on each page. Valid values: 1 to 100. Default value: 20.
        self.page_size = page_size
        # The platform type filter. Valid values: web, miniapp, minigame, uniapp, android, ios, harmonyos, windows, macos, and linux.
        self.platform = platform
        # The service ID of the RUM application. This parameter is required, cannot be an empty string, and must be used together with workspace to locate the application.
        # 
        # This parameter is required.
        self.service_id = service_id
        # The application version filter.
        self.version = version
        # The name of the workspace to which the RUM application belongs. This parameter is required, cannot be an empty string, and must be used together with serviceId to locate the application.
        # 
        # This parameter is required.
        self.workspace = workspace

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.artifact_type is not None:
            result['artifactType'] = self.artifact_type

        if self.keywords is not None:
            result['keywords'] = self.keywords

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        if self.page_size is not None:
            result['pageSize'] = self.page_size

        if self.platform is not None:
            result['platform'] = self.platform

        if self.service_id is not None:
            result['serviceId'] = self.service_id

        if self.version is not None:
            result['version'] = self.version

        if self.workspace is not None:
            result['workspace'] = self.workspace

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('artifactType') is not None:
            self.artifact_type = m.get('artifactType')

        if m.get('keywords') is not None:
            self.keywords = m.get('keywords')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')

        if m.get('platform') is not None:
            self.platform = m.get('platform')

        if m.get('serviceId') is not None:
            self.service_id = m.get('serviceId')

        if m.get('version') is not None:
            self.version = m.get('version')

        if m.get('workspace') is not None:
            self.workspace = m.get('workspace')

        return self

