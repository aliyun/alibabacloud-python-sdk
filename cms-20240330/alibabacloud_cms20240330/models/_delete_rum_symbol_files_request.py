# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class DeleteRumSymbolFilesRequest(DaraModel):
    def __init__(
        self,
        file_paths: List[str] = None,
        service_id: str = None,
        workspace: str = None,
    ):
        # The list of object paths of the symbol files to be deleted. This parameter is required and cannot be an empty array. Set the value to the artifactPath returned by GetRumSymbolFiles. A maximum of 1,000 paths are supported per call. Only user-uploaded symbol files under the current application can be deleted. System symbol files cannot be deleted.
        # 
        # This parameter is required.
        self.file_paths = file_paths
        # The ID of the RUM application service.
        # 
        # This parameter is required.
        self.service_id = service_id
        # The name of the workspace.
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
        if self.file_paths is not None:
            result['filePaths'] = self.file_paths

        if self.service_id is not None:
            result['serviceId'] = self.service_id

        if self.workspace is not None:
            result['workspace'] = self.workspace

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('filePaths') is not None:
            self.file_paths = m.get('filePaths')

        if m.get('serviceId') is not None:
            self.service_id = m.get('serviceId')

        if m.get('workspace') is not None:
            self.workspace = m.get('workspace')

        return self

