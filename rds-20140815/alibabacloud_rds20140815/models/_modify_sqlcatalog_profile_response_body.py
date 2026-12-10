# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ModifySQLCatalogProfileResponseBody(DaraModel):
    def __init__(
        self,
        profile_version: int = None,
        request_id: str = None,
        status: str = None,
        task_id: str = None,
        template_id: str = None,
    ):
        # The current version of the profile and user edits. When you modify the profile, set ExpectedProfileVersion to the most recently read version.
        self.profile_version = profile_version
        # The request ID, used for troubleshooting. This is not an asynchronous task ID.
        self.request_id = request_id
        # The status of the current object. For a profile task, READY indicates that the task is complete, whereas PENDING or PROCESSING indicates that the task is accepted or being executed. For the data watermark status, you must check it together with CompleteThrough.
        self.status = status
        # The asynchronous task identifier. Use DescribeTaskInfo to query switch tasks. For profile tasks, read the result back by using ProfileStatus and ProfileTaskId in the template details.
        self.task_id = task_id
        # The SQL template identifier, in the format of t2_ followed by 64 lowercase hexadecimal characters. You can obtain this identifier from the template list of the current instance.
        self.template_id = template_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.profile_version is not None:
            result['ProfileVersion'] = self.profile_version

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.status is not None:
            result['Status'] = self.status

        if self.task_id is not None:
            result['TaskId'] = self.task_id

        if self.template_id is not None:
            result['TemplateId'] = self.template_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ProfileVersion') is not None:
            self.profile_version = m.get('ProfileVersion')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('TaskId') is not None:
            self.task_id = m.get('TaskId')

        if m.get('TemplateId') is not None:
            self.template_id = m.get('TemplateId')

        return self

