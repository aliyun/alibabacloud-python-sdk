# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateGatewayLoggingRequest(DaraModel):
    def __init__(
        self,
        gateway_id: str = None,
        security_token: str = None,
        sls_logstore: str = None,
        sls_project: str = None,
    ):
        # The gateway ID.
        # 
        # This parameter is required.
        self.gateway_id = gateway_id
        self.security_token = security_token
        # The Simple Log Service (SLS) Logstore.
        # 
        # This parameter is required.
        self.sls_logstore = sls_logstore
        # The Simple Log Service (SLS) project.
        # 
        # This parameter is required.
        self.sls_project = sls_project

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.gateway_id is not None:
            result['GatewayId'] = self.gateway_id

        if self.security_token is not None:
            result['SecurityToken'] = self.security_token

        if self.sls_logstore is not None:
            result['SlsLogstore'] = self.sls_logstore

        if self.sls_project is not None:
            result['SlsProject'] = self.sls_project

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('GatewayId') is not None:
            self.gateway_id = m.get('GatewayId')

        if m.get('SecurityToken') is not None:
            self.security_token = m.get('SecurityToken')

        if m.get('SlsLogstore') is not None:
            self.sls_logstore = m.get('SlsLogstore')

        if m.get('SlsProject') is not None:
            self.sls_project = m.get('SlsProject')

        return self

