# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateRoutineBuildConfigurationShrinkRequest(DaraModel):
    def __init__(
        self,
        assets_directory: str = None,
        build_branches: str = None,
        build_command: str = None,
        environment_variables_shrink: str = None,
        git_account_id: int = None,
        git_platform: str = None,
        install_command: str = None,
        is_private: bool = None,
        node_version: str = None,
        production_branch: str = None,
        repository: str = None,
        root_directory: str = None,
        routine_entry: str = None,
        routine_name: str = None,
        template_name: str = None,
    ):
        # The static asset directory.
        self.assets_directory = assets_directory
        # The branches that trigger a build. Specify an asterisk (*) to include all branches, or separate multiple specific branch names with commas.
        self.build_branches = build_branches
        # The build command.
        self.build_command = build_command
        # The environment variables.
        self.environment_variables_shrink = environment_variables_shrink
        # The ID of the Git account.
        self.git_account_id = git_account_id
        # The Git platform. Valid values: github, gitee, and upload.
        self.git_platform = git_platform
        # The installation command.
        self.install_command = install_command
        # Specifies whether the repository is private. Valid values:
        # - true: Yes.
        # - false: No.
        self.is_private = is_private
        # The Node.js version. Valid values: `22.x`, `20.x`, `18.x`, `16.x`, `14.x`, and `12.x`.
        # 
        # This parameter is required.
        self.node_version = node_version
        # The name of the production branch.
        self.production_branch = production_branch
        # The name of the repository.
        self.repository = repository
        # The root directory.
        self.root_directory = root_directory
        # The path to the Edge Routine entry file.
        self.routine_entry = routine_entry
        # The name of the Edge Routine.
        # 
        # This parameter is required.
        self.routine_name = routine_name
        # The name of the build template.
        self.template_name = template_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.assets_directory is not None:
            result['AssetsDirectory'] = self.assets_directory

        if self.build_branches is not None:
            result['BuildBranches'] = self.build_branches

        if self.build_command is not None:
            result['BuildCommand'] = self.build_command

        if self.environment_variables_shrink is not None:
            result['EnvironmentVariables'] = self.environment_variables_shrink

        if self.git_account_id is not None:
            result['GitAccountId'] = self.git_account_id

        if self.git_platform is not None:
            result['GitPlatform'] = self.git_platform

        if self.install_command is not None:
            result['InstallCommand'] = self.install_command

        if self.is_private is not None:
            result['IsPrivate'] = self.is_private

        if self.node_version is not None:
            result['NodeVersion'] = self.node_version

        if self.production_branch is not None:
            result['ProductionBranch'] = self.production_branch

        if self.repository is not None:
            result['Repository'] = self.repository

        if self.root_directory is not None:
            result['RootDirectory'] = self.root_directory

        if self.routine_entry is not None:
            result['RoutineEntry'] = self.routine_entry

        if self.routine_name is not None:
            result['RoutineName'] = self.routine_name

        if self.template_name is not None:
            result['TemplateName'] = self.template_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AssetsDirectory') is not None:
            self.assets_directory = m.get('AssetsDirectory')

        if m.get('BuildBranches') is not None:
            self.build_branches = m.get('BuildBranches')

        if m.get('BuildCommand') is not None:
            self.build_command = m.get('BuildCommand')

        if m.get('EnvironmentVariables') is not None:
            self.environment_variables_shrink = m.get('EnvironmentVariables')

        if m.get('GitAccountId') is not None:
            self.git_account_id = m.get('GitAccountId')

        if m.get('GitPlatform') is not None:
            self.git_platform = m.get('GitPlatform')

        if m.get('InstallCommand') is not None:
            self.install_command = m.get('InstallCommand')

        if m.get('IsPrivate') is not None:
            self.is_private = m.get('IsPrivate')

        if m.get('NodeVersion') is not None:
            self.node_version = m.get('NodeVersion')

        if m.get('ProductionBranch') is not None:
            self.production_branch = m.get('ProductionBranch')

        if m.get('Repository') is not None:
            self.repository = m.get('Repository')

        if m.get('RootDirectory') is not None:
            self.root_directory = m.get('RootDirectory')

        if m.get('RoutineEntry') is not None:
            self.routine_entry = m.get('RoutineEntry')

        if m.get('RoutineName') is not None:
            self.routine_name = m.get('RoutineName')

        if m.get('TemplateName') is not None:
            self.template_name = m.get('TemplateName')

        return self

