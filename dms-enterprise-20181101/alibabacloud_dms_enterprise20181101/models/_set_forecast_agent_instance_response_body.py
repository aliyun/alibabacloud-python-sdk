# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_dms_enterprise20181101 import models as main_models
from darabonba.model import DaraModel

class SetForecastAgentInstanceResponseBody(DaraModel):
    def __init__(
        self,
        error_code: str = None,
        http_status_code: int = None,
        message: str = None,
        request_id: str = None,
        root: main_models.SetForecastAgentInstanceResponseBodyRoot = None,
        success: bool = None,
    ):
        # The error code.
        self.error_code = error_code
        # The HTTP status code.
        self.http_status_code = http_status_code
        # The error message returned when the operation fails.
        self.message = message
        # Id of the request
        self.request_id = request_id
        # The information related to Dify.
        self.root = root
        # Indicates whether the request is successful. Valid values:
        # - true: The request is successful.
        # - false: The request fails.
        self.success = success

    def validate(self):
        if self.root:
            self.root.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.error_code is not None:
            result['ErrorCode'] = self.error_code

        if self.http_status_code is not None:
            result['HttpStatusCode'] = self.http_status_code

        if self.message is not None:
            result['Message'] = self.message

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.root is not None:
            result['Root'] = self.root.to_map()

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ErrorCode') is not None:
            self.error_code = m.get('ErrorCode')

        if m.get('HttpStatusCode') is not None:
            self.http_status_code = m.get('HttpStatusCode')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Root') is not None:
            temp_model = main_models.SetForecastAgentInstanceResponseBodyRoot()
            self.root = temp_model.from_map(m.get('Root'))

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class SetForecastAgentInstanceResponseBodyRoot(DaraModel):
    def __init__(
        self,
        forecast_agent_identity: str = None,
        instance_uuid: str = None,
    ):
        # The identity identifier of the instance.
        self.forecast_agent_identity = forecast_agent_identity
        # The instance identity.
        self.instance_uuid = instance_uuid

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.forecast_agent_identity is not None:
            result['ForecastAgentIdentity'] = self.forecast_agent_identity

        if self.instance_uuid is not None:
            result['InstanceUuid'] = self.instance_uuid

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ForecastAgentIdentity') is not None:
            self.forecast_agent_identity = m.get('ForecastAgentIdentity')

        if m.get('InstanceUuid') is not None:
            self.instance_uuid = m.get('InstanceUuid')

        return self

