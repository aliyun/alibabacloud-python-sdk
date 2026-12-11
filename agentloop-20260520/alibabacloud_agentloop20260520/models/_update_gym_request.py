# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict, Any

from darabonba.model import DaraModel

class UpdateGymRequest(DaraModel):
    def __init__(
        self,
        config: Dict[str, Any] = None,
        description: str = None,
        desired_state: str = None,
        display_name: str = None,
        client_token: str = None,
    ):
        # The type-specific extended configuration. The configuration is merged by explicit subfields.
        self.config = config
        # The description of the gym. The description can be up to 512 characters in length.
        self.description = description
        # The desired O&M state. Valid values: active, draining, and disabled.
        self.desired_state = desired_state
        # The display name of the gym. The name must be 1 to 128 characters in length.
        self.display_name = display_name
        # The optional idempotency token. The token can contain up to 64 ASCII characters.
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

        if self.desired_state is not None:
            result['desiredState'] = self.desired_state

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

        if m.get('desiredState') is not None:
            self.desired_state = m.get('desiredState')

        if m.get('displayName') is not None:
            self.display_name = m.get('displayName')

        if m.get('clientToken') is not None:
            self.client_token = m.get('clientToken')

        return self

