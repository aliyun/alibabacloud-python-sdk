# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ClusterStateChangeReason(DaraModel):
    def __init__(
        self,
        code: str = None,
        message: str = None,
    ):
        # The status code. Valid values:
        # - UserRequest: User request.
        # - OutOfStock: The requested ECS instance type is out of stock.
        # - NotAuthorized: Unauthorized.
        # - QuotaExceeded: Quota exceeded.
        # - OperationDenied: Operation denied.
        # - AccountException: Account exception.
        # - NodeFailure: ECS node failure.
        # - BootstrapFailure: Bootstrap failure.
        # - ValidationFail: Business logic validation failure.
        # - ServiceFailure: Dependent service failure.
        # - InternalError: Internal error.
        self.code = code
        # The status change message.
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

