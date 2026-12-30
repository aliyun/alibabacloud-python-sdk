# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ForkKnowledgeFileRequest(DaraModel):
    def __init__(
        self,
        dbcluster_id: str = None,
        file_id: str = None,
        file_location: str = None,
        tags: str = None,
        upload_user: str = None,
    ):
        # The ID of the ADB instance.
        # 
        # This parameter is required.
        self.dbcluster_id = dbcluster_id
        # The ID of the knowledge base file. You must specify either FileId or FileLocation, but not both. The value must be a decimal positive integer string without leading zeros, ranging from 1 to 9223372036854775807.
        self.file_id = file_id
        # The location of a single file in the knowledge base. You must specify either FileLocation or FileId, but not both. You cannot specify a directory. The location must uniquely identify an existing file.
        self.file_location = file_location
        # The initial business tags for the new record. Use a JSON object or a JSON string of an array of tag_key/tag_value objects. If this parameter is omitted, the source tags are not inherited.
        self.tags = tags
        # The initial authorized user for the new record. You can pass a single user identifier or a JSON string of a user array. If this parameter is omitted, no initial user authorization is granted, and the source authorization is not inherited.
        self.upload_user = upload_user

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

        if self.tags is not None:
            result['Tags'] = self.tags

        if self.upload_user is not None:
            result['UploadUser'] = self.upload_user

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DBClusterId') is not None:
            self.dbcluster_id = m.get('DBClusterId')

        if m.get('FileId') is not None:
            self.file_id = m.get('FileId')

        if m.get('FileLocation') is not None:
            self.file_location = m.get('FileLocation')

        if m.get('Tags') is not None:
            self.tags = m.get('Tags')

        if m.get('UploadUser') is not None:
            self.upload_user = m.get('UploadUser')

        return self

