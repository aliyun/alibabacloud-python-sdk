# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class UpdateSiteMonitorRequest(DaraModel):
    def __init__(
        self,
        address: str = None,
        custom_schedule: main_models.UpdateSiteMonitorRequestCustomSchedule = None,
        interval: int = None,
        interval_unit: str = None,
        isp_cities: List[main_models.UpdateSiteMonitorRequestIspCities] = None,
        option: str = None,
        task_name: str = None,
    ):
        # The target address to monitor. Specify a URL, domain name, or IP address based on the probing protocol of the task.
        self.address = address
        # The custom probing schedule, which specifies the probing days of the week, start and end hours, and time zone.
        self.custom_schedule = custom_schedule
        # The time interval between two consecutive probes. Values from 1 to 60 are interpreted as minutes, and values from 1000 to 60000 are interpreted as milliseconds. Available values in milliseconds are subject to account permissions and probe types.
        self.interval = interval
        # The unit of the probing interval. min indicates minutes, and ms indicates milliseconds. When updating interval, the server determines the actual unit based on its value.
        self.interval_unit = interval_unit
        # The list of detection points used to perform probes. Each item describes the city, carrier, and network type of a detection point.
        self.isp_cities = isp_cities
        # The extended configuration corresponding to the probing protocol, passed as a JSON string. The supported configuration items vary depending on the probing protocol of the task.
        self.option = option
        # The updated name of the site monitoring task.
        self.task_name = task_name

    def validate(self):
        if self.custom_schedule:
            self.custom_schedule.validate()
        if self.isp_cities:
            for v1 in self.isp_cities:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.address is not None:
            result['address'] = self.address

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

        if self.task_name is not None:
            result['taskName'] = self.task_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('address') is not None:
            self.address = m.get('address')

        if m.get('customSchedule') is not None:
            temp_model = main_models.UpdateSiteMonitorRequestCustomSchedule()
            self.custom_schedule = temp_model.from_map(m.get('customSchedule'))

        if m.get('interval') is not None:
            self.interval = m.get('interval')

        if m.get('intervalUnit') is not None:
            self.interval_unit = m.get('intervalUnit')

        self.isp_cities = []
        if m.get('ispCities') is not None:
            for k1 in m.get('ispCities'):
                temp_model = main_models.UpdateSiteMonitorRequestIspCities()
                self.isp_cities.append(temp_model.from_map(k1))

        if m.get('option') is not None:
            self.option = m.get('option')

        if m.get('taskName') is not None:
            self.task_name = m.get('taskName')

        return self

class UpdateSiteMonitorRequestIspCities(DaraModel):
    def __init__(
        self,
        city: str = None,
        isp: str = None,
        type: str = None,
    ):
        # The code of the city where the detection point is located.
        self.city = city
        # The code of the carrier to which the detection point belongs. isp and city are used together to match detection points.
        self.isp = isp
        # The network type of the detection point, such as IDC (data center), LASTMILE (last mile), and MOBILE (mobile network). Available types depend on the detection point and task type.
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

class UpdateSiteMonitorRequestCustomSchedule(DaraModel):
    def __init__(
        self,
        days: List[int] = None,
        end_hour: int = None,
        start_hour: int = None,
        time_zone: str = None,
    ):
        # The list of day numbers of the week when probes are executed.
        self.days = days
        # The end hour of the probing period, using the time zone specified by timeZone.
        self.end_hour = end_hour
        # The start hour of the probing period, using the time zone specified by timeZone.
        self.start_hour = start_hour
        # The time zone of the probing schedule, used to interpret startHour and endHour.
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

