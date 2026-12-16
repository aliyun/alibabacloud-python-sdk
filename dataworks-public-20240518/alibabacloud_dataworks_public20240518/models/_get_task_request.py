# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetTaskRequest(DaraModel):
    def __init__(
        self,
        id: int = None,
        project_env: str = None,
    ):
        # The ID of the scheduled task. You can obtain the ID from `PagingInfo.Tasks[].Id` returned by [ListTasks](https://api.aliyun.com/document/dataworks-public/2024-05-18/ListTasks).
        # 
        # This parameter is required.
        self.id = id
        # The project environment. Valid values:
        # - Prod: production
        # - Dev: development
        self.project_env = project_env

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.id is not None:
            result['Id'] = self.id

        if self.project_env is not None:
            result['ProjectEnv'] = self.project_env

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('ProjectEnv') is not None:
            self.project_env = m.get('ProjectEnv')

        return self

