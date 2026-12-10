# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_rds20140815 import models as main_models
from darabonba.model import DaraModel

class GenerateSQLCatalogProfilesResponseBody(DaraModel):
    def __init__(
        self,
        request_id: str = None,
        tasks: List[main_models.GenerateSQLCatalogProfilesResponseBodyTasks] = None,
    ):
        # The request ID, which is used for troubleshooting. This is not an asynchronous task ID.
        self.request_id = request_id
        # The asynchronous profile tasks for each template.
        self.tasks = tasks

    def validate(self):
        if self.tasks:
            for v1 in self.tasks:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.request_id is not None:
            result['RequestId'] = self.request_id

        result['Tasks'] = []
        if self.tasks is not None:
            for k1 in self.tasks:
                result['Tasks'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        self.tasks = []
        if m.get('Tasks') is not None:
            for k1 in m.get('Tasks'):
                temp_model = main_models.GenerateSQLCatalogProfilesResponseBodyTasks()
                self.tasks.append(temp_model.from_map(k1))

        return self

class GenerateSQLCatalogProfilesResponseBodyTasks(DaraModel):
    def __init__(
        self,
        status: str = None,
        task_id: str = None,
        template_id: str = None,
    ):
        # The status of the current object. For a profile task, READY indicates that the task is complete, and PENDING or PROCESSING indicates that the task is accepted or in progress. To check the data progress status, you must also refer to CompleteThrough.
        self.status = status
        # The asynchronous task identifier. For switch tasks, use DescribeTaskInfo to query the task. For profile tasks, retrieve the status by reading ProfileStatus and ProfileTaskId in the template details.
        self.task_id = task_id
        # The SQL template identifier. The format is t2_ followed by 64 lowercase hexadecimal characters. It is obtained from the template list of the current instance.
        self.template_id = template_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.status is not None:
            result['Status'] = self.status

        if self.task_id is not None:
            result['TaskId'] = self.task_id

        if self.template_id is not None:
            result['TemplateId'] = self.template_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('TaskId') is not None:
            self.task_id = m.get('TaskId')

        if m.get('TemplateId') is not None:
            self.template_id = m.get('TemplateId')

        return self

