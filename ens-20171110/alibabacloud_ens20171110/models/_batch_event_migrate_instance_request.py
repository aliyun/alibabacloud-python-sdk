# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_ens20171110 import models as main_models
from darabonba.model import DaraModel

class BatchEventMigrateInstanceRequest(DaraModel):
    def __init__(
        self,
        event_infos: List[main_models.BatchEventMigrateInstanceRequestEventInfos] = None,
    ):
        # The event list.
        self.event_infos = event_infos

    def validate(self):
        if self.event_infos:
            for v1 in self.event_infos:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['EventInfos'] = []
        if self.event_infos is not None:
            for k1 in self.event_infos:
                result['EventInfos'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.event_infos = []
        if m.get('EventInfos') is not None:
            for k1 in m.get('EventInfos'):
                temp_model = main_models.BatchEventMigrateInstanceRequestEventInfos()
                self.event_infos.append(temp_model.from_map(k1))

        return self

class BatchEventMigrateInstanceRequestEventInfos(DaraModel):
    def __init__(
        self,
        data_policy: str = None,
        event_id: str = None,
        ops_type: str = None,
        password: str = None,
        plan_time: int = None,
        plan_utc_time: str = None,
        resource_id: str = None,
    ):
        # The data migration policy. Valid values:
        # - abandon: Does not migrate data. This is the default value.
        # - force_transfer: Performs forcible migration of EPS resource.
        # - try_transfer: Attempts to migrate data.
        self.data_policy = data_policy
        # The event ID.
        # 
        # This parameter is required.
        self.event_id = event_id
        # The O&M task type. Valid values:
        # - immediate: Executes the task immediately.
        # - scheduled: Executes the task at a scheduled time.
        # 
        # This parameter is required.
        self.ops_type = ops_type
        # The instance password. This parameter is optional. If you do not specify this parameter, a random password is used. The password must be 8 to 30 characters in length and must contain uppercase letters, lowercase letters, and digits. Note: You cannot specify a password for scheduled execution.
        self.password = password
        # The scheduled execution time. The value is a timestamp in milliseconds. This parameter is required when OpsType is set to scheduled. This parameter is deprecated. Use PlanUtcTime instead.
        self.plan_time = plan_time
        # The scheduled execution time in UTC. The format is YYYY-MM-DDThh:mm:ssZ. This parameter is required when OpsType is set to scheduled. If both PlanUtcTime and PlanTime are specified, PlanUtcTime takes precedence.
        self.plan_utc_time = plan_utc_time
        # The resource ID.
        # 
        # This parameter is required.
        self.resource_id = resource_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data_policy is not None:
            result['DataPolicy'] = self.data_policy

        if self.event_id is not None:
            result['EventId'] = self.event_id

        if self.ops_type is not None:
            result['OpsType'] = self.ops_type

        if self.password is not None:
            result['Password'] = self.password

        if self.plan_time is not None:
            result['PlanTime'] = self.plan_time

        if self.plan_utc_time is not None:
            result['PlanUtcTime'] = self.plan_utc_time

        if self.resource_id is not None:
            result['ResourceId'] = self.resource_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DataPolicy') is not None:
            self.data_policy = m.get('DataPolicy')

        if m.get('EventId') is not None:
            self.event_id = m.get('EventId')

        if m.get('OpsType') is not None:
            self.ops_type = m.get('OpsType')

        if m.get('Password') is not None:
            self.password = m.get('Password')

        if m.get('PlanTime') is not None:
            self.plan_time = m.get('PlanTime')

        if m.get('PlanUtcTime') is not None:
            self.plan_utc_time = m.get('PlanUtcTime')

        if m.get('ResourceId') is not None:
            self.resource_id = m.get('ResourceId')

        return self

