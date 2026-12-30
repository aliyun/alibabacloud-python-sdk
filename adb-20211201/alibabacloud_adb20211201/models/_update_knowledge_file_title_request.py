# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateKnowledgeFileTitleRequest(DaraModel):
    def __init__(
        self,
        dbcluster_id: str = None,
        file_id: str = None,
        file_location: str = None,
        title: str = None,
    ):
        # The database cluster ID.
        # 
        # This parameter is required.
        self.dbcluster_id = dbcluster_id
        # The file ID. Specify either FileId or FileLocation. You cannot specify both or neither. When you perform operations based on file search results, pass the matched_file_id value.
        self.file_id = file_id
        # The address of the knowledge base document. Specify either FileLocation or FileId. You cannot specify both or neither.
        self.file_location = file_location
        # The file title. This parameter is required. Pass a string to set a custom title. The case of the input is preserved when saved. Pass JSON null to clear the custom title and restore the URL-decoded file name of the record. The title must be 1 to 255 characters in length after leading and trailing spaces are removed. Control characters and line breaks are not allowed. The file name extension can be omitted. If provided, it must match the original file name extension, ignoring case. Version numbers such as V2.0 are not considered file name extensions.
        # 
        # This parameter is required.
        self.title = title

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.dbcluster_id is not None:
            result['DBClusterId'] = self.dbcluster_id

        if self.file_id is not None:
            result['FileId'] = self.file_id

        if self.file_location is not None:
            result['FileLocation'] = self.file_location

        if self.title is not None:
            result['Title'] = self.title

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DBClusterId') is not None:
            self.dbcluster_id = m.get('DBClusterId')

        if m.get('FileId') is not None:
            self.file_id = m.get('FileId')

        if m.get('FileLocation') is not None:
            self.file_location = m.get('FileLocation')

        if m.get('Title') is not None:
            self.title = m.get('Title')

        return self

