# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateFolderRequest(DaraModel):
    def __init__(
        self,
        folder_path: str = None,
        project_id: int = None,
        project_identifier: str = None,
    ):
        # The full path of the folder to be created, separated by forward slashes (`/`). When you create a subfolder under a category directory in a business flow, you can call the `ListFolders` operation of the same version to query existing directories in the same workspace. Use the returned `Data.Folders[].FolderPath` as the parent directory path, and append a forward slash (`/`) and the new folder name. Example: `Business_process/System_Data/MaxCompute/import_layer`.
        # 
        # This parameter is required.
        self.folder_path = folder_path
        # The ID of the DataWorks workspace. You can log on to the DataWorks console and go to the Workspace Management page to obtain the workspace ID. You must specify either this parameter or the **ProjectIdentifier** parameter to determine the DataWorks workspace for the API call.
        self.project_id = project_id
        # The name of the DataWorks workspace. You can log on to the DataWorks console and go to the Workspace Management page to obtain the workspace name. You must specify either this parameter or the **ProjectId** parameter to determine the DataWorks workspace for the API call.
        self.project_identifier = project_identifier

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.folder_path is not None:
            result['FolderPath'] = self.folder_path

        if self.project_id is not None:
            result['ProjectId'] = self.project_id

        if self.project_identifier is not None:
            result['ProjectIdentifier'] = self.project_identifier

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('FolderPath') is not None:
            self.folder_path = m.get('FolderPath')

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        if m.get('ProjectIdentifier') is not None:
            self.project_identifier = m.get('ProjectIdentifier')

        return self

