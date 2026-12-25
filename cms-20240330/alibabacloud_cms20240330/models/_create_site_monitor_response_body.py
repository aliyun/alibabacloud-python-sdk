# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class CreateSiteMonitorResponseBody(DaraModel):
    def __init__(
        self,
        request_id: str = None,
        task_info: main_models.CreateSiteMonitorResponseBodyTaskInfo = None,
    ):
        # The request ID of the API call.
        self.request_id = request_id
        # The information about the site monitoring task created in this request, including the task ID and task name.
        self.task_info = task_info

    def validate(self):
        if self.task_info:
            self.task_info.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.task_info is not None:
            result['taskInfo'] = self.task_info.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('taskInfo') is not None:
            temp_model = main_models.CreateSiteMonitorResponseBodyTaskInfo()
            self.task_info = temp_model.from_map(m.get('taskInfo'))

        return self

class CreateSiteMonitorResponseBodyTaskInfo(DaraModel):
    def __init__(
        self,
        task_id: str = None,
        task_name: str = None,
    ):
        # The ID of the site monitoring task created in this request.
        self.task_id = task_id
        # The name of the site monitoring task created in this request.
        self.task_name = task_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.task_id is not None:
            result['taskId'] = self.task_id

        if self.task_name is not None:
            result['taskName'] = self.task_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('taskId') is not None:
            self.task_id = m.get('taskId')

        if m.get('taskName') is not None:
            self.task_name = m.get('taskName')

        return self

