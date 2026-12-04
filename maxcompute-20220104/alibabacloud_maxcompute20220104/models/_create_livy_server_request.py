# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict

from darabonba.model import DaraModel

class CreateLivyServerRequest(DaraModel):
    def __init__(
        self,
        config: Dict[str, str] = None,
        name: str = None,
        project_name: str = None,
        quota_nick_name: str = None,
    ):
        # The runtime configuration of the Livy server. Both keys and values are strings.
        self.config = config
        # The name of the Livy server. The name must be unique within the same user and can contain letters, digits, underscores (_), and hyphens (-).
        self.name = name
        # The name of the MaxCompute project to which the Livy server belongs.
        self.project_name = project_name
        # The name of the MaxCompute compute quota used by the Livy server.
        self.quota_nick_name = quota_nick_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.config is not None:
            result['config'] = self.config

        if self.name is not None:
            result['name'] = self.name

        if self.project_name is not None:
            result['projectName'] = self.project_name

        if self.quota_nick_name is not None:
            result['quotaNickName'] = self.quota_nick_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('config') is not None:
            self.config = m.get('config')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('projectName') is not None:
            self.project_name = m.get('projectName')

        if m.get('quotaNickName') is not None:
            self.quota_nick_name = m.get('quotaNickName')

        return self

