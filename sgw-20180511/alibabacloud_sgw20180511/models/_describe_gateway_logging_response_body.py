# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeGatewayLoggingResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        gateway_logging_status: str = None,
        message: str = None,
        request_id: str = None,
        sls_logstore: str = None,
        sls_project: str = None,
        success: bool = None,
    ):
        # The status code. The status code 200 indicates that the request was successful.
        self.code = code
        # The logging status of the gateway. Valid values:
        # 
        # *   None: Logging is not configured for the gateway.
        # *   Enabled: Logging is enabled.
        # *   Disabled: Logging is disabled.
        self.gateway_logging_status = gateway_logging_status
        # The returned message.
        self.message = message
        # The request ID.
        self.request_id = request_id
        # The Logstore name.
        self.sls_logstore = sls_logstore
        # The project name.
        self.sls_project = sls_project
        # Indicates whether the request was successful.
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

        if self.gateway_logging_status is not None:
            result['GatewayLoggingStatus'] = self.gateway_logging_status

        if self.message is not None:
            result['Message'] = self.message

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.sls_logstore is not None:
            result['SlsLogstore'] = self.sls_logstore

        if self.sls_project is not None:
            result['SlsProject'] = self.sls_project

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('GatewayLoggingStatus') is not None:
            self.gateway_logging_status = m.get('GatewayLoggingStatus')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('SlsLogstore') is not None:
            self.sls_logstore = m.get('SlsLogstore')

        if m.get('SlsProject') is not None:
            self.sls_project = m.get('SlsProject')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

