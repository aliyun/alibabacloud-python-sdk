# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class ListSiteMonitorsResponseBody(DaraModel):
    def __init__(
        self,
        max_results: int = None,
        next_token: str = None,
        page_number: str = None,
        request_id: str = None,
        site_monitors: List[main_models.ListSiteMonitorsResponseBodySiteMonitors] = None,
        total_count: int = None,
    ):
        # The maximum number of entries returned on a single page for this query.
        self.max_results = max_results
        # The pagination token used to query the next page. Pass this value as is to the nextToken parameter in the next request.
        self.next_token = next_token
        # The page number in the paginated results, returned as a string. When filtering by resource group or resource tag, 1 is returned. To continue querying, use nextToken.
        self.page_number = page_number
        # The unique identifier of the request, which can be used to query call records and troubleshoot issues.
        self.request_id = request_id
        # The list of site monitoring tasks returned by this query.
        self.site_monitors = site_monitors
        # The total number of tasks that meet the query conditions.
        self.total_count = total_count

    def validate(self):
        if self.site_monitors:
            for v1 in self.site_monitors:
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

        if self.page_number is not None:
            result['pageNumber'] = self.page_number

        if self.request_id is not None:
            result['requestId'] = self.request_id

        result['siteMonitors'] = []
        if self.site_monitors is not None:
            for k1 in self.site_monitors:
                result['siteMonitors'].append(k1.to_map() if k1 else None)

        if self.total_count is not None:
            result['totalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        if m.get('pageNumber') is not None:
            self.page_number = m.get('pageNumber')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        self.site_monitors = []
        if m.get('siteMonitors') is not None:
            for k1 in m.get('siteMonitors'):
                temp_model = main_models.ListSiteMonitorsResponseBodySiteMonitors()
                self.site_monitors.append(temp_model.from_map(k1))

        if m.get('totalCount') is not None:
            self.total_count = m.get('totalCount')

        return self

class ListSiteMonitorsResponseBodySiteMonitors(DaraModel):
    def __init__(
        self,
        address: str = None,
        agent_group: str = None,
        create_time: str = None,
        interval: int = None,
        option: str = None,
        region_id: str = None,
        resource_group_id: str = None,
        tags: List[main_models.ListSiteMonitorsResponseBodySiteMonitorsTags] = None,
        task_id: str = None,
        task_name: str = None,
        task_state: int = None,
        task_type: str = None,
        update_time: str = None,
    ):
        # The address of the monitored object for the node. The address format varies depending on the probe task type.
        self.address = address
        # The type of the detection point group that executes the probe. A value of PC indicates a PC detection point group.
        self.agent_group = agent_group
        # The time when the site monitoring task was created, returned as a datetime string.
        self.create_time = create_time
        # The interval for scheduled probing. The interval is measured in minutes for minute-level tasks and in milliseconds for millisecond-level tasks. A value of 0 indicates a one-time probe.
        self.interval = interval
        # The probe task configuration, returned as a JSON string. The configuration content varies depending on the task type. For example, HTTP probes can include the request method and timeout period.
        self.option = option
        # The region of the resource.
        self.region_id = region_id
        # The ID of the resource group.
        self.resource_group_id = resource_group_id
        # The resource tags.
        self.tags = tags
        # The ID of the site monitoring task, which can be used as a filter value for the taskId request parameter.
        self.task_id = task_id
        # The name of the site monitoring task.
        self.task_name = task_name
        # The running status of the site monitoring task. A value of 1 indicates that the task is running.
        self.task_state = task_state
        # The probe type of the site monitoring task, such as HTTP, PING, or DNS.
        self.task_type = task_type
        # The time when the site monitoring task record was updated, returned as a datetime string.
        self.update_time = update_time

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
        if self.address is not None:
            result['address'] = self.address

        if self.agent_group is not None:
            result['agentGroup'] = self.agent_group

        if self.create_time is not None:
            result['createTime'] = self.create_time

        if self.interval is not None:
            result['interval'] = self.interval

        if self.option is not None:
            result['option'] = self.option

        if self.region_id is not None:
            result['regionId'] = self.region_id

        if self.resource_group_id is not None:
            result['resourceGroupId'] = self.resource_group_id

        result['tags'] = []
        if self.tags is not None:
            for k1 in self.tags:
                result['tags'].append(k1.to_map() if k1 else None)

        if self.task_id is not None:
            result['taskId'] = self.task_id

        if self.task_name is not None:
            result['taskName'] = self.task_name

        if self.task_state is not None:
            result['taskState'] = self.task_state

        if self.task_type is not None:
            result['taskType'] = self.task_type

        if self.update_time is not None:
            result['updateTime'] = self.update_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('address') is not None:
            self.address = m.get('address')

        if m.get('agentGroup') is not None:
            self.agent_group = m.get('agentGroup')

        if m.get('createTime') is not None:
            self.create_time = m.get('createTime')

        if m.get('interval') is not None:
            self.interval = m.get('interval')

        if m.get('option') is not None:
            self.option = m.get('option')

        if m.get('regionId') is not None:
            self.region_id = m.get('regionId')

        if m.get('resourceGroupId') is not None:
            self.resource_group_id = m.get('resourceGroupId')

        self.tags = []
        if m.get('tags') is not None:
            for k1 in m.get('tags'):
                temp_model = main_models.ListSiteMonitorsResponseBodySiteMonitorsTags()
                self.tags.append(temp_model.from_map(k1))

        if m.get('taskId') is not None:
            self.task_id = m.get('taskId')

        if m.get('taskName') is not None:
            self.task_name = m.get('taskName')

        if m.get('taskState') is not None:
            self.task_state = m.get('taskState')

        if m.get('taskType') is not None:
            self.task_type = m.get('taskType')

        if m.get('updateTime') is not None:
            self.update_time = m.get('updateTime')

        return self

class ListSiteMonitorsResponseBodySiteMonitorsTags(DaraModel):
    def __init__(
        self,
        key: str = None,
        value: str = None,
    ):
        # The key of the resource tag.
        self.key = key
        # The value of the resource tag, paired with the key of the same tag.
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

