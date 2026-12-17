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
        # The new API key for the model service. This parameter is optional. If this parameter is not empty, the API key is updated, encrypted, and stored, and then pushed to running instances to take effect. If this parameter is empty or not specified, the original value is retained.
        self.api_key = api_key
        # The unique ID of the SasClaw instance to be updated. The ID is a 32-character hexadecimal string without hyphens, formatted as a UUID. This parameter is required. If this parameter is empty, a PARAM_ERROR error is returned. If the instance does not exist or does not belong to the current account, a NOT_FOUND error is returned. If the instance is not in the RUNNING state, an INVALID_STATUS error is returned.
        self.claw_id = claw_id
        # The new description or remark for the instance. This parameter is optional. If this parameter is specified, the description is updated. The default value upon creation is a hyphen (-). If this parameter is not specified, the original value is retained.
        self.description = description
        # The new model name. This parameter is optional. If this parameter is not empty, the model name is updated and pushed to running instances along with the API key to take effect. If this parameter is empty or not specified, the original value is retained.
        self.model = model
        # The new source CIDR block for the security group whitelist, which is used to allow access to the instance from source IP addresses. This parameter is optional. If this parameter is specified, the CIDR block is updated and the security group whitelist rules of the instance are synchronously updated. If this parameter is not specified, the original value is retained.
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

