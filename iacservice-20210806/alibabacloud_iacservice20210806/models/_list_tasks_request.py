# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_iacservice20210806 import models as main_models
from darabonba.model import DaraModel

class ListTasksRequest(DaraModel):
    def __init__(
        self,
        group_id: str = None,
        keyword: str = None,
        kms_key_id: str = None,
        module_id: str = None,
        page_number: int = None,
        page_size: int = None,
        project_id: str = None,
        status: str = None,
        tag: List[main_models.ListTasksRequestTag] = None,
        task_id: str = None,
    ):
        # The group ID.
        self.group_id = group_id
        # The keyword used to perform a fuzzy search by task ID or task name.
        self.keyword = keyword
        # The KMS key ID.
        self.kms_key_id = kms_key_id
        # The module ID.
        self.module_id = module_id
        # The page number. Default value: 1.
        self.page_number = page_number
        # The number of results to return per page. Default value: 20. Minimum value: 1. Maximum value: 100.
        self.page_size = page_size
        # The project ID.
        self.project_id = project_id
        # The job status. Valid values:
        # - Planning: The job is in the plan execution phase.
        # - Planned: The job has completed the plan execution.
        # - PlannedAndFinished: The job is in the final state because no differences are found after the plan execution.
        # - Applying: The job is in the apply execution phase.
        # - Applied: The job has completed the apply execution.
        # - Errored: The job has encountered an error during execution and entered the final state.
        self.status = status
        # The list of task tags.
        self.tag = tag
        # The task ID.
        self.task_id = task_id

    def validate(self):
        if self.tag:
            for v1 in self.tag:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.group_id is not None:
            result['groupId'] = self.group_id

        if self.keyword is not None:
            result['keyword'] = self.keyword

        if self.kms_key_id is not None:
            result['kmsKeyId'] = self.kms_key_id

        if self.module_id is not None:
            result['moduleId'] = self.module_id

        if self.page_number is not None:
            result['pageNumber'] = self.page_number

        if self.page_size is not None:
            result['pageSize'] = self.page_size

        if self.project_id is not None:
            result['projectId'] = self.project_id

        if self.status is not None:
            result['status'] = self.status

        result['tag'] = []
        if self.tag is not None:
            for k1 in self.tag:
                result['tag'].append(k1.to_map() if k1 else None)

        if self.task_id is not None:
            result['taskId'] = self.task_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('groupId') is not None:
            self.group_id = m.get('groupId')

        if m.get('keyword') is not None:
            self.keyword = m.get('keyword')

        if m.get('kmsKeyId') is not None:
            self.kms_key_id = m.get('kmsKeyId')

        if m.get('moduleId') is not None:
            self.module_id = m.get('moduleId')

        if m.get('pageNumber') is not None:
            self.page_number = m.get('pageNumber')

        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')

        if m.get('projectId') is not None:
            self.project_id = m.get('projectId')

        if m.get('status') is not None:
            self.status = m.get('status')

        self.tag = []
        if m.get('tag') is not None:
            for k1 in m.get('tag'):
                temp_model = main_models.ListTasksRequestTag()
                self.tag.append(temp_model.from_map(k1))

        if m.get('taskId') is not None:
            self.task_id = m.get('taskId')

        return self

class ListTasksRequestTag(DaraModel):
    def __init__(
        self,
        tag_key: str = None,
        tag_value: str = None,
    ):
        # The tag key of the task.
        self.tag_key = tag_key
        # The tag value of the task.
        self.tag_value = tag_value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.tag_key is not None:
            result['tagKey'] = self.tag_key

        if self.tag_value is not None:
            result['tagValue'] = self.tag_value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('tagKey') is not None:
            self.tag_key = m.get('tagKey')

        if m.get('tagValue') is not None:
            self.tag_value = m.get('tagValue')

        return self

