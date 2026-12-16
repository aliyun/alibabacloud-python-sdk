# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetGitRepositoryLogRequest(DaraModel):
    def __init__(
        self,
        git_repository_id: str = None,
        length: int = None,
        offset: int = None,
        project_id: int = None,
    ):
        # The Git repository configuration ID.
        # 
        # This parameter is required.
        self.git_repository_id = git_repository_id
        # The number of bytes to read, up to 256 KB.
        self.length = length
        # The starting byte offset.
        self.offset = offset
        # The workspace ID, used for execution context and permission validation.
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
        if self.git_repository_id is not None:
            result['GitRepositoryId'] = self.git_repository_id

        if self.length is not None:
            result['Length'] = self.length

        if self.offset is not None:
            result['Offset'] = self.offset

        if self.project_id is not None:
            result['ProjectId'] = self.project_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('GitRepositoryId') is not None:
            self.git_repository_id = m.get('GitRepositoryId')

        if m.get('Length') is not None:
            self.length = m.get('Length')

        if m.get('Offset') is not None:
            self.offset = m.get('Offset')

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        return self

