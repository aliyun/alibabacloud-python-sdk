# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict, Any

from darabonba.model import DaraModel

class InvokeGymActionRequest(DaraModel):
    def __init__(
        self,
        action: str = None,
        params: Dict[str, Any] = None,
        trigger_id: str = None,
        client_token: str = None,
    ):
        # The name of the gym action. Currently, only smoke is supported, which asynchronously triggers a cloud smoke test.
        # 
        # This parameter is required.
        self.action = action
        # The extended parameters for the action. When the action is set to smoke, the following parameters are supported: sampleInput (a JSON object or string) and force (a Boolean value, default value: false).
        self.params = params
        # The optional trigger ID for the action. The ID must be 1 to 64 characters in length and is deduplicated within 24 hours. If you omit this parameter, the server generates the ID.
        self.trigger_id = trigger_id
        # The optional client token for idempotency. The token can contain up to 64 ASCII characters.
        self.client_token = client_token

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.action is not None:
            result['action'] = self.action

        if self.params is not None:
            result['params'] = self.params

        if self.trigger_id is not None:
            result['triggerId'] = self.trigger_id

        if self.client_token is not None:
            result['clientToken'] = self.client_token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('action') is not None:
            self.action = m.get('action')

        if m.get('params') is not None:
            self.params = m.get('params')

        if m.get('triggerId') is not None:
            self.trigger_id = m.get('triggerId')

        if m.get('clientToken') is not None:
            self.client_token = m.get('clientToken')

        return self

