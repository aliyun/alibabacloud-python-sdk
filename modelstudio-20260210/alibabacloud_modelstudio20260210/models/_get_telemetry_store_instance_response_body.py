# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_modelstudio20260210 import models as main_models
from darabonba.model import DaraModel

class GetTelemetryStoreInstanceResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.GetTelemetryStoreInstanceResponseBodyData = None,
        error_message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The business error code. This parameter is usually empty or not returned when the request is successful.
        self.code = code
        # The underlying Simple Log Service and observability storage instance status.
        self.data = data
        # The business error message. This parameter is usually empty or not returned when the request is successful. The language of the message is determined by the `locale` parameter.
        self.error_message = error_message
        # The request ID, which is used to locate and troubleshoot issues.
        self.request_id = request_id
        # Indicates whether the request was processed successfully. Valid values: `true` for success and `false` for failure.
        self.success = success

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['code'] = self.code

        if self.data is not None:
            result['data'] = self.data.to_map()

        if self.error_message is not None:
            result['errorMessage'] = self.error_message

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.success is not None:
            result['success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')

        if m.get('data') is not None:
            temp_model = main_models.GetTelemetryStoreInstanceResponseBodyData()
            self.data = temp_model.from_map(m.get('data'))

        if m.get('errorMessage') is not None:
            self.error_message = m.get('errorMessage')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('success') is not None:
            self.success = m.get('success')

        return self

class GetTelemetryStoreInstanceResponseBodyData(DaraModel):
    def __init__(
        self,
        instance_info: main_models.GetTelemetryStoreInstanceResponseBodyDataInstanceInfo = None,
        instance_status: str = None,
        service_open_status: bool = None,
    ):
        # The storage instance information. This parameter may be empty if the instance is not ready.
        self.instance_info = instance_info
        # The storage instance status. Valid values: `NotExist` (no instance found), `NotReady` (the instance is in initialization or is temporarily unavailable for queries), and `Ready` (the instance is ready). This parameter may be empty if the underlying service is not activated.
        self.instance_status = instance_status
        # Indicates whether Simple Log Service is activated. If the value is `false`, activate Simple Log Service first. This status does not indicate whether the log delivery switch for the workspace is enabled.
        self.service_open_status = service_open_status

    def validate(self):
        if self.instance_info:
            self.instance_info.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.instance_info is not None:
            result['instanceInfo'] = self.instance_info.to_map()

        if self.instance_status is not None:
            result['instanceStatus'] = self.instance_status

        if self.service_open_status is not None:
            result['serviceOpenStatus'] = self.service_open_status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('instanceInfo') is not None:
            temp_model = main_models.GetTelemetryStoreInstanceResponseBodyDataInstanceInfo()
            self.instance_info = temp_model.from_map(m.get('instanceInfo'))

        if m.get('instanceStatus') is not None:
            self.instance_status = m.get('instanceStatus')

        if m.get('serviceOpenStatus') is not None:
            self.service_open_status = m.get('serviceOpenStatus')

        return self

class GetTelemetryStoreInstanceResponseBodyDataInstanceInfo(DaraModel):
    def __init__(
        self,
        instance_id: str = None,
    ):
        # The storage instance ID. In Simple Log Service scenarios, the format is `project/logstore`.
        self.instance_id = instance_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.instance_id is not None:
            result['instanceId'] = self.instance_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('instanceId') is not None:
            self.instance_id = m.get('instanceId')

        return self

