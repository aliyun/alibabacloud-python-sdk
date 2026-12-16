# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateParameterShrinkRequest(DaraModel):
    def __init__(
        self,
        description: str = None,
        name: str = None,
        owner: str = None,
        project_id: int = None,
        properties_shrink: str = None,
        scope: str = None,
        type: str = None,
    ):
        # The description.
        self.description = description
        # The name of the parameter. The name must be unique within the workspace. It must start with "workspace.". The subsequent content must start with a letter and can contain only letters, underscores, and digits. The total length of the name cannot exceed 255 characters.
        # 
        # This parameter is required.
        self.name = name
        # The ID of the account of the owner.
        # 
        # This parameter is required.
        self.owner = owner
        # The ID of the workspace. This parameter is required when Scope is set to Project.
        # 
        # This parameter is required.
        self.project_id = project_id
        # Sets the values of the parameter in different environments. When you create a parameter, you must specify a production environment configuration by setting EnvType to Prod and providing a non-empty Value. To configure the development environment, add another configuration with EnvType set to Dev. If multiple configurations are specified for the same environment, the last one takes precedence.
        # 
        # This parameter is required.
        self.properties_shrink = properties_shrink
        # The scope of the parameter. Default value: Project. Other types are not supported.
        self.scope = scope
        # The type. Valid values:
        # - PlainConstant: Constant (plaintext).
        # - SecretConstant: Constant (ciphertext).
        # - Variable: Variable.
        # 
        # This parameter is required.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.description is not None:
            result['Description'] = self.description

        if self.name is not None:
            result['Name'] = self.name

        if self.owner is not None:
            result['Owner'] = self.owner

        if self.project_id is not None:
            result['ProjectId'] = self.project_id

        if self.properties_shrink is not None:
            result['Properties'] = self.properties_shrink

        if self.scope is not None:
            result['Scope'] = self.scope

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Owner') is not None:
            self.owner = m.get('Owner')

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        if m.get('Properties') is not None:
            self.properties_shrink = m.get('Properties')

        if m.get('Scope') is not None:
            self.scope = m.get('Scope')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

