# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class InstallAckOperatorRequest(DaraModel):
    def __init__(
        self,
        client_token: str = None,
        body: str = None,
    ):
        # The client token that is used to ensure the idempotence of the request. You can use the client to generate the token, but you must ensure that it is unique across different requests. The token can be up to 64 ASCII characters in length.
        self.client_token = client_token
        # This operation installs the ACK Operator by using the cluster ID in the path and does not require a request body.
        self.body = body

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.body is not None:
            result['body'] = self.body

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('body') is not None:
            self.body = m.get('body')

        return self

