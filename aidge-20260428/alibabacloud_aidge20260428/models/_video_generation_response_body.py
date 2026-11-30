# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict

from alibabacloud_aidge20260428 import models as main_models
from darabonba.model import DaraModel

class VideoGenerationResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.VideoGenerationResponseBodyData = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The response code. A value of success indicates that the call is successful, and a value of failed indicates that the call fails.
        self.code = code
        # The struct information of the returned result.
        self.data = data
        # The returned message. An error message is returned when the call fails.
        self.message = message
        # The request ID, which is used to identify a unique request call.
        self.request_id = request_id
        # Indicates whether the call is successful. A value of true indicates success, and a value of false indicates failure.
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
            result['Code'] = self.code

        if self.data is not None:
            result['Data'] = self.data.to_map()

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

        if m.get('Data') is not None:
            temp_model = main_models.VideoGenerationResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class VideoGenerationResponseBodyData(DaraModel):
    def __init__(
        self,
        task_id: str = None,
        usage_map: Dict[str, int] = None,
    ):
        # The downstream task ID.
        self.task_id = task_id
        # The metering and usage information. For the camera_motion mode, ProcessedVideoDurationSeconds indicates the total duration of the actually generated video: 5 seconds when a single stream is successfully generated, and 10 seconds when both streams are successfully generated. It is not calculated based on the value of Output.Duration in the request.
        self.usage_map = usage_map

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.task_id is not None:
            result['TaskId'] = self.task_id

        if self.usage_map is not None:
            result['UsageMap'] = self.usage_map

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('TaskId') is not None:
            self.task_id = m.get('TaskId')

        if m.get('UsageMap') is not None:
            self.usage_map = m.get('UsageMap')

        return self

