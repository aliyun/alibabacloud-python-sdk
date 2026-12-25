# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class GetSiteMonitorResponseBody(DaraModel):
    def __init__(
        self,
        request_id: str = None,
        site_monitor: main_models.GetSiteMonitorResponseBodySiteMonitor = None,
    ):
        # The unique identifier of the API request, which can be used to locate the call.
        self.request_id = request_id
        # The details of the site monitoring task, including the probing configuration, scheduling settings, and task status.
        self.site_monitor = site_monitor

    def validate(self):
        if self.site_monitor:
            self.site_monitor.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.site_monitor is not None:
            result['siteMonitor'] = self.site_monitor.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('siteMonitor') is not None:
            temp_model = main_models.GetSiteMonitorResponseBodySiteMonitor()
            self.site_monitor = temp_model.from_map(m.get('siteMonitor'))

        return self

class GetSiteMonitorResponseBodySiteMonitor(DaraModel):
    def __init__(
        self,
        address: str = None,
        agent_group: str = None,
        custom_schedule: main_models.GetSiteMonitorResponseBodySiteMonitorCustomSchedule = None,
        interval: int = None,
        interval_unit: str = None,
        isp_cities: List[main_models.GetSiteMonitorResponseBodySiteMonitorIspCities] = None,
        option: str = None,
        region_id: str = None,
        resource_group_id: str = None,
        tags: List[main_models.GetSiteMonitorResponseBodySiteMonitorTags] = None,
        task_id: str = None,
        task_name: str = None,
        task_state: int = None,
        task_type: str = None,
        vpc_config: main_models.GetSiteMonitorResponseBodySiteMonitorVpcConfig = None,
    ):
        # The target address for task probing. HTTP(S) probing uses a URL, and PING probing uses a domain name or an IP address.
        self.address = address
        # The type of detection points used by the task. For example, `PC` indicates PC-based detection.
        self.agent_group = agent_group
        # The scheduling configuration for executing probing on specified days of the week and daily time periods.
        self.custom_schedule = custom_schedule
        # The probing interval value configured for the task. The `intervalUnit` parameter returns the unit marker.
        self.interval = interval
        # The unit marker of the probing interval returned by the API operation. `min` indicates minutes, and `ms` indicates milliseconds.
        self.interval_unit = interval_unit
        # The list of detection points used by the task, including the city, carrier, and node type of each detection point.
        self.isp_cities = isp_cities
        # The extended probing configuration of the task, returned as a JSON string. The configuration items vary depending on the task type.
        self.option = option
        # The region of the resource.
        self.region_id = region_id
        # The resource group ID.
        self.resource_group_id = resource_group_id
        # The resource tags.
        self.tags = tags
        # The returned ID of the site monitoring task, which corresponds to the `taskId` in the request path.
        self.task_id = task_id
        # The name of the site monitoring task.
        self.task_name = task_name
        # The status code of the site monitoring task. For example, `1` indicates that the task is enabled.
        self.task_state = task_state
        # The probing type of the site monitoring task. For example, `PING` indicates Ping probing.
        self.task_type = task_type
        # The internal network probing configuration in a VPC, including the VPC, vSwitch, security group, and region.
        self.vpc_config = vpc_config

    def validate(self):
        if self.custom_schedule:
            self.custom_schedule.validate()
        if self.isp_cities:
            for v1 in self.isp_cities:
                 if v1:
                    v1.validate()
        if self.tags:
            for v1 in self.tags:
                 if v1:
                    v1.validate()
        if self.vpc_config:
            self.vpc_config.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.address is not None:
            result['address'] = self.address

        if self.agent_group is not None:
            result['agentGroup'] = self.agent_group

        if self.custom_schedule is not None:
            result['customSchedule'] = self.custom_schedule.to_map()

        if self.interval is not None:
            result['interval'] = self.interval

        if self.interval_unit is not None:
            result['intervalUnit'] = self.interval_unit

        result['ispCities'] = []
        if self.isp_cities is not None:
            for k1 in self.isp_cities:
                result['ispCities'].append(k1.to_map() if k1 else None)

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

        if self.vpc_config is not None:
            result['vpcConfig'] = self.vpc_config.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('address') is not None:
            self.address = m.get('address')

        if m.get('agentGroup') is not None:
            self.agent_group = m.get('agentGroup')

        if m.get('customSchedule') is not None:
            temp_model = main_models.GetSiteMonitorResponseBodySiteMonitorCustomSchedule()
            self.custom_schedule = temp_model.from_map(m.get('customSchedule'))

        if m.get('interval') is not None:
            self.interval = m.get('interval')

        if m.get('intervalUnit') is not None:
            self.interval_unit = m.get('intervalUnit')

        self.isp_cities = []
        if m.get('ispCities') is not None:
            for k1 in m.get('ispCities'):
                temp_model = main_models.GetSiteMonitorResponseBodySiteMonitorIspCities()
                self.isp_cities.append(temp_model.from_map(k1))

        if m.get('option') is not None:
            self.option = m.get('option')

        if m.get('regionId') is not None:
            self.region_id = m.get('regionId')

        if m.get('resourceGroupId') is not None:
            self.resource_group_id = m.get('resourceGroupId')

        self.tags = []
        if m.get('tags') is not None:
            for k1 in m.get('tags'):
                temp_model = main_models.GetSiteMonitorResponseBodySiteMonitorTags()
                self.tags.append(temp_model.from_map(k1))

        if m.get('taskId') is not None:
            self.task_id = m.get('taskId')

        if m.get('taskName') is not None:
            self.task_name = m.get('taskName')

        if m.get('taskState') is not None:
            self.task_state = m.get('taskState')

        if m.get('taskType') is not None:
            self.task_type = m.get('taskType')

        if m.get('vpcConfig') is not None:
            temp_model = main_models.GetSiteMonitorResponseBodySiteMonitorVpcConfig()
            self.vpc_config = temp_model.from_map(m.get('vpcConfig'))

        return self

class GetSiteMonitorResponseBodySiteMonitorVpcConfig(DaraModel):
    def __init__(
        self,
        region: str = None,
        security_group_id: str = None,
        vpc_id: str = None,
        vswitch_id: str = None,
    ):
        # The region ID of the VPC used for internal network probing.
        self.region = region
        # The ID of the security group used in the internal network probing configuration.
        self.security_group_id = security_group_id
        # The ID of the VPC used for internal network probing.
        self.vpc_id = vpc_id
        # The ID of the vSwitch used for internal network probing.
        self.vswitch_id = vswitch_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.region is not None:
            result['region'] = self.region

        if self.security_group_id is not None:
            result['securityGroupId'] = self.security_group_id

        if self.vpc_id is not None:
            result['vpcId'] = self.vpc_id

        if self.vswitch_id is not None:
            result['vswitchId'] = self.vswitch_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('region') is not None:
            self.region = m.get('region')

        if m.get('securityGroupId') is not None:
            self.security_group_id = m.get('securityGroupId')

        if m.get('vpcId') is not None:
            self.vpc_id = m.get('vpcId')

        if m.get('vswitchId') is not None:
            self.vswitch_id = m.get('vswitchId')

        return self

class GetSiteMonitorResponseBodySiteMonitorTags(DaraModel):
    def __init__(
        self,
        key: str = None,
        value: str = None,
    ):
        # The key of the resource tag.
        self.key = key
        # The value of the resource tag.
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

class GetSiteMonitorResponseBodySiteMonitorIspCities(DaraModel):
    def __init__(
        self,
        city: str = None,
        city_name: str = None,
        isp: str = None,
        isp_name: str = None,
        type: str = None,
    ):
        # The code of the city where the detection point is located.
        self.city = city
        # The name of the city where the detection point is located.
        self.city_name = city_name
        # The code of the carrier to which the detection point belongs.
        self.isp = isp
        # The name of the carrier to which the detection point belongs.
        self.isp_name = isp_name
        # The node type of the detection point. For example, `IDC` indicates a data center detection node.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.city is not None:
            result['city'] = self.city

        if self.city_name is not None:
            result['cityName'] = self.city_name

        if self.isp is not None:
            result['isp'] = self.isp

        if self.isp_name is not None:
            result['ispName'] = self.isp_name

        if self.type is not None:
            result['type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('city') is not None:
            self.city = m.get('city')

        if m.get('cityName') is not None:
            self.city_name = m.get('cityName')

        if m.get('isp') is not None:
            self.isp = m.get('isp')

        if m.get('ispName') is not None:
            self.isp_name = m.get('ispName')

        if m.get('type') is not None:
            self.type = m.get('type')

        return self

class GetSiteMonitorResponseBodySiteMonitorCustomSchedule(DaraModel):
    def __init__(
        self,
        days: List[int] = None,
        end_hour: int = None,
        start_hour: int = None,
        time_zone: str = None,
    ):
        # The list of day numbers of the week when probing is executed.
        self.days = days
        # The end hour of the daily probing period, interpreted in the time zone specified by `timeZone`.
        self.end_hour = end_hour
        # The start hour of the daily probing period, interpreted in the time zone specified by `timeZone`.
        self.start_hour = start_hour
        # The time zone used for the daily probing period.
        self.time_zone = time_zone

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.days is not None:
            result['days'] = self.days

        if self.end_hour is not None:
            result['endHour'] = self.end_hour

        if self.start_hour is not None:
            result['startHour'] = self.start_hour

        if self.time_zone is not None:
            result['timeZone'] = self.time_zone

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('days') is not None:
            self.days = m.get('days')

        if m.get('endHour') is not None:
            self.end_hour = m.get('endHour')

        if m.get('startHour') is not None:
            self.start_hour = m.get('startHour')

        if m.get('timeZone') is not None:
            self.time_zone = m.get('timeZone')

        return self

