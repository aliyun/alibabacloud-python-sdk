# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class OperationStateChangeReason(DaraModel):
    def __init__(
        self,
        code: str = None,
        message: str = None,
    ):
        # The operation status code. Valid values:
        # - UserRequest: user request
        # - OutOfStock: out of stock for the requested ECS instance type
        # - NotAuthorized: not authorized
        # - QuotaExceeded: quota exceeded
        # - OperationDenied: operation denied
        # - AccountException: account exception
        # - NodeFailure: ECS node failure
        # - BootstrapFailure: bootstrap failure
        # - ValidationFail: business logic validation failure
        # - ServiceFailure: dependent service failure
        # - InternalError: internal error
        self.code = code
        # The operation status change message.
        self.message = message

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        if self.message is not None:
            result['Message'] = self.message

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        return self

