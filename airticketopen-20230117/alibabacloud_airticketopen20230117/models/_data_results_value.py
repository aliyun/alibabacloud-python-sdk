# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_airticketopen20230117 import models as main_models
from darabonba.model import DaraModel

class DataResultsValue(DaraModel):
    def __init__(
        self,
        room: main_models.DataResultsValueRoom = None,
        inventories: List[main_models.DataResultsValueInventories] = None,
        tracer_id: str = None,
    ):
        self.room = room
        self.inventories = inventories
        self.tracer_id = tracer_id

    def validate(self):
        if self.room:
            self.room.validate()
        if self.inventories:
            for v1 in self.inventories:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.room is not None:
            result['room'] = self.room.to_map()

        result['inventories'] = []
        if self.inventories is not None:
            for k1 in self.inventories:
                result['inventories'].append(k1.to_map() if k1 else None)

        if self.tracer_id is not None:
            result['TracerId'] = self.tracer_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('room') is not None:
            temp_model = main_models.DataResultsValueRoom()
            self.room = temp_model.from_map(m.get('room'))

        self.inventories = []
        if m.get('inventories') is not None:
            for k1 in m.get('inventories'):
                temp_model = main_models.DataResultsValueInventories()
                self.inventories.append(temp_model.from_map(k1))

        if m.get('TracerId') is not None:
            self.tracer_id = m.get('TracerId')

        return self

class DataResultsValueInventories(DaraModel):
    def __init__(
        self,
        availability_token: str = None,
        rate_type: str = None,
        breakfast_included: bool = None,
        meal_plan: main_models.DataResultsValueInventoriesMealPlan = None,
        wifi_included: bool = None,
        currency: str = None,
        provider_original_rate: main_models.DataResultsValueInventoriesProviderOriginalRate = None,
        num_charged_rooms: int = None,
        refundable: bool = None,
        cancellation_policy: main_models.DataResultsValueInventoriesCancellationPolicy = None,
        commission_rate: float = None,
    ):
        self.availability_token = availability_token
        self.rate_type = rate_type
        self.breakfast_included = breakfast_included
        self.meal_plan = meal_plan
        self.wifi_included = wifi_included
        self.currency = currency
        self.provider_original_rate = provider_original_rate
        self.num_charged_rooms = num_charged_rooms
        self.refundable = refundable
        self.cancellation_policy = cancellation_policy
        self.commission_rate = commission_rate

    def validate(self):
        if self.meal_plan:
            self.meal_plan.validate()
        if self.provider_original_rate:
            self.provider_original_rate.validate()
        if self.cancellation_policy:
            self.cancellation_policy.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.availability_token is not None:
            result['availabilityToken'] = self.availability_token

        if self.rate_type is not None:
            result['rateType'] = self.rate_type

        if self.breakfast_included is not None:
            result['breakfastIncluded'] = self.breakfast_included

        if self.meal_plan is not None:
            result['mealPlan'] = self.meal_plan.to_map()

        if self.wifi_included is not None:
            result['wifiIncluded'] = self.wifi_included

        if self.currency is not None:
            result['currency'] = self.currency

        if self.provider_original_rate is not None:
            result['providerOriginalRate'] = self.provider_original_rate.to_map()

        if self.num_charged_rooms is not None:
            result['numChargedRooms'] = self.num_charged_rooms

        if self.refundable is not None:
            result['refundable'] = self.refundable

        if self.cancellation_policy is not None:
            result['cancellationPolicy'] = self.cancellation_policy.to_map()

        if self.commission_rate is not None:
            result['commissionRate'] = self.commission_rate

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('availabilityToken') is not None:
            self.availability_token = m.get('availabilityToken')

        if m.get('rateType') is not None:
            self.rate_type = m.get('rateType')

        if m.get('breakfastIncluded') is not None:
            self.breakfast_included = m.get('breakfastIncluded')

        if m.get('mealPlan') is not None:
            temp_model = main_models.DataResultsValueInventoriesMealPlan()
            self.meal_plan = temp_model.from_map(m.get('mealPlan'))

        if m.get('wifiIncluded') is not None:
            self.wifi_included = m.get('wifiIncluded')

        if m.get('currency') is not None:
            self.currency = m.get('currency')

        if m.get('providerOriginalRate') is not None:
            temp_model = main_models.DataResultsValueInventoriesProviderOriginalRate()
            self.provider_original_rate = temp_model.from_map(m.get('providerOriginalRate'))

        if m.get('numChargedRooms') is not None:
            self.num_charged_rooms = m.get('numChargedRooms')

        if m.get('refundable') is not None:
            self.refundable = m.get('refundable')

        if m.get('cancellationPolicy') is not None:
            temp_model = main_models.DataResultsValueInventoriesCancellationPolicy()
            self.cancellation_policy = temp_model.from_map(m.get('cancellationPolicy'))

        if m.get('commissionRate') is not None:
            self.commission_rate = m.get('commissionRate')

        return self

class DataResultsValueInventoriesCancellationPolicy(DaraModel):
    def __init__(
        self,
        provider_cancellation_policy_info_list: List[main_models.DataResultsValueInventoriesCancellationPolicyProviderCancellationPolicyInfoList] = None,
    ):
        self.provider_cancellation_policy_info_list = provider_cancellation_policy_info_list

    def validate(self):
        if self.provider_cancellation_policy_info_list:
            for v1 in self.provider_cancellation_policy_info_list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['providerCancellationPolicyInfoList'] = []
        if self.provider_cancellation_policy_info_list is not None:
            for k1 in self.provider_cancellation_policy_info_list:
                result['providerCancellationPolicyInfoList'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.provider_cancellation_policy_info_list = []
        if m.get('providerCancellationPolicyInfoList') is not None:
            for k1 in m.get('providerCancellationPolicyInfoList'):
                temp_model = main_models.DataResultsValueInventoriesCancellationPolicyProviderCancellationPolicyInfoList()
                self.provider_cancellation_policy_info_list.append(temp_model.from_map(k1))

        return self

class DataResultsValueInventoriesCancellationPolicyProviderCancellationPolicyInfoList(DaraModel):
    def __init__(
        self,
        cancel_date_time: str = None,
        cancellation_fee: float = None,
        night_count: int = None,
        currency: str = None,
    ):
        self.cancel_date_time = cancel_date_time
        self.cancellation_fee = cancellation_fee
        self.night_count = night_count
        self.currency = currency

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cancel_date_time is not None:
            result['cancelDateTime'] = self.cancel_date_time

        if self.cancellation_fee is not None:
            result['cancellationFee'] = self.cancellation_fee

        if self.night_count is not None:
            result['nightCount'] = self.night_count

        if self.currency is not None:
            result['currency'] = self.currency

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('cancelDateTime') is not None:
            self.cancel_date_time = m.get('cancelDateTime')

        if m.get('cancellationFee') is not None:
            self.cancellation_fee = m.get('cancellationFee')

        if m.get('nightCount') is not None:
            self.night_count = m.get('nightCount')

        if m.get('currency') is not None:
            self.currency = m.get('currency')

        return self

class DataResultsValueInventoriesProviderOriginalRate(DaraModel):
    def __init__(
        self,
        currency: str = None,
        total_fare: float = None,
        taxes: float = None,
        fees: float = None,
    ):
        self.currency = currency
        self.total_fare = total_fare
        self.taxes = taxes
        self.fees = fees

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.currency is not None:
            result['currency'] = self.currency

        if self.total_fare is not None:
            result['totalFare'] = self.total_fare

        if self.taxes is not None:
            result['taxes'] = self.taxes

        if self.fees is not None:
            result['fees'] = self.fees

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('currency') is not None:
            self.currency = m.get('currency')

        if m.get('totalFare') is not None:
            self.total_fare = m.get('totalFare')

        if m.get('taxes') is not None:
            self.taxes = m.get('taxes')

        if m.get('fees') is not None:
            self.fees = m.get('fees')

        return self

class DataResultsValueInventoriesMealPlan(DaraModel):
    def __init__(
        self,
        code: str = None,
        pax: main_models.DataResultsValueInventoriesMealPlanPax = None,
    ):
        self.code = code
        self.pax = pax

    def validate(self):
        if self.pax:
            self.pax.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['code'] = self.code

        if self.pax is not None:
            result['pax'] = self.pax.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')

        if m.get('pax') is not None:
            temp_model = main_models.DataResultsValueInventoriesMealPlanPax()
            self.pax = temp_model.from_map(m.get('pax'))

        return self

class DataResultsValueInventoriesMealPlanPax(DaraModel):
    def __init__(
        self,
        adults: int = None,
    ):
        self.adults = adults

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.adults is not None:
            result['adults'] = self.adults

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('adults') is not None:
            self.adults = m.get('adults')

        return self

class DataResultsValueRoom(DaraModel):
    def __init__(
        self,
        provider_hotel_room_id: str = None,
        provider_hotel_id: str = None,
        caption: str = None,
        description: str = None,
        size: main_models.DataResultsValueRoomSize = None,
        beds: List[main_models.DataResultsValueRoomBeds] = None,
        occupancy_policy: main_models.DataResultsValueRoomOccupancyPolicy = None,
        hotel_room_type: str = None,
        view: str = None,
        has_terrace: bool = None,
        smoking_preferences: str = None,
        embedded_assets: List[main_models.DataResultsValueRoomEmbeddedAssets] = None,
    ):
        self.provider_hotel_room_id = provider_hotel_room_id
        self.provider_hotel_id = provider_hotel_id
        self.caption = caption
        self.description = description
        self.size = size
        self.beds = beds
        self.occupancy_policy = occupancy_policy
        self.hotel_room_type = hotel_room_type
        self.view = view
        self.has_terrace = has_terrace
        self.smoking_preferences = smoking_preferences
        self.embedded_assets = embedded_assets

    def validate(self):
        if self.size:
            self.size.validate()
        if self.beds:
            for v1 in self.beds:
                 if v1:
                    v1.validate()
        if self.occupancy_policy:
            self.occupancy_policy.validate()
        if self.embedded_assets:
            for v1 in self.embedded_assets:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.provider_hotel_room_id is not None:
            result['providerHotelRoomId'] = self.provider_hotel_room_id

        if self.provider_hotel_id is not None:
            result['providerHotelId'] = self.provider_hotel_id

        if self.caption is not None:
            result['caption'] = self.caption

        if self.description is not None:
            result['description'] = self.description

        if self.size is not None:
            result['size'] = self.size.to_map()

        result['beds'] = []
        if self.beds is not None:
            for k1 in self.beds:
                result['beds'].append(k1.to_map() if k1 else None)

        if self.occupancy_policy is not None:
            result['occupancyPolicy'] = self.occupancy_policy.to_map()

        if self.hotel_room_type is not None:
            result['hotelRoomType'] = self.hotel_room_type

        if self.view is not None:
            result['view'] = self.view

        if self.has_terrace is not None:
            result['hasTerrace'] = self.has_terrace

        if self.smoking_preferences is not None:
            result['smokingPreferences'] = self.smoking_preferences

        result['embeddedAssets'] = []
        if self.embedded_assets is not None:
            for k1 in self.embedded_assets:
                result['embeddedAssets'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('providerHotelRoomId') is not None:
            self.provider_hotel_room_id = m.get('providerHotelRoomId')

        if m.get('providerHotelId') is not None:
            self.provider_hotel_id = m.get('providerHotelId')

        if m.get('caption') is not None:
            self.caption = m.get('caption')

        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('size') is not None:
            temp_model = main_models.DataResultsValueRoomSize()
            self.size = temp_model.from_map(m.get('size'))

        self.beds = []
        if m.get('beds') is not None:
            for k1 in m.get('beds'):
                temp_model = main_models.DataResultsValueRoomBeds()
                self.beds.append(temp_model.from_map(k1))

        if m.get('occupancyPolicy') is not None:
            temp_model = main_models.DataResultsValueRoomOccupancyPolicy()
            self.occupancy_policy = temp_model.from_map(m.get('occupancyPolicy'))

        if m.get('hotelRoomType') is not None:
            self.hotel_room_type = m.get('hotelRoomType')

        if m.get('view') is not None:
            self.view = m.get('view')

        if m.get('hasTerrace') is not None:
            self.has_terrace = m.get('hasTerrace')

        if m.get('smokingPreferences') is not None:
            self.smoking_preferences = m.get('smokingPreferences')

        self.embedded_assets = []
        if m.get('embeddedAssets') is not None:
            for k1 in m.get('embeddedAssets'):
                temp_model = main_models.DataResultsValueRoomEmbeddedAssets()
                self.embedded_assets.append(temp_model.from_map(k1))

        return self

class DataResultsValueRoomEmbeddedAssets(DaraModel):
    def __init__(
        self,
        url: str = None,
        width: int = None,
        height: int = None,
    ):
        self.url = url
        self.width = width
        self.height = height

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.url is not None:
            result['url'] = self.url

        if self.width is not None:
            result['width'] = self.width

        if self.height is not None:
            result['height'] = self.height

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('url') is not None:
            self.url = m.get('url')

        if m.get('width') is not None:
            self.width = m.get('width')

        if m.get('height') is not None:
            self.height = m.get('height')

        return self

class DataResultsValueRoomOccupancyPolicy(DaraModel):
    def __init__(
        self,
        max_occupancy: int = None,
        max_child_occupancy: int = None,
    ):
        self.max_occupancy = max_occupancy
        self.max_child_occupancy = max_child_occupancy

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.max_occupancy is not None:
            result['maxOccupancy'] = self.max_occupancy

        if self.max_child_occupancy is not None:
            result['maxChildOccupancy'] = self.max_child_occupancy

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('maxOccupancy') is not None:
            self.max_occupancy = m.get('maxOccupancy')

        if m.get('maxChildOccupancy') is not None:
            self.max_child_occupancy = m.get('maxChildOccupancy')

        return self

class DataResultsValueRoomBeds(DaraModel):
    def __init__(
        self,
        num_beds: int = None,
        bed_type: str = None,
        description: str = None,
    ):
        self.num_beds = num_beds
        self.bed_type = bed_type
        self.description = description

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.num_beds is not None:
            result['numBeds'] = self.num_beds

        if self.bed_type is not None:
            result['bedType'] = self.bed_type

        if self.description is not None:
            result['description'] = self.description

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('numBeds') is not None:
            self.num_beds = m.get('numBeds')

        if m.get('bedType') is not None:
            self.bed_type = m.get('bedType')

        if m.get('description') is not None:
            self.description = m.get('description')

        return self

class DataResultsValueRoomSize(DaraModel):
    def __init__(
        self,
        size: float = None,
        unit: str = None,
    ):
        self.size = size
        self.unit = unit

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.size is not None:
            result['size'] = self.size

        if self.unit is not None:
            result['unit'] = self.unit

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('size') is not None:
            self.size = m.get('size')

        if m.get('unit') is not None:
            self.unit = m.get('unit')

        return self

