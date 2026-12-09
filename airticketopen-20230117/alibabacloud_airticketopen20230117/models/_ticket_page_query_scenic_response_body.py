# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_airticketopen20230117 import models as main_models
from darabonba.model import DaraModel

class TicketPageQueryScenicResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.TicketPageQueryScenicResponseBodyData = None,
        error_code: str = None,
        error_msg: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The response data.
        self.data = data
        # The error code.
        self.error_code = error_code
        # The error message.
        self.error_msg = error_msg
        # The request ID.
        self.request_id = request_id
        # Indicates whether the request was successful.
        self.success = success

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data is not None:
            result['Data'] = self.data.to_map()

        if self.error_code is not None:
            result['ErrorCode'] = self.error_code

        if self.error_msg is not None:
            result['ErrorMsg'] = self.error_msg

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Data') is not None:
            temp_model = main_models.TicketPageQueryScenicResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('ErrorCode') is not None:
            self.error_code = m.get('ErrorCode')

        if m.get('ErrorMsg') is not None:
            self.error_msg = m.get('ErrorMsg')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class TicketPageQueryScenicResponseBodyData(DaraModel):
    def __init__(
        self,
        scenics: List[main_models.TicketPageQueryScenicResponseBodyDataScenics] = None,
        total_size: int = None,
    ):
        # The list of scenic spots.
        self.scenics = scenics
        # The total number of entries.
        self.total_size = total_size

    def validate(self):
        if self.scenics:
            for v1 in self.scenics:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Scenics'] = []
        if self.scenics is not None:
            for k1 in self.scenics:
                result['Scenics'].append(k1.to_map() if k1 else None)

        if self.total_size is not None:
            result['TotalSize'] = self.total_size

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.scenics = []
        if m.get('Scenics') is not None:
            for k1 in m.get('Scenics'):
                temp_model = main_models.TicketPageQueryScenicResponseBodyDataScenics()
                self.scenics.append(temp_model.from_map(k1))

        if m.get('TotalSize') is not None:
            self.total_size = m.get('TotalSize')

        return self

class TicketPageQueryScenicResponseBodyDataScenics(DaraModel):
    def __init__(
        self,
        address: str = None,
        city: str = None,
        country: str = None,
        description: str = None,
        images: List[str] = None,
        latitude: float = None,
        level: str = None,
        longitude: float = None,
        name: str = None,
        opening_time: str = None,
        phone: str = None,
        preferential_policy: str = None,
        province: str = None,
        residence_time: str = None,
        scenic_id: int = None,
        timezone: str = None,
    ):
        # The address of the scenic spot.
        self.address = address
        # The city where the scenic spot is located.
        self.city = city
        # The country where the scenic spot is located.
        self.country = country
        # The description of the scenic spot.
        self.description = description
        # The list of image URLs for the scenic spot.
        self.images = images
        # The latitude of the scenic spot. The number of decimal places is consistent with the upstream.
        self.latitude = latitude
        # The level of the scenic spot.
        self.level = level
        # The longitude of the scenic spot. The number of decimal places is consistent with the upstream.
        self.longitude = longitude
        # The name of the scenic spot.
        self.name = name
        # The opening hours of the scenic spot. No fixed format.
        self.opening_time = opening_time
        # The contact phone number of the scenic spot.
        self.phone = phone
        # The preferential policy of the scenic spot, in JSON string format.
        self.preferential_policy = preferential_policy
        # The province where the scenic spot is located.
        self.province = province
        # The recommended duration for visiting the scenic spot.
        self.residence_time = residence_time
        # The ID of the scenic spot.
        self.scenic_id = scenic_id
        # The time zone where the scenic spot is located.
        self.timezone = timezone

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.address is not None:
            result['Address'] = self.address

        if self.city is not None:
            result['City'] = self.city

        if self.country is not None:
            result['Country'] = self.country

        if self.description is not None:
            result['Description'] = self.description

        if self.images is not None:
            result['Images'] = self.images

        if self.latitude is not None:
            result['Latitude'] = self.latitude

        if self.level is not None:
            result['Level'] = self.level

        if self.longitude is not None:
            result['Longitude'] = self.longitude

        if self.name is not None:
            result['Name'] = self.name

        if self.opening_time is not None:
            result['OpeningTime'] = self.opening_time

        if self.phone is not None:
            result['Phone'] = self.phone

        if self.preferential_policy is not None:
            result['PreferentialPolicy'] = self.preferential_policy

        if self.province is not None:
            result['Province'] = self.province

        if self.residence_time is not None:
            result['ResidenceTime'] = self.residence_time

        if self.scenic_id is not None:
            result['ScenicId'] = self.scenic_id

        if self.timezone is not None:
            result['Timezone'] = self.timezone

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Address') is not None:
            self.address = m.get('Address')

        if m.get('City') is not None:
            self.city = m.get('City')

        if m.get('Country') is not None:
            self.country = m.get('Country')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('Images') is not None:
            self.images = m.get('Images')

        if m.get('Latitude') is not None:
            self.latitude = m.get('Latitude')

        if m.get('Level') is not None:
            self.level = m.get('Level')

        if m.get('Longitude') is not None:
            self.longitude = m.get('Longitude')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('OpeningTime') is not None:
            self.opening_time = m.get('OpeningTime')

        if m.get('Phone') is not None:
            self.phone = m.get('Phone')

        if m.get('PreferentialPolicy') is not None:
            self.preferential_policy = m.get('PreferentialPolicy')

        if m.get('Province') is not None:
            self.province = m.get('Province')

        if m.get('ResidenceTime') is not None:
            self.residence_time = m.get('ResidenceTime')

        if m.get('ScenicId') is not None:
            self.scenic_id = m.get('ScenicId')

        if m.get('Timezone') is not None:
            self.timezone = m.get('Timezone')

        return self

