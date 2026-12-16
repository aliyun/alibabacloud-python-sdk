# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dataworks_public20240518 import models as main_models
from darabonba.model import DaraModel

class GetGitMergeRequestResponseBody(DaraModel):
    def __init__(
        self,
        git_merge_request: main_models.GetGitMergeRequestResponseBodyGitMergeRequest = None,
        request_id: str = None,
    ):
        # The resource details.
        self.git_merge_request = git_merge_request
        # The request ID.
        self.request_id = request_id

    def validate(self):
        if self.git_merge_request:
            self.git_merge_request.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.git_merge_request is not None:
            result['GitMergeRequest'] = self.git_merge_request.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('GitMergeRequest') is not None:
            temp_model = main_models.GetGitMergeRequestResponseBodyGitMergeRequest()
            self.git_merge_request = temp_model.from_map(m.get('GitMergeRequest'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class GetGitMergeRequestResponseBodyGitMergeRequest(DaraModel):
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
        # The creation time in milliseconds.
        self.create_time = create_time
        # The creator.
        self.creator = creator
        # The time when the merge execution ends, represented as a UNIX timestamp in milliseconds. This field is empty if the end time has not been recorded.
        self.finish_time = finish_time
        # The configuration ID of the associated Git repository.
        self.git_repository_id = git_repository_id
        # The merge request ID.
        self.id = id
        # The reason for the failure.
        self.message = message
        # The workspace ID.
        self.project_id = project_id
        # The source commit ID used for preview anchoring.
        self.source_branch_commit_id = source_branch_commit_id
        # The name of the source branch.
        self.source_branch_name = source_branch_name
        # The status of the merge request.
        self.status = status
        # The target commit ID used for preview anchoring.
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

