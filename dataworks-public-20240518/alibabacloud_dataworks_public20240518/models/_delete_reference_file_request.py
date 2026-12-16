# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DeleteReferenceFileRequest(DaraModel):
    def __init__(
        self,
        file_name: str = None,
        object_id: str = None,
        project_id: int = None,
    ):
        # The name of the resource file in the object, excluding the directory.
        # 
        # This parameter is required.
        self.file_name = file_name
        # The ID of the associated node or workflow.
        # 
        # This parameter is required.
        self.object_id = object_id
        # The ID of the workspace.
        # 
        # This parameter is required.
        self.project_id = project_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.file_name is not None:
            result['FileName'] = self.file_name

        if self.object_id is not None:
            result['ObjectId'] = self.object_id

        if self.project_id is not None:
            result['ProjectId'] = self.project_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('FileName') is not None:
            self.file_name = m.get('FileName')

        if m.get('ObjectId') is not None:
            self.object_id = m.get('ObjectId')

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        return self

