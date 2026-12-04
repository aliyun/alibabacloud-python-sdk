# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateLivyServerRequest(DaraModel):
    def __init__(
        self,
        err_msg: str = None,
        status: str = None,
    ):
        # The failure cause recorded when the target state is Failed.
        self.err_msg = err_msg
        # The target state. Terminated indicates stopping the server, Restarting indicates restarting the server, and Failed indicates marking the server as failed. Only servers in the Terminated or Failed state can be restarted.
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.err_msg is not None:
            result['errMsg'] = self.err_msg

        if self.status is not None:
            result['status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('errMsg') is not None:
            self.err_msg = m.get('errMsg')

        if m.get('status') is not None:
            self.status = m.get('status')

        return self

