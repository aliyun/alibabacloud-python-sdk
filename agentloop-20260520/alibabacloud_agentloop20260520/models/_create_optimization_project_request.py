# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict, Any

from darabonba.model import DaraModel

class CreateOptimizationProjectRequest(DaraModel):
    def __init__(
        self,
        config: Dict[str, Any] = None,
        description: str = None,
        display_name: str = None,
        project_name: str = None,
        client_token: str = None,
    ):
        # The project configuration. trajectoryFilter is the trajectory filter object, and automation switches take effect independently.
        self.config = config
        # The description of the optimization project. The maximum length is 256 characters. NUL characters are not allowed.
        self.description = description
        # The display name of the optimization project. The length is 1 to 128 single-line characters after leading and trailing whitespaces are removed.
        # 
        # This parameter is required.
        self.display_name = display_name
        # The name of the optimization project. The length is 3 to 28 characters after leading and trailing whitespaces are removed. It can contain lowercase letters, digits, hyphens, and underscores, and must start and end with a lowercase letter or a digit.
        # 
        # This parameter is required.
        self.project_name = project_name
        # The idempotency token. Use the same value for retries of the same request. The maximum length is 256 UTF-8 bytes after leading and trailing whitespaces are removed. The gateway also accepts values passed in the JSON request body by legacy clients. If the value is passed in both places, the values must be identical.
        self.client_token = client_token

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.config is not None:
            result['config'] = self.config

        if self.description is not None:
            result['description'] = self.description

        if self.display_name is not None:
            result['displayName'] = self.display_name

        if self.project_name is not None:
            result['projectName'] = self.project_name

        if self.client_token is not None:
            result['clientToken'] = self.client_token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('config') is not None:
            self.config = m.get('config')

        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('displayName') is not None:
            self.display_name = m.get('displayName')

        if m.get('projectName') is not None:
            self.project_name = m.get('projectName')

        if m.get('clientToken') is not None:
            self.client_token = m.get('clientToken')

        return self

