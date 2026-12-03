# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateZoneMappingResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
        zone_mapping_id: str = None,
    ):
        # The return code. The value is 200 if the call is successful, or a numeric string representing the error code if the call fails.
        self.code = code
        # The return message. The value is successful if the call is successful, or the error description if the call fails.
        self.message = message
        # The request ID. This ID is generated and passed through by the POP gateway for troubleshooting.
        self.request_id = request_id
        # Indicates whether the call was successful. If the value is false, the gateway maps the response to an API error based on Code and Message.
        self.success = success
        # The ID of the zone mapping.
        self.zone_mapping_id = zone_mapping_id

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

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        if self.zone_mapping_id is not None:
            result['ZoneMappingId'] = self.zone_mapping_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        if m.get('ZoneMappingId') is not None:
            self.zone_mapping_id = m.get('ZoneMappingId')

        return self

