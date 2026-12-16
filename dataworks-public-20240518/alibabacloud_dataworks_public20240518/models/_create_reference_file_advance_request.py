# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import BinaryIO

from darabonba.model import DaraModel

class CreateReferenceFileAdvanceRequest(DaraModel):
    def __init__(
        self,
        client_token: str = None,
        file_name: str = None,
        object_id: str = None,
        project_id: int = None,
        resource_file_object: BinaryIO = None,
    ):
        # The client request identifier.
        self.client_token = client_token
        # The name of the reference file in the object, excluding the directory.
        # 
        # This parameter is required.
        self.file_name = file_name
        # The ID of the node or workflow.
        # 
        # This parameter is required.
        self.object_id = object_id
        # The ID of the workspace.
        # 
        # This parameter is required.
        self.project_id = project_id
        # The reference file. The file is uploaded by using POP file transfer. The maximum size is 10 MiB.
        # 
        # This parameter is required.
        self.resource_file_object = resource_file_object

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.file_name is not None:
            result['FileName'] = self.file_name

        if self.object_id is not None:
            result['ObjectId'] = self.object_id

        if self.project_id is not None:
            result['ProjectId'] = self.project_id

        if self.resource_file_object is not None:
            result['ResourceFile'] = self.resource_file_object

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('FileName') is not None:
            self.file_name = m.get('FileName')

        if m.get('ObjectId') is not None:
            self.object_id = m.get('ObjectId')

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        if m.get('ResourceFile') is not None:
            self.resource_file_object = m.get('ResourceFile')

        return self

