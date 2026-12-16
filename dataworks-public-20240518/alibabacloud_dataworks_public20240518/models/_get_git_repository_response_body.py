# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dataworks_public20240518 import models as main_models
from darabonba.model import DaraModel

class GetGitRepositoryResponseBody(DaraModel):
    def __init__(
        self,
        git_repository: main_models.GetGitRepositoryResponseBodyGitRepository = None,
        request_id: str = None,
    ):
        # The resource details.
        self.git_repository = git_repository
        # The request identifier.
        self.request_id = request_id

    def validate(self):
        if self.git_repository:
            self.git_repository.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.git_repository is not None:
            result['GitRepository'] = self.git_repository.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('GitRepository') is not None:
            temp_model = main_models.GetGitRepositoryResponseBodyGitRepository()
            self.git_repository = temp_model.from_map(m.get('GitRepository'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class GetGitRepositoryResponseBodyGitRepository(DaraModel):
    def __init__(
        self,
        code_sync_status: str = None,
        connection_properties: str = None,
        connection_properties_mode: str = None,
        create_time: int = None,
        creator: str = None,
        id: str = None,
        managed_branches: List[main_models.GetGitRepositoryResponseBodyGitRepositoryManagedBranches] = None,
        message: str = None,
        modifier: str = None,
        modify_time: int = None,
        project_id: int = None,
    ):
        # The code synchronization status.
        self.code_sync_status = code_sync_status
        # The connection configuration in JSON format. The private key is always masked as ******.
        self.connection_properties = connection_properties
        # The connection and authentication mode.
        self.connection_properties_mode = connection_properties_mode
        # The creation time in milliseconds.
        self.create_time = create_time
        # The creator.
        self.creator = creator
        # The code repository configuration identifier.
        self.id = id
        # The branches managed by the system.
        self.managed_branches = managed_branches
        # The reason why synchronization failed to start.
        self.message = message
        # The modifier.
        self.modifier = modifier
        # The modification time in milliseconds.
        self.modify_time = modify_time
        # The workspace identifier.
        self.project_id = project_id

    def validate(self):
        if self.managed_branches:
            for v1 in self.managed_branches:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code_sync_status is not None:
            result['CodeSyncStatus'] = self.code_sync_status

        if self.connection_properties is not None:
            result['ConnectionProperties'] = self.connection_properties

        if self.connection_properties_mode is not None:
            result['ConnectionPropertiesMode'] = self.connection_properties_mode

        if self.create_time is not None:
            result['CreateTime'] = self.create_time

        if self.creator is not None:
            result['Creator'] = self.creator

        if self.id is not None:
            result['Id'] = self.id

        result['ManagedBranches'] = []
        if self.managed_branches is not None:
            for k1 in self.managed_branches:
                result['ManagedBranches'].append(k1.to_map() if k1 else None)

        if self.message is not None:
            result['Message'] = self.message

        if self.modifier is not None:
            result['Modifier'] = self.modifier

        if self.modify_time is not None:
            result['ModifyTime'] = self.modify_time

        if self.project_id is not None:
            result['ProjectId'] = self.project_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CodeSyncStatus') is not None:
            self.code_sync_status = m.get('CodeSyncStatus')

        if m.get('ConnectionProperties') is not None:
            self.connection_properties = m.get('ConnectionProperties')

        if m.get('ConnectionPropertiesMode') is not None:
            self.connection_properties_mode = m.get('ConnectionPropertiesMode')

        if m.get('CreateTime') is not None:
            self.create_time = m.get('CreateTime')

        if m.get('Creator') is not None:
            self.creator = m.get('Creator')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        self.managed_branches = []
        if m.get('ManagedBranches') is not None:
            for k1 in m.get('ManagedBranches'):
                temp_model = main_models.GetGitRepositoryResponseBodyGitRepositoryManagedBranches()
                self.managed_branches.append(temp_model.from_map(k1))

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('Modifier') is not None:
            self.modifier = m.get('Modifier')

        if m.get('ModifyTime') is not None:
            self.modify_time = m.get('ModifyTime')

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        return self

class GetGitRepositoryResponseBodyGitRepositoryManagedBranches(DaraModel):
    def __init__(
        self,
        name: str = None,
        type: str = None,
    ):
        # The name of the system branch.
        self.name = name
        # The branch role. Only SystemSave is supported in this batch.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.name is not None:
            result['Name'] = self.name

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

