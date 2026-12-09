# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DeleteVpcConnectionRequest(DaraModel):
    def __init__(
        self,
        vpc_connection_id: str = None,
    ):
        # The network connectivity ID.
        self.vpc_connection_id = vpc_connection_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.vpc_connection_id is not None:
            result['VpcConnectionId'] = self.vpc_connection_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('VpcConnectionId') is not None:
            self.vpc_connection_id = m.get('VpcConnectionId')

        return self

