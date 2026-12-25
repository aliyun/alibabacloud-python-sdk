# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeAccountConfigResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        is_support_client_side_encryption: bool = None,
        is_support_elastic_gateway_beta: bool = None,
        is_support_gateway_logging: bool = None,
        is_support_server_side_encryption: bool = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The status code. A value of 200 indicates success, and other status codes indicate errors.
        self.code = code
        # **[Deprecated]**.
        self.is_support_client_side_encryption = is_support_client_side_encryption
        # **[Deprecated]**.
        self.is_support_elastic_gateway_beta = is_support_elastic_gateway_beta
        # Indicates whether the account supports gateway log monitoring. Valid values:
        # - true: Supported.
        # - false: Not supported.
        self.is_support_gateway_logging = is_support_gateway_logging
        # **[Deprecated]**.
        self.is_support_server_side_encryption = is_support_server_side_encryption
        # The description of the request result.
        self.message = message
        # The request ID.
        self.request_id = request_id
        # The request result. Valid values:
        # 
        # - true: The request succeeded.
        # - false: The request failed.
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

        if self.is_support_client_side_encryption is not None:
            result['IsSupportClientSideEncryption'] = self.is_support_client_side_encryption

        if self.is_support_elastic_gateway_beta is not None:
            result['IsSupportElasticGatewayBeta'] = self.is_support_elastic_gateway_beta

        if self.is_support_gateway_logging is not None:
            result['IsSupportGatewayLogging'] = self.is_support_gateway_logging

        if self.is_support_server_side_encryption is not None:
            result['IsSupportServerSideEncryption'] = self.is_support_server_side_encryption

        if self.message is not None:
            result['Message'] = self.message

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('IsSupportClientSideEncryption') is not None:
            self.is_support_client_side_encryption = m.get('IsSupportClientSideEncryption')

        if m.get('IsSupportElasticGatewayBeta') is not None:
            self.is_support_elastic_gateway_beta = m.get('IsSupportElasticGatewayBeta')

        if m.get('IsSupportGatewayLogging') is not None:
            self.is_support_gateway_logging = m.get('IsSupportGatewayLogging')

        if m.get('IsSupportServerSideEncryption') is not None:
            self.is_support_server_side_encryption = m.get('IsSupportServerSideEncryption')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

