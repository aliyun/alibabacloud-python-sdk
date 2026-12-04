# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateOutboundInternetAddressRequest(DaraModel):
    def __init__(
        self,
        body: str = None,
    ):
        # The JSON request body. The oldAddressList parameter specifies the list of addresses before the update, which can be obtained by calling ListOutboundInternetAddress. The newAddressList parameter specifies the list of addresses after the update. Addresses can include ports.
        self.body = body

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.body is not None:
            result['body'] = self.body

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('body') is not None:
            self.body = m.get('body')

        return self

