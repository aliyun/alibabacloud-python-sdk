# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_imagesearch20201214 import models as main_models
from darabonba.model import DaraModel

class IncreaseInstanceResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.IncreaseInstanceResponseBodyData = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The task execution result.
        self.data = data
        # The ID of the request.
        self.request_id = request_id
        # Indicates whether the request is successful.
        self.success = success

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data is not None:
            result['Data'] = self.data.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Data') is not None:
            temp_model = main_models.IncreaseInstanceResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class IncreaseInstanceResponseBodyData(DaraModel):
    def __init__(
        self,
        id: str = None,
        increment_status: str = None,
    ):
        # The ID of the task.
        self.id = id
        # The status of the batch task. Valid values:
        # - PROCESSING: The task is being processed.
        # - FAIL: The task failed.
        # - SUCCESS: The task is completed.
        self.increment_status = increment_status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.id is not None:
            result['Id'] = self.id

        if self.increment_status is not None:
            result['IncrementStatus'] = self.increment_status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('IncrementStatus') is not None:
            self.increment_status = m.get('IncrementStatus')

        return self

