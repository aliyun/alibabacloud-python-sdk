# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict, Any

from alibabacloud_starops20260428 import models as main_models
from darabonba.model import DaraModel

class ListMissionsResponseBody(DaraModel):
    def __init__(
        self,
        max_results: int = None,
        missions: List[main_models.ListMissionsResponseBodyMissions] = None,
        next_token: str = None,
        request_id: str = None,
        total: int = None,
    ):
        # The actual maximum number of records returned per page for this query.
        self.max_results = max_results
        # The list of mission summaries.
        self.missions = missions
        # The pagination cursor token for the next page. This field is empty if no more results are available.
        self.next_token = next_token
        # The request ID.
        self.request_id = request_id
        # The total number of missions that meet the filter criteria.
        self.total = total

    def validate(self):
        if self.missions:
            for v1 in self.missions:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.max_results is not None:
            result['maxResults'] = self.max_results

        result['missions'] = []
        if self.missions is not None:
            for k1 in self.missions:
                result['missions'].append(k1.to_map() if k1 else None)

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.total is not None:
            result['total'] = self.total

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        self.missions = []
        if m.get('missions') is not None:
            for k1 in m.get('missions'):
                temp_model = main_models.ListMissionsResponseBodyMissions()
                self.missions.append(temp_model.from_map(k1))

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('total') is not None:
            self.total = m.get('total')

        return self

class ListMissionsResponseBodyMissions(DaraModel):
    def __init__(
        self,
        cloud_product: str = None,
        create_time: str = None,
        digital_employee_name: str = None,
        display_name: str = None,
        enabled: bool = None,
        name: str = None,
        notification_policy: main_models.ListMissionsResponseBodyMissionsNotificationPolicy = None,
        update_time: str = None,
        variables: Dict[str, Any] = None,
    ):
        # The identifier of the Alibaba Cloud service that hosts the mission. This field is read-only and is empty for regular missions.
        self.cloud_product = cloud_product
        # The time when the mission was created. The time is in the ISO 8601 UTC format (YYYY-MM-DDTHH:mm:ssZ).
        # 
        # Use the UTC time format: yyyy-MM-ddTHH:mmZ
        self.create_time = create_time
        # The name of the associated digital employee.
        self.digital_employee_name = digital_employee_name
        # The display name of the mission.
        self.display_name = display_name
        # Specifies whether the mission is enabled overall.
        self.enabled = enabled
        # The mission name. The name can contain lowercase letters, digits, hyphens (-), and underscores (_). It must start with a lowercase letter or a digit and can be up to 64 characters in length.
        self.name = name
        # The notification policy configuration for the mission, including the event routing region, workspace, and human-in-the-loop (HIL) notification channels.
        self.notification_policy = notification_policy
        # The time when the mission was last updated. The time is in the ISO 8601 UTC format (YYYY-MM-DDTHH:mm:ssZ).
        # 
        # Use the UTC time format: yyyy-MM-ddTHH:mmZ
        self.update_time = update_time
        # The custom variables at the mission level. The variables are key-value pairs in a JSON object, where the values are strings.
        self.variables = variables

    def validate(self):
        if self.notification_policy:
            self.notification_policy.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cloud_product is not None:
            result['cloudProduct'] = self.cloud_product

        if self.create_time is not None:
            result['createTime'] = self.create_time

        if self.digital_employee_name is not None:
            result['digitalEmployeeName'] = self.digital_employee_name

        if self.display_name is not None:
            result['displayName'] = self.display_name

        if self.enabled is not None:
            result['enabled'] = self.enabled

        if self.name is not None:
            result['name'] = self.name

        if self.notification_policy is not None:
            result['notificationPolicy'] = self.notification_policy.to_map()

        if self.update_time is not None:
            result['updateTime'] = self.update_time

        if self.variables is not None:
            result['variables'] = self.variables

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('cloudProduct') is not None:
            self.cloud_product = m.get('cloudProduct')

        if m.get('createTime') is not None:
            self.create_time = m.get('createTime')

        if m.get('digitalEmployeeName') is not None:
            self.digital_employee_name = m.get('digitalEmployeeName')

        if m.get('displayName') is not None:
            self.display_name = m.get('displayName')

        if m.get('enabled') is not None:
            self.enabled = m.get('enabled')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('notificationPolicy') is not None:
            temp_model = main_models.ListMissionsResponseBodyMissionsNotificationPolicy()
            self.notification_policy = temp_model.from_map(m.get('notificationPolicy'))

        if m.get('updateTime') is not None:
            self.update_time = m.get('updateTime')

        if m.get('variables') is not None:
            self.variables = m.get('variables')

        return self

class ListMissionsResponseBodyMissionsNotificationPolicy(DaraModel):
    def __init__(
        self,
        hil_channels: Dict[str, List[main_models.MissionConnectorTarget]] = None,
        region: str = None,
        workspace: str = None,
    ):
        # The mapping of human-in-the-loop (HIL) interactive card receiving targets, grouped by IM platform identifier. The identifiers are in lowercase and support dingtalk, feishu, lark, wecom, slack, and msteams.
        self.hil_channels = hil_channels
        # The ID of the region associated with the notification policy. It must be specified together with the workspace.
        self.region = region
        # The name of the observability workspace associated with the notification policy. It must be specified together with the region.
        self.workspace = workspace

    def validate(self):
        if self.hil_channels:
            for v1 in self.hil_channels.values():
                for v2 in v1:
                     if v2:
                        v2.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['hilChannels'] = {}
        if self.hil_channels is not None:
            for k1, v1 in self.hil_channels.items():
                l1 = []
                for k2 in v1:
                    l1.append(k2.to_map() if k2 else None)
                result['hilChannels'][k1] = l1

        if self.region is not None:
            result['region'] = self.region

        if self.workspace is not None:
            result['workspace'] = self.workspace

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.hil_channels = {}
        if m.get('hilChannels') is not None:
            for k1, v1 in m.get('hilChannels').items():
                l1 = []
                for k2 in v1:
                    temp_model = main_models.MissionConnectorTarget()
                    l1.append(temp_model.from_map(k2))
                self.hil_channels[k1] = l1

        if m.get('region') is not None:
            self.region = m.get('region')

        if m.get('workspace') is not None:
            self.workspace = m.get('workspace')

        return self

