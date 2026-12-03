# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateProtectionGroupResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        message: str = None,
        protection_group_id: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The return code. The value is 200 if the call succeeds. If the call fails, the value is the numeric string of the error code.
        self.code = code
        # The return message. The value is successful if the call succeeds. If the call fails, the value is the error description.
        self.message = message
        # The ID of the protection group.
        self.protection_group_id = protection_group_id
        # The request ID. The ID is generated and forwarded by the POP gateway for troubleshooting.
        self.request_id = request_id
        # Indicates whether the call was successful. If the value is false, the gateway maps the Code and Message fields to an API error.
        self.success = success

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

        if self.protection_group_id is not None:
            result['ProtectionGroupId'] = self.protection_group_id

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('ProtectionGroupId') is not None:
            self.protection_group_id = m.get('ProtectionGroupId')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

