# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateVpcConnectionResponseBody(DaraModel):
    def __init__(
        self,
        request_id: str = None,
        vpc_connection_id: str = None,
    ):
        # Id of the request
        self.request_id = request_id
        # The ID of the network connectivity.
        self.vpc_connection_id = vpc_connection_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.vpc_connection_id is not None:
            result['VpcConnectionId'] = self.vpc_connection_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('VpcConnectionId') is not None:
            self.vpc_connection_id = m.get('VpcConnectionId')

        return self

