# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateNetworkMappingResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        message: str = None,
        network_mapping_id: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The return code. The value is 200 if the call is successful, or a numeric string representing the error code if the call fails.
        self.code = code
        # The return message. The value is successful if the call is successful, or the error description if the call fails.
        self.message = message
        # The ID of the network mapping.
        self.network_mapping_id = network_mapping_id
        # The ID of the request. The ID is generated and passed through by the POP gateway for troubleshooting.
        self.request_id = request_id
        # Indicates whether the call was successful. If the value is false, the gateway maps the response to an API error based on the Code and Message values.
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

        if self.network_mapping_id is not None:
            result['NetworkMappingId'] = self.network_mapping_id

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

        if m.get('NetworkMappingId') is not None:
            self.network_mapping_id = m.get('NetworkMappingId')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

