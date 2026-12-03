# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class PublishRoutineCodeVersionRequest(DaraModel):
    def __init__(
        self,
        code_version: str = None,
        env: str = None,
        name: str = None,
    ):
        # The version number of the code to publish.
        self.code_version = code_version
        # The name of the environment.
        # 
        # This parameter is required.
        self.env = env
        # The name of the Edge Routine.
        # 
        # This parameter is required.
        self.name = name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code_version is not None:
            result['CodeVersion'] = self.code_version

        if self.env is not None:
            result['Env'] = self.env

        if self.name is not None:
            result['Name'] = self.name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CodeVersion') is not None:
            self.code_version = m.get('CodeVersion')

        if m.get('Env') is not None:
            self.env = m.get('Env')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        return self

