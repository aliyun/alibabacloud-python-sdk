# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dataworks_public20240518 import models as main_models
from darabonba.model import DaraModel

class ListGitMergeRequestFileDetailsResponseBody(DaraModel):
    def __init__(
        self,
        file_details: List[main_models.ListGitMergeRequestFileDetailsResponseBodyFileDetails] = None,
        request_id: str = None,
    ):
        # The details of the source and target files. The order is the same as that of the input parameters.
        self.file_details = file_details
        # The request ID.
        self.request_id = request_id

    def validate(self):
        if self.file_details:
            for v1 in self.file_details:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['FileDetails'] = []
        if self.file_details is not None:
            for k1 in self.file_details:
                result['FileDetails'].append(k1.to_map() if k1 else None)

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.file_details = []
        if m.get('FileDetails') is not None:
            for k1 in m.get('FileDetails'):
                temp_model = main_models.ListGitMergeRequestFileDetailsResponseBodyFileDetails()
                self.file_details.append(temp_model.from_map(k1))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class ListGitMergeRequestFileDetailsResponseBodyFileDetails(DaraModel):
    def __init__(
        self,
        logical_name: str = None,
        object_id: str = None,
        source_file: main_models.ListGitMergeRequestFileDetailsResponseBodyFileDetailsSourceFile = None,
        target_file: main_models.ListGitMergeRequestFileDetailsResponseBodyFileDetailsTargetFile = None,
    ):
        # The logical identifier of the object.
        self.logical_name = logical_name
        # The UUID of the object. This value may be empty.
        self.object_id = object_id
        # The source file. This value is empty when the file is deleted.
        self.source_file = source_file
        # The target file. This value is empty when the file is newly added.
        self.target_file = target_file

    def validate(self):
        if self.source_file:
            self.source_file.validate()
        if self.target_file:
            self.target_file.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.logical_name is not None:
            result['LogicalName'] = self.logical_name

        if self.object_id is not None:
            result['ObjectId'] = self.object_id

        if self.source_file is not None:
            result['SourceFile'] = self.source_file.to_map()

        if self.target_file is not None:
            result['TargetFile'] = self.target_file.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('LogicalName') is not None:
            self.logical_name = m.get('LogicalName')

        if m.get('ObjectId') is not None:
            self.object_id = m.get('ObjectId')

        if m.get('SourceFile') is not None:
            temp_model = main_models.ListGitMergeRequestFileDetailsResponseBodyFileDetailsSourceFile()
            self.source_file = temp_model.from_map(m.get('SourceFile'))

        if m.get('TargetFile') is not None:
            temp_model = main_models.ListGitMergeRequestFileDetailsResponseBodyFileDetailsTargetFile()
            self.target_file = temp_model.from_map(m.get('TargetFile'))

        return self

class ListGitMergeRequestFileDetailsResponseBodyFileDetailsTargetFile(DaraModel):
    def __init__(
        self,
        author_email: str = None,
        author_name: str = None,
        commit_id: str = None,
        commit_message: str = None,
        committed_time: int = None,
        content: str = None,
        path: str = None,
        spec: str = None,
    ):
        # The email address of the author.
        self.author_email = author_email
        # The name of the author.
        self.author_name = author_name
        # The ID of the last commit that modified the file.
        self.commit_id = commit_id
        # The commit message.
        self.commit_message = commit_message
        # The commit time in milliseconds.
        self.committed_time = committed_time
        # The script content. This value may be empty.
        self.content = content
        # The path of the file.
        self.path = path
        # The FlowSpec JSON text.
        self.spec = spec

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.author_email is not None:
            result['AuthorEmail'] = self.author_email

        if self.author_name is not None:
            result['AuthorName'] = self.author_name

        if self.commit_id is not None:
            result['CommitId'] = self.commit_id

        if self.commit_message is not None:
            result['CommitMessage'] = self.commit_message

        if self.committed_time is not None:
            result['CommittedTime'] = self.committed_time

        if self.content is not None:
            result['Content'] = self.content

        if self.path is not None:
            result['Path'] = self.path

        if self.spec is not None:
            result['Spec'] = self.spec

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AuthorEmail') is not None:
            self.author_email = m.get('AuthorEmail')

        if m.get('AuthorName') is not None:
            self.author_name = m.get('AuthorName')

        if m.get('CommitId') is not None:
            self.commit_id = m.get('CommitId')

        if m.get('CommitMessage') is not None:
            self.commit_message = m.get('CommitMessage')

        if m.get('CommittedTime') is not None:
            self.committed_time = m.get('CommittedTime')

        if m.get('Content') is not None:
            self.content = m.get('Content')

        if m.get('Path') is not None:
            self.path = m.get('Path')

        if m.get('Spec') is not None:
            self.spec = m.get('Spec')

        return self

class ListGitMergeRequestFileDetailsResponseBodyFileDetailsSourceFile(DaraModel):
    def __init__(
        self,
        author_email: str = None,
        author_name: str = None,
        commit_id: str = None,
        commit_message: str = None,
        committed_time: int = None,
        content: str = None,
        path: str = None,
        spec: str = None,
    ):
        # The email address of the author.
        self.author_email = author_email
        # The name of the author.
        self.author_name = author_name
        # The ID of the last commit that modified the file.
        self.commit_id = commit_id
        # The commit message.
        self.commit_message = commit_message
        # The commit time in milliseconds.
        self.committed_time = committed_time
        # The script content. This value may be empty.
        self.content = content
        # The path of the file.
        self.path = path
        # The FlowSpec JSON text.
        self.spec = spec

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.author_email is not None:
            result['AuthorEmail'] = self.author_email

        if self.author_name is not None:
            result['AuthorName'] = self.author_name

        if self.commit_id is not None:
            result['CommitId'] = self.commit_id

        if self.commit_message is not None:
            result['CommitMessage'] = self.commit_message

        if self.committed_time is not None:
            result['CommittedTime'] = self.committed_time

        if self.content is not None:
            result['Content'] = self.content

        if self.path is not None:
            result['Path'] = self.path

        if self.spec is not None:
            result['Spec'] = self.spec

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AuthorEmail') is not None:
            self.author_email = m.get('AuthorEmail')

        if m.get('AuthorName') is not None:
            self.author_name = m.get('AuthorName')

        if m.get('CommitId') is not None:
            self.commit_id = m.get('CommitId')

        if m.get('CommitMessage') is not None:
            self.commit_message = m.get('CommitMessage')

        if m.get('CommittedTime') is not None:
            self.committed_time = m.get('CommittedTime')

        if m.get('Content') is not None:
            self.content = m.get('Content')

        if m.get('Path') is not None:
            self.path = m.get('Path')

        if m.get('Spec') is not None:
            self.spec = m.get('Spec')

        return self

