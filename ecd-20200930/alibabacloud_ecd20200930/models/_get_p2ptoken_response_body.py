# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetP2PTokenResponseBody(DaraModel):
    def __init__(
        self,
        p_2ptoken: str = None,
        request_id: str = None,
    ):
        # The short-lived P2P credential, which is valid for 10 minutes.
        self.p_2ptoken = p_2ptoken
        # The request ID.
        self.request_id = request_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.p_2ptoken is not None:
            result['P2PToken'] = self.p_2ptoken

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('P2PToken') is not None:
            self.p_2ptoken = m.get('P2PToken')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

