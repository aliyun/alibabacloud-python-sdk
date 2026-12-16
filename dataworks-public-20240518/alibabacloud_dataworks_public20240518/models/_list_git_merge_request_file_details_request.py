# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListGitMergeRequestFileDetailsRequest(DaraModel):
    def __init__(
        self,
        git_merge_request_id: str = None,
        git_repository_id: str = None,
        logical_names: str = None,
        project_id: int = None,
    ):
        # The merge request identifier.
        # 
        # This parameter is required.
        self.git_merge_request_id = git_merge_request_id
        # The configuration identifier of the repository to which the merge request belongs.
        # 
        # This parameter is required.
        self.git_repository_id = git_repository_id
        # The comma-separated logical identifiers of the objects. You can specify up to 50 identifiers at a time.
        # 
        # This parameter is required.
        self.logical_names = logical_names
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
        if self.git_merge_request_id is not None:
            result['GitMergeRequestId'] = self.git_merge_request_id

        if self.git_repository_id is not None:
            result['GitRepositoryId'] = self.git_repository_id

        if self.logical_names is not None:
            result['LogicalNames'] = self.logical_names

        if self.project_id is not None:
            result['ProjectId'] = self.project_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('GitMergeRequestId') is not None:
            self.git_merge_request_id = m.get('GitMergeRequestId')

        if m.get('GitRepositoryId') is not None:
            self.git_repository_id = m.get('GitRepositoryId')

        if m.get('LogicalNames') is not None:
            self.logical_names = m.get('LogicalNames')

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        return self

