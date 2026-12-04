# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class DescribeCreditDetailRequest(DaraModel):
    def __init__(
        self,
        agent_types: List[str] = None,
        end_time: int = None,
        instance_ids: List[str] = None,
        max_results: int = None,
        next_token: str = None,
        package_ids: List[str] = None,
        page_num: str = None,
        page_size: str = None,
        start_time: int = None,
        task_ids: List[str] = None,
        user_disk_ids: List[str] = None,
    ):
        # The list of agent types used to filter credit change records by agent type.
        self.agent_types = agent_types
        # The end time. The time is a UNIX timestamp in milliseconds.
        self.end_time = end_time
        # The list of instance IDs.
        self.instance_ids = instance_ids
        # The maximum number of entries to return in the current request.
        self.max_results = max_results
        # The token for the next query. If the current query does not return all results, the returned NextToken is not empty. You can include the returned NextToken in the next request to continue the query.
        self.next_token = next_token
        # The list of package IDs.
        self.package_ids = package_ids
        # The page number. Default value: 1.
        self.page_num = page_num
        # The number of entries per page.
        self.page_size = page_size
        # The start time. The time is a UNIX timestamp in milliseconds.
        self.start_time = start_time
        # The list of task IDs used to filter credit details by task.
        self.task_ids = task_ids
        # The list of user data cloud disk IDs. Credit details for dual-disk instances are aggregated by disk. This parameter can be used together with InstanceIds.
        self.user_disk_ids = user_disk_ids

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.agent_types is not None:
            result['AgentTypes'] = self.agent_types

        if self.end_time is not None:
            result['EndTime'] = self.end_time

        if self.instance_ids is not None:
            result['InstanceIds'] = self.instance_ids

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.package_ids is not None:
            result['PackageIds'] = self.package_ids

        if self.page_num is not None:
            result['PageNum'] = self.page_num

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.start_time is not None:
            result['StartTime'] = self.start_time

        if self.task_ids is not None:
            result['TaskIds'] = self.task_ids

        if self.user_disk_ids is not None:
            result['UserDiskIds'] = self.user_disk_ids

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AgentTypes') is not None:
            self.agent_types = m.get('AgentTypes')

        if m.get('EndTime') is not None:
            self.end_time = m.get('EndTime')

        if m.get('InstanceIds') is not None:
            self.instance_ids = m.get('InstanceIds')

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('PackageIds') is not None:
            self.package_ids = m.get('PackageIds')

        if m.get('PageNum') is not None:
            self.page_num = m.get('PageNum')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        if m.get('TaskIds') is not None:
            self.task_ids = m.get('TaskIds')

        if m.get('UserDiskIds') is not None:
            self.user_disk_ids = m.get('UserDiskIds')

        return self

