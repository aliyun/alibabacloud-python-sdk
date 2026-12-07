# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class FinishAttachmentsUploadTaskRequest(DaraModel):
    def __init__(
        self,
        file_extension: str = None,
        source_name: str = None,
        workspace_path: str = None,
    ):
        # The lowercase file name extension without a leading dot. This value must be the same as the one specified when the upload task is created.
        # 
        # This parameter is required.
        self.file_extension = file_extension
        # The original file name. Include the file extension.
        # 
        # This parameter is required.
        self.source_name = source_name
        # The relative path of the file in the session workspace. This value must be the same as the workspacePath returned when the upload task is created.
        # 
        # This parameter is required.
        self.workspace_path = workspace_path

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.file_extension is not None:
            result['fileExtension'] = self.file_extension

        if self.source_name is not None:
            result['sourceName'] = self.source_name

        if self.workspace_path is not None:
            result['workspacePath'] = self.workspace_path

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('fileExtension') is not None:
            self.file_extension = m.get('fileExtension')

        if m.get('sourceName') is not None:
            self.source_name = m.get('sourceName')

        if m.get('workspacePath') is not None:
            self.workspace_path = m.get('workspacePath')

        return self

