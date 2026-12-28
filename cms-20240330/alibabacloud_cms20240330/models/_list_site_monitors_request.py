# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class ListSiteMonitorsRequest(DaraModel):
    def __init__(
        self,
        max_results: int = None,
        next_token: str = None,
        resource_group_id: str = None,
        tags: List[main_models.ListSiteMonitorsRequestTags] = None,
        task_id: str = None,
        task_labels: str = None,
        task_state: int = None,
        task_type: str = None,
    ):
        # The maximum number of tasks to return on a single page. If this parameter is omitted or set to 0, the value 10 is used. If the value exceeds 200, the value 200 is used.
        self.max_results = max_results
        # The pagination token. Omit this parameter for the first query. To query subsequent pages, keep the filter conditions and page size unchanged, and pass the nextToken value returned in the previous response as is.
        self.next_token = next_token
        # The ID of the resource group.
        self.resource_group_id = resource_group_id
        # The resource tags.
        self.tags = tags
        # The ID of the site monitoring task used for filtering. You can use the value from siteMonitors[].taskId in the response. Resource pagination supports only one task ID at a time.
        self.task_id = task_id
        # The JSON object string used to filter tasks by label. The keys of the object are label names, and the values are label values.
        self.task_labels = task_labels
        # Filters tasks by running status. A value of 1 indicates that the task is running.
        self.task_state = task_state
        # The type of the probe task used for filtering, such as HTTP, PING, or DNS.
        self.task_type = task_type

    def validate(self):
        if self.tags:
            for v1 in self.tags:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        if self.resource_group_id is not None:
            result['resourceGroupId'] = self.resource_group_id

        result['tags'] = []
        if self.tags is not None:
            for k1 in self.tags:
                result['tags'].append(k1.to_map() if k1 else None)

        if self.task_id is not None:
            result['taskId'] = self.task_id

        if self.task_labels is not None:
            result['taskLabels'] = self.task_labels

        if self.task_state is not None:
            result['taskState'] = self.task_state

        if self.task_type is not None:
            result['taskType'] = self.task_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        if m.get('resourceGroupId') is not None:
            self.resource_group_id = m.get('resourceGroupId')

        self.tags = []
        if m.get('tags') is not None:
            for k1 in m.get('tags'):
                temp_model = main_models.ListSiteMonitorsRequestTags()
                self.tags.append(temp_model.from_map(k1))

        if m.get('taskId') is not None:
            self.task_id = m.get('taskId')

        if m.get('taskLabels') is not None:
            self.task_labels = m.get('taskLabels')

        if m.get('taskState') is not None:
            self.task_state = m.get('taskState')

        if m.get('taskType') is not None:
            self.task_type = m.get('taskType')

        return self

class ListSiteMonitorsRequestTags(DaraModel):
    def __init__(
        self,
        key: str = None,
        value: str = None,
    ):
        # The key of the resource tag used for filtering.
        self.key = key
        # The value of the resource tag used for filtering, paired with the key of the same tag.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.key is not None:
            result['key'] = self.key

        if self.value is not None:
            result['value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('key') is not None:
            self.key = m.get('key')

        if m.get('value') is not None:
            self.value = m.get('value')

        return self

