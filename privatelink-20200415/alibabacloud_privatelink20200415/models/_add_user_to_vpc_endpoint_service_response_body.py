# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class AddUserToVpcEndpointServiceResponseBody(DaraModel):
    def __init__(
        self,
        request_id: str = None,
        user_arn: str = None,
        user_id: int = None,
    ):
        # The ID of the request.
        self.request_id = request_id
        # The service whitelist in ARN format that is added in this authorization.
        self.user_arn = user_arn
        # The service whitelist in UID format that is added in this authorization.
        self.user_id = user_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.user_arn is not None:
            result['userARN'] = self.user_arn

        if self.user_id is not None:
            result['userId'] = self.user_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('userARN') is not None:
            self.user_arn = m.get('userARN')

        if m.get('userId') is not None:
            self.user_id = m.get('userId')

        return self

