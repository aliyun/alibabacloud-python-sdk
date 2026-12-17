# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict, Any

from darabonba.model import DaraModel

class UpdateOptimizationProjectRequest(DaraModel):
    def __init__(
        self,
        config: Dict[str, Any] = None,
        description: str = None,
        display_name: str = None,
        client_token: str = None,
    ):
        # The project configuration. trajectoryFilter is the trajectory filtering object, and the automation switch takes effect independently.
        self.config = config
        # The description can be up to 256 characters in length and cannot contain NUL characters. Pass an empty string to clear the description.
        self.description = description
        # The display name must be 1 to 128 single-line characters in length after leading and trailing whitespaces are removed.
        self.display_name = display_name
        # Specifies the idempotency token used for request retries. The maximum length is 256 UTF-8 bytes after leading and trailing whitespaces are removed. The gateway also accepts values passed in the JSON request body by legacy clients. If the value is passed in both places, the values must be identical.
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

        if m.get('clientToken') is not None:
            self.client_token = m.get('clientToken')

        return self

