# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateGitMergeRequestRequest(DaraModel):
    def __init__(
        self,
        git_repository_id: str = None,
        project_id: int = None,
        source_branch_name: str = None,
    ):
        # The code repository configuration identifier.
        # 
        # This parameter is required.
        self.git_repository_id = git_repository_id
        # The workspace identifier used for execution context and permission validation.
        # 
        # This parameter is required.
        self.project_id = project_id
        # The source feature branch name.
        # 
        # This parameter is required.
        self.source_branch_name = source_branch_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.git_repository_id is not None:
            result['GitRepositoryId'] = self.git_repository_id

        if self.project_id is not None:
            result['ProjectId'] = self.project_id

        if self.source_branch_name is not None:
            result['SourceBranchName'] = self.source_branch_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('GitRepositoryId') is not None:
            self.git_repository_id = m.get('GitRepositoryId')

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        if m.get('SourceBranchName') is not None:
            self.source_branch_name = m.get('SourceBranchName')

        return self

