# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ExecGitMergeRequestRequest(DaraModel):
    def __init__(
        self,
        git_repository_id: str = None,
        id: str = None,
        project_id: int = None,
    ):
        # The repository configuration identifier of the merge request.
        # 
        # This parameter is required.
        self.git_repository_id = git_repository_id
        # The resource identifier.
        # 
        # This parameter is required.
        self.id = id
        # The workspace identifier used for execution context and permission validation.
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

        if self.id is not None:
            result['Id'] = self.id

        if self.project_id is not None:
            result['ProjectId'] = self.project_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('GitRepositoryId') is not None:
            self.git_repository_id = m.get('GitRepositoryId')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        return self

