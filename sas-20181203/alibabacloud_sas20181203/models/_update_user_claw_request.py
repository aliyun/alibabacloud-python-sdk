# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateUserClawRequest(DaraModel):
    def __init__(
        self,
        api_key: str = None,
        claw_id: str = None,
        description: str = None,
        model: str = None,
        white_ip: str = None,
    ):
        self.api_key = api_key
        self.claw_id = claw_id
        self.description = description
        self.model = model
        self.white_ip = white_ip

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.api_key is not None:
            result['ApiKey'] = self.api_key

        if self.claw_id is not None:
            result['ClawId'] = self.claw_id

        if self.description is not None:
            result['Description'] = self.description

        if self.model is not None:
            result['Model'] = self.model

        if self.white_ip is not None:
            result['WhiteIp'] = self.white_ip

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ApiKey') is not None:
            self.api_key = m.get('ApiKey')

        if m.get('ClawId') is not None:
            self.claw_id = m.get('ClawId')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('Model') is not None:
            self.model = m.get('Model')

        if m.get('WhiteIp') is not None:
            self.white_ip = m.get('WhiteIp')

        return self

