# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dataworks_public20240518 import models as main_models
from darabonba.model import DaraModel

class ListGitMergeRequestsResponseBody(DaraModel):
    def __init__(
        self,
        paging_info: main_models.ListGitMergeRequestsResponseBodyPagingInfo = None,
        request_id: str = None,
    ):
        # The pagination information.
        self.paging_info = paging_info
        # The request ID.
        self.request_id = request_id

    def validate(self):
        if self.paging_info:
            self.paging_info.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.paging_info is not None:
            result['PagingInfo'] = self.paging_info.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('PagingInfo') is not None:
            temp_model = main_models.ListGitMergeRequestsResponseBodyPagingInfo()
            self.paging_info = temp_model.from_map(m.get('PagingInfo'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class ListGitMergeRequestsResponseBodyPagingInfo(DaraModel):
    def __init__(
        self,
        git_merge_requests: List[main_models.ListGitMergeRequestsResponseBodyPagingInfoGitMergeRequests] = None,
        page_number: int = None,
        page_size: int = None,
        total_count: int = None,
    ):
        # The resources on the current page.
        self.git_merge_requests = git_merge_requests
        # The page number.
        self.page_number = page_number
        # The number of entries per page.
        self.page_size = page_size
        # The total number of entries.
        self.total_count = total_count

    def validate(self):
        if self.git_merge_requests:
            for v1 in self.git_merge_requests:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['GitMergeRequests'] = []
        if self.git_merge_requests is not None:
            for k1 in self.git_merge_requests:
                result['GitMergeRequests'].append(k1.to_map() if k1 else None)

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.git_merge_requests = []
        if m.get('GitMergeRequests') is not None:
            for k1 in m.get('GitMergeRequests'):
                temp_model = main_models.ListGitMergeRequestsResponseBodyPagingInfoGitMergeRequests()
                self.git_merge_requests.append(temp_model.from_map(k1))

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class ListGitMergeRequestsResponseBodyPagingInfoGitMergeRequests(DaraModel):
    def __init__(
        self,
        conflicts: List[str] = None,
        create_time: int = None,
        creator: str = None,
        finish_time: int = None,
        git_repository_id: str = None,
        id: str = None,
        message: str = None,
        project_id: int = None,
        source_branch_commit_id: str = None,
        source_branch_name: str = None,
        status: str = None,
        target_branch_commit_id: str = None,
        target_branch_name: str = None,
    ):
        # The list of conflicting objects.
        self.conflicts = conflicts
        # The time when the merge request was created. Unit: milliseconds.
        self.create_time = create_time
        # The creator of the merge request.
        self.creator = creator
        # The time when the merge execution ended. The value is a UNIX timestamp in milliseconds. This field is empty if the end time is not recorded.
        self.finish_time = finish_time
        # The ID of the code repository configuration to which the merge request belongs.
        self.git_repository_id = git_repository_id
        # The merge request ID.
        self.id = id
        # The reason for the failure.
        self.message = message
        # The workspace ID.
        self.project_id = project_id
        # The source commit anchored for preview.
        self.source_branch_commit_id = source_branch_commit_id
        # The name of the source branch.
        self.source_branch_name = source_branch_name
        # The status of the merge request.
        self.status = status
        # The target commit anchored for preview.
        self.target_branch_commit_id = target_branch_commit_id
        # The target branch name saved by the system.
        self.target_branch_name = target_branch_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.conflicts is not None:
            result['Conflicts'] = self.conflicts

        if self.create_time is not None:
            result['CreateTime'] = self.create_time

        if self.creator is not None:
            result['Creator'] = self.creator

        if self.finish_time is not None:
            result['FinishTime'] = self.finish_time

        if self.git_repository_id is not None:
            result['GitRepositoryId'] = self.git_repository_id

        if self.id is not None:
            result['Id'] = self.id

        if self.message is not None:
            result['Message'] = self.message

        if self.project_id is not None:
            result['ProjectId'] = self.project_id

        if self.source_branch_commit_id is not None:
            result['SourceBranchCommitId'] = self.source_branch_commit_id

        if self.source_branch_name is not None:
            result['SourceBranchName'] = self.source_branch_name

        if self.status is not None:
            result['Status'] = self.status

        if self.target_branch_commit_id is not None:
            result['TargetBranchCommitId'] = self.target_branch_commit_id

        if self.target_branch_name is not None:
            result['TargetBranchName'] = self.target_branch_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Conflicts') is not None:
            self.conflicts = m.get('Conflicts')

        if m.get('CreateTime') is not None:
            self.create_time = m.get('CreateTime')

        if m.get('Creator') is not None:
            self.creator = m.get('Creator')

        if m.get('FinishTime') is not None:
            self.finish_time = m.get('FinishTime')

        if m.get('GitRepositoryId') is not None:
            self.git_repository_id = m.get('GitRepositoryId')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        if m.get('SourceBranchCommitId') is not None:
            self.source_branch_commit_id = m.get('SourceBranchCommitId')

        if m.get('SourceBranchName') is not None:
            self.source_branch_name = m.get('SourceBranchName')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('TargetBranchCommitId') is not None:
            self.target_branch_commit_id = m.get('TargetBranchCommitId')

        if m.get('TargetBranchName') is not None:
            self.target_branch_name = m.get('TargetBranchName')

        return self

