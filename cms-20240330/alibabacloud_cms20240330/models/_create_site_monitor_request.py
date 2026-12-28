# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class CreateSiteMonitorRequest(DaraModel):
    def __init__(
        self,
        address: str = None,
        agent_group: str = None,
        custom_schedule: main_models.CreateSiteMonitorRequestCustomSchedule = None,
        interval: int = None,
        interval_unit: str = None,
        isp_cities: List[main_models.CreateSiteMonitorRequestIspCities] = None,
        option: str = None,
        resource_group_id: str = None,
        tags: List[main_models.CreateSiteMonitorRequestTags] = None,
        task_labels: str = None,
        task_name: str = None,
        task_type: str = None,
        vpc_config: main_models.CreateSiteMonitorRequestVpcConfig = None,
    ):
        # The address of the monitored object. For HTTP detection, specify an HTTP or HTTPS URL.
        # 
        # This parameter is required.
        self.address = address
        # The detection point group used by the detection task. For example, `PC` indicates the PC client, and `FC` indicates internal network detection in a VPC.
        self.agent_group = agent_group
        # The custom detection period. You can set when to perform detection by day of the week, start and end hours, and time zone.
        self.custom_schedule = custom_schedule
        # The detection interval. For scheduled detection, the unit is determined based on the numeric value. For example, `1` indicates detection once per minute. For one-time detection over the public network, you can set this parameter to `0`. For internal network detection in a VPC, the interval must be a non-zero value.
        self.interval = interval
        # The unit of the detection interval. `min` indicates minutes, and `ms` indicates milliseconds. For scheduled detection, the actual unit is determined by the server based on the value of interval.
        self.interval_unit = interval_unit
        # The list of detection points used for detection. Each detection point can be specified by city, carrier, and network type.
        self.isp_cities = isp_cities
        # The advanced options corresponding to the detection type. Specify a JSON object string. The options vary depending on taskType.
        self.option = option
        # The resource group ID.
        self.resource_group_id = resource_group_id
        # The resource tags.
        self.tags = tags
        # The labels of the site monitoring task. Specify a JSON object string that consists of string keys and values. When you specify a workspace, you must provide both workspace and workspace_region.
        self.task_labels = task_labels
        # The name of the site monitoring task to create.
        # 
        # This parameter is required.
        self.task_name = task_name
        # The type of detection to perform, such as `HTTP`.
        # 
        # This parameter is required.
        self.task_type = task_type
        # The network configuration used for internal network detection in a VPC. When you perform internal network detection, you must specify the region, VPC, vSwitch, and security group.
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

        if self.resource_group_id is not None:
            result['resourceGroupId'] = self.resource_group_id

        result['tags'] = []
        if self.tags is not None:
            for k1 in self.tags:
                result['tags'].append(k1.to_map() if k1 else None)

        if self.task_labels is not None:
            result['taskLabels'] = self.task_labels

        if self.task_name is not None:
            result['taskName'] = self.task_name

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
            temp_model = main_models.CreateSiteMonitorRequestCustomSchedule()
            self.custom_schedule = temp_model.from_map(m.get('customSchedule'))

        if m.get('interval') is not None:
            self.interval = m.get('interval')

        if m.get('intervalUnit') is not None:
            self.interval_unit = m.get('intervalUnit')

        self.isp_cities = []
        if m.get('ispCities') is not None:
            for k1 in m.get('ispCities'):
                temp_model = main_models.CreateSiteMonitorRequestIspCities()
                self.isp_cities.append(temp_model.from_map(k1))

        if m.get('option') is not None:
            self.option = m.get('option')

        if m.get('resourceGroupId') is not None:
            self.resource_group_id = m.get('resourceGroupId')

        self.tags = []
        if m.get('tags') is not None:
            for k1 in m.get('tags'):
                temp_model = main_models.CreateSiteMonitorRequestTags()
                self.tags.append(temp_model.from_map(k1))

        if m.get('taskLabels') is not None:
            self.task_labels = m.get('taskLabels')

        if m.get('taskName') is not None:
            self.task_name = m.get('taskName')

        if m.get('taskType') is not None:
            self.task_type = m.get('taskType')

        if m.get('vpcConfig') is not None:
            temp_model = main_models.CreateSiteMonitorRequestVpcConfig()
            self.vpc_config = temp_model.from_map(m.get('vpcConfig'))

        return self

class CreateSiteMonitorRequestVpcConfig(DaraModel):
    def __init__(
        self,
        region: str = None,
        security_group_id: str = None,
        vpc_id: str = None,
        vswitch_id: str = None,
    ):
        # The ID of the Alibaba Cloud region where the VPC resources used for internal network detection are located.
        self.region = region
        # The ID of the security group used when connecting to the VPC for internal network detection.
        self.security_group_id = security_group_id
        # The ID of the virtual private cloud (VPC) used for internal network detection.
        self.vpc_id = vpc_id
        # The ID of the vSwitch used when connecting to the VPC for internal network detection.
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

class CreateSiteMonitorRequestTags(DaraModel):
    def __init__(
        self,
        key: str = None,
        value: str = None,
    ):
        # The key of the cloud resource tag.
        self.key = key
        # The value corresponding to the cloud resource tag key.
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

class CreateSiteMonitorRequestIspCities(DaraModel):
    def __init__(
        self,
        city: str = None,
        isp: str = None,
        type: str = None,
    ):
        # The code of the city where the detection point is located.
        self.city = city
        # The code of the carrier to which the detection point belongs.
        self.isp = isp
        # The network type of the detection point.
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

        if self.isp is not None:
            result['isp'] = self.isp

        if self.type is not None:
            result['type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('city') is not None:
            self.city = m.get('city')

        if m.get('isp') is not None:
            self.isp = m.get('isp')

        if m.get('type') is not None:
            self.type = m.get('type')

        return self

class CreateSiteMonitorRequestCustomSchedule(DaraModel):
    def __init__(
        self,
        days: List[int] = None,
        end_hour: int = None,
        start_hour: int = None,
        time_zone: str = None,
    ):
        # The list of days of the week to perform detection, specified by using day-of-week codes.
        self.days = days
        # The end time of the custom detection period, in hours.
        self.end_hour = end_hour
        # The start time of the custom detection period, in hours.
        self.start_hour = start_hour
        # The time zone used for the custom detection period.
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

