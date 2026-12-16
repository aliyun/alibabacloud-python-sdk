# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListGitMergeRequestResultsRequest(DaraModel):
    def __init__(
        self,
        git_merge_request_id: str = None,
        git_repository_id: str = None,
        page_number: int = None,
        page_size: int = None,
        project_id: int = None,
    ):
        # The merge request identifier.
        # 
        # This parameter is required.
        self.git_merge_request_id = git_merge_request_id
        # The repository configuration identifier of the merge request.
        # 
        # This parameter is required.
        self.git_repository_id = git_repository_id
        # The page number.
        self.page_number = page_number
        # The number of entries per page. Maximum value: 100.
        self.page_size = page_size
        # The workspace identifier used for execution context and permission verification.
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

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.project_id is not None:
            result['ProjectId'] = self.project_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('GitMergeRequestId') is not None:
            self.git_merge_request_id = m.get('GitMergeRequestId')

        if m.get('GitRepositoryId') is not None:
            self.git_repository_id = m.get('GitRepositoryId')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        return self

