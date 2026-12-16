# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateUserClawRequest(DaraModel):
    def __init__(
        self,
        api_key: str = None,
        model: str = None,
        white_ip: str = None,
    ):
        # The API key for the model service. Optional. If this parameter is empty, the server default value is used. If the default value is also empty, a PARAM_ERROR error is returned. The API key is encrypted before storage.
        self.api_key = api_key
        # The name of the model. Optional. If this parameter is empty, the server default model is used. If the default model is also empty, a PARAM_ERROR error is returned.
        self.model = model
        # The source CIDR block for the security group whitelist, which allows source IP addresses to access the instance. Optional. Default value: an empty string.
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

        if self.model is not None:
            result['Model'] = self.model

        if self.white_ip is not None:
            result['WhiteIp'] = self.white_ip

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ApiKey') is not None:
            self.api_key = m.get('ApiKey')

        if m.get('Model') is not None:
            self.model = m.get('Model')

        if m.get('WhiteIp') is not None:
            self.white_ip = m.get('WhiteIp')

        return self

