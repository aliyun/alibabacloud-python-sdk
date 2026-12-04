# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetRumSymbolFileParamsRequest(DaraModel):
    def __init__(
        self,
        debug_id: str = None,
        file_kind: str = None,
        file_name: str = None,
        service_id: str = None,
        version: str = None,
        workspace: str = None,
    ):
        # The debug identifier of the symbol file, such as a UUID or Debug ID. This parameter is required for all file types except dsym.
        self.debug_id = debug_id
        # The type of the file to upload. Valid values: sourcemap (.map), dsym (.dSYM.zip), proguard (.txt), native-symbol (.so), name-cache (.json/.txt), pdb (.pdb), sym (.sym), and symbol-zip (.zip). This parameter is used to apply for upload signature parameters. It differs from the artifactType filter parameter in the GetRumSymbolFiles query operation in terms of value dimensions. Specifically, dsym (.dSYM.zip) is classified as artifactType=dsym during queries. symbol-zip (.zip) is directly uploaded and archived using the original file name, and the current query operation does not support filtering by zip for artifactType.
        # 
        # This parameter is required.
        self.file_kind = file_kind
        # The name of the symbol file to be uploaded. The file name extension must match the fileKind value.
        # 
        # This parameter is required.
        self.file_name = file_name
        # The ID of the RUM application service.
        # 
        # This parameter is required.
        self.service_id = service_id
        # The version of the application.
        # 
        # This parameter is required.
        self.version = version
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
        if self.debug_id is not None:
            result['debugId'] = self.debug_id

        if self.file_kind is not None:
            result['fileKind'] = self.file_kind

        if self.file_name is not None:
            result['fileName'] = self.file_name

        if self.service_id is not None:
            result['serviceId'] = self.service_id

        if self.version is not None:
            result['version'] = self.version

        if self.workspace is not None:
            result['workspace'] = self.workspace

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('debugId') is not None:
            self.debug_id = m.get('debugId')

        if m.get('fileKind') is not None:
            self.file_kind = m.get('fileKind')

        if m.get('fileName') is not None:
            self.file_name = m.get('fileName')

        if m.get('serviceId') is not None:
            self.service_id = m.get('serviceId')

        if m.get('version') is not None:
            self.version = m.get('version')

        if m.get('workspace') is not None:
            self.workspace = m.get('workspace')

        return self

