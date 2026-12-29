# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_airticketopen20230117 import models as main_models
from darabonba.model import DaraModel

class TravelokaRoomListResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.TravelokaRoomListResponseBodyData = None,
        error_code: str = None,
        error_msg: str = None,
        request_id: str = None,
        success: bool = None,
        tracer_id: str = None,
    ):
        self.data = data
        self.error_code = error_code
        self.error_msg = error_msg
        self.request_id = request_id
        self.success = success
        self.tracer_id = tracer_id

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

        if self.tracer_id is not None:
            result['TracerId'] = self.tracer_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Data') is not None:
            temp_model = main_models.TravelokaRoomListResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('ErrorCode') is not None:
            self.error_code = m.get('ErrorCode')

        if m.get('ErrorMsg') is not None:
            self.error_msg = m.get('ErrorMsg')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        if m.get('TracerId') is not None:
            self.tracer_id = m.get('TracerId')

        return self

class TravelokaRoomListResponseBodyData(DaraModel):
    def __init__(
        self,
        results: List[main_models.TravelokaRoomListResponseBodyDataResults] = None,
    ):
        self.results = results

    def validate(self):
        if self.results:
            for v1 in self.results:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['results'] = []
        if self.results is not None:
            for k1 in self.results:
                result['results'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.results = []
        if m.get('results') is not None:
            for k1 in m.get('results'):
                temp_model = main_models.TravelokaRoomListResponseBodyDataResults()
                self.results.append(temp_model.from_map(k1))

        return self

class TravelokaRoomListResponseBodyDataResults(DaraModel):
    def __init__(
        self,
        tracer_id: str = None,
        inventories: List[main_models.TravelokaRoomListResponseBodyDataResultsInventories] = None,
        room: main_models.TravelokaRoomListResponseBodyDataResultsRoom = None,
    ):
        self.tracer_id = tracer_id
        self.inventories = inventories
        self.room = room

    def validate(self):
        if self.inventories:
            for v1 in self.inventories:
                 if v1:
                    v1.validate()
        if self.room:
            self.room.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.tracer_id is not None:
            result['TracerId'] = self.tracer_id

        result['inventories'] = []
        if self.inventories is not None:
            for k1 in self.inventories:
                result['inventories'].append(k1.to_map() if k1 else None)

        if self.room is not None:
            result['room'] = self.room.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('TracerId') is not None:
            self.tracer_id = m.get('TracerId')

        self.inventories = []
        if m.get('inventories') is not None:
            for k1 in m.get('inventories'):
                temp_model = main_models.TravelokaRoomListResponseBodyDataResultsInventories()
                self.inventories.append(temp_model.from_map(k1))

        if m.get('room') is not None:
            temp_model = main_models.TravelokaRoomListResponseBodyDataResultsRoom()
            self.room = temp_model.from_map(m.get('room'))

        return self

class TravelokaRoomListResponseBodyDataResultsRoom(DaraModel):
    def __init__(
        self,
        beds: List[main_models.TravelokaRoomListResponseBodyDataResultsRoomBeds] = None,
        caption: str = None,
        description: str = None,
        embedded_assets: List[main_models.TravelokaRoomListResponseBodyDataResultsRoomEmbeddedAssets] = None,
        has_terrace: bool = None,
        hotel_room_type: str = None,
        occupancy_policy: main_models.TravelokaRoomListResponseBodyDataResultsRoomOccupancyPolicy = None,
        provider_hotel_id: str = None,
        provider_hotel_room_id: str = None,
        size: main_models.TravelokaRoomListResponseBodyDataResultsRoomSize = None,
        smoking_preferences: str = None,
        view: str = None,
    ):
        self.beds = beds
        self.caption = caption
        self.description = description
        self.embedded_assets = embedded_assets
        self.has_terrace = has_terrace
        self.hotel_room_type = hotel_room_type
        self.occupancy_policy = occupancy_policy
        self.provider_hotel_id = provider_hotel_id
        self.provider_hotel_room_id = provider_hotel_room_id
        self.size = size
        self.smoking_preferences = smoking_preferences
        self.view = view

    def validate(self):
        if self.beds:
            for v1 in self.beds:
                 if v1:
                    v1.validate()
        if self.embedded_assets:
            for v1 in self.embedded_assets:
                 if v1:
                    v1.validate()
        if self.occupancy_policy:
            self.occupancy_policy.validate()
        if self.size:
            self.size.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['beds'] = []
        if self.beds is not None:
            for k1 in self.beds:
                result['beds'].append(k1.to_map() if k1 else None)

        if self.caption is not None:
            result['caption'] = self.caption

        if self.description is not None:
            result['description'] = self.description

        result['embeddedAssets'] = []
        if self.embedded_assets is not None:
            for k1 in self.embedded_assets:
                result['embeddedAssets'].append(k1.to_map() if k1 else None)

        if self.has_terrace is not None:
            result['hasTerrace'] = self.has_terrace

        if self.hotel_room_type is not None:
            result['hotelRoomType'] = self.hotel_room_type

        if self.occupancy_policy is not None:
            result['occupancyPolicy'] = self.occupancy_policy.to_map()

        if self.provider_hotel_id is not None:
            result['providerHotelId'] = self.provider_hotel_id

        if self.provider_hotel_room_id is not None:
            result['providerHotelRoomId'] = self.provider_hotel_room_id

        if self.size is not None:
            result['size'] = self.size.to_map()

        if self.smoking_preferences is not None:
            result['smokingPreferences'] = self.smoking_preferences

        if self.view is not None:
            result['view'] = self.view

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.beds = []
        if m.get('beds') is not None:
            for k1 in m.get('beds'):
                temp_model = main_models.TravelokaRoomListResponseBodyDataResultsRoomBeds()
                self.beds.append(temp_model.from_map(k1))

        if m.get('caption') is not None:
            self.caption = m.get('caption')

        if m.get('description') is not None:
            self.description = m.get('description')

        self.embedded_assets = []
        if m.get('embeddedAssets') is not None:
            for k1 in m.get('embeddedAssets'):
                temp_model = main_models.TravelokaRoomListResponseBodyDataResultsRoomEmbeddedAssets()
                self.embedded_assets.append(temp_model.from_map(k1))

        if m.get('hasTerrace') is not None:
            self.has_terrace = m.get('hasTerrace')

        if m.get('hotelRoomType') is not None:
            self.hotel_room_type = m.get('hotelRoomType')

        if m.get('occupancyPolicy') is not None:
            temp_model = main_models.TravelokaRoomListResponseBodyDataResultsRoomOccupancyPolicy()
            self.occupancy_policy = temp_model.from_map(m.get('occupancyPolicy'))

        if m.get('providerHotelId') is not None:
            self.provider_hotel_id = m.get('providerHotelId')

        if m.get('providerHotelRoomId') is not None:
            self.provider_hotel_room_id = m.get('providerHotelRoomId')

        if m.get('size') is not None:
            temp_model = main_models.TravelokaRoomListResponseBodyDataResultsRoomSize()
            self.size = temp_model.from_map(m.get('size'))

        if m.get('smokingPreferences') is not None:
            self.smoking_preferences = m.get('smokingPreferences')

        if m.get('view') is not None:
            self.view = m.get('view')

        return self

class TravelokaRoomListResponseBodyDataResultsRoomSize(DaraModel):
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

class TravelokaRoomListResponseBodyDataResultsRoomOccupancyPolicy(DaraModel):
    def __init__(
        self,
        max_child_occupancy: int = None,
        max_occupancy: int = None,
    ):
        self.max_child_occupancy = max_child_occupancy
        self.max_occupancy = max_occupancy

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.max_child_occupancy is not None:
            result['maxChildOccupancy'] = self.max_child_occupancy

        if self.max_occupancy is not None:
            result['maxOccupancy'] = self.max_occupancy

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('maxChildOccupancy') is not None:
            self.max_child_occupancy = m.get('maxChildOccupancy')

        if m.get('maxOccupancy') is not None:
            self.max_occupancy = m.get('maxOccupancy')

        return self

class TravelokaRoomListResponseBodyDataResultsRoomEmbeddedAssets(DaraModel):
    def __init__(
        self,
        height: int = None,
        url: str = None,
        width: int = None,
    ):
        self.height = height
        self.url = url
        self.width = width

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.height is not None:
            result['height'] = self.height

        if self.url is not None:
            result['url'] = self.url

        if self.width is not None:
            result['width'] = self.width

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('height') is not None:
            self.height = m.get('height')

        if m.get('url') is not None:
            self.url = m.get('url')

        if m.get('width') is not None:
            self.width = m.get('width')

        return self

class TravelokaRoomListResponseBodyDataResultsRoomBeds(DaraModel):
    def __init__(
        self,
        bed_type: str = None,
        description: str = None,
        num_beds: int = None,
    ):
        self.bed_type = bed_type
        self.description = description
        self.num_beds = num_beds

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.bed_type is not None:
            result['bedType'] = self.bed_type

        if self.description is not None:
            result['description'] = self.description

        if self.num_beds is not None:
            result['numBeds'] = self.num_beds

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('bedType') is not None:
            self.bed_type = m.get('bedType')

        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('numBeds') is not None:
            self.num_beds = m.get('numBeds')

        return self

class TravelokaRoomListResponseBodyDataResultsInventories(DaraModel):
    def __init__(
        self,
        availability_token: str = None,
        breakfast_included: bool = None,
        cancellation_policy: main_models.TravelokaRoomListResponseBodyDataResultsInventoriesCancellationPolicy = None,
        commission_rate: float = None,
        currency: str = None,
        meal_plan: main_models.TravelokaRoomListResponseBodyDataResultsInventoriesMealPlan = None,
        num_charged_rooms: int = None,
        provider_original_rate: main_models.TravelokaRoomListResponseBodyDataResultsInventoriesProviderOriginalRate = None,
        rate_type: str = None,
        refundable: bool = None,
        wifi_included: bool = None,
    ):
        self.availability_token = availability_token
        self.breakfast_included = breakfast_included
        self.cancellation_policy = cancellation_policy
        self.commission_rate = commission_rate
        self.currency = currency
        self.meal_plan = meal_plan
        self.num_charged_rooms = num_charged_rooms
        self.provider_original_rate = provider_original_rate
        self.rate_type = rate_type
        self.refundable = refundable
        self.wifi_included = wifi_included

    def validate(self):
        if self.cancellation_policy:
            self.cancellation_policy.validate()
        if self.meal_plan:
            self.meal_plan.validate()
        if self.provider_original_rate:
            self.provider_original_rate.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.availability_token is not None:
            result['availabilityToken'] = self.availability_token

        if self.breakfast_included is not None:
            result['breakfastIncluded'] = self.breakfast_included

        if self.cancellation_policy is not None:
            result['cancellationPolicy'] = self.cancellation_policy.to_map()

        if self.commission_rate is not None:
            result['commissionRate'] = self.commission_rate

        if self.currency is not None:
            result['currency'] = self.currency

        if self.meal_plan is not None:
            result['mealPlan'] = self.meal_plan.to_map()

        if self.num_charged_rooms is not None:
            result['numChargedRooms'] = self.num_charged_rooms

        if self.provider_original_rate is not None:
            result['providerOriginalRate'] = self.provider_original_rate.to_map()

        if self.rate_type is not None:
            result['rateType'] = self.rate_type

        if self.refundable is not None:
            result['refundable'] = self.refundable

        if self.wifi_included is not None:
            result['wifiIncluded'] = self.wifi_included

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('availabilityToken') is not None:
            self.availability_token = m.get('availabilityToken')

        if m.get('breakfastIncluded') is not None:
            self.breakfast_included = m.get('breakfastIncluded')

        if m.get('cancellationPolicy') is not None:
            temp_model = main_models.TravelokaRoomListResponseBodyDataResultsInventoriesCancellationPolicy()
            self.cancellation_policy = temp_model.from_map(m.get('cancellationPolicy'))

        if m.get('commissionRate') is not None:
            self.commission_rate = m.get('commissionRate')

        if m.get('currency') is not None:
            self.currency = m.get('currency')

        if m.get('mealPlan') is not None:
            temp_model = main_models.TravelokaRoomListResponseBodyDataResultsInventoriesMealPlan()
            self.meal_plan = temp_model.from_map(m.get('mealPlan'))

        if m.get('numChargedRooms') is not None:
            self.num_charged_rooms = m.get('numChargedRooms')

        if m.get('providerOriginalRate') is not None:
            temp_model = main_models.TravelokaRoomListResponseBodyDataResultsInventoriesProviderOriginalRate()
            self.provider_original_rate = temp_model.from_map(m.get('providerOriginalRate'))

        if m.get('rateType') is not None:
            self.rate_type = m.get('rateType')

        if m.get('refundable') is not None:
            self.refundable = m.get('refundable')

        if m.get('wifiIncluded') is not None:
            self.wifi_included = m.get('wifiIncluded')

        return self

class TravelokaRoomListResponseBodyDataResultsInventoriesProviderOriginalRate(DaraModel):
    def __init__(
        self,
        currency: str = None,
        fees: float = None,
        taxes: float = None,
        total_fare: float = None,
    ):
        self.currency = currency
        self.fees = fees
        self.taxes = taxes
        self.total_fare = total_fare

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.currency is not None:
            result['currency'] = self.currency

        if self.fees is not None:
            result['fees'] = self.fees

        if self.taxes is not None:
            result['taxes'] = self.taxes

        if self.total_fare is not None:
            result['totalFare'] = self.total_fare

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('currency') is not None:
            self.currency = m.get('currency')

        if m.get('fees') is not None:
            self.fees = m.get('fees')

        if m.get('taxes') is not None:
            self.taxes = m.get('taxes')

        if m.get('totalFare') is not None:
            self.total_fare = m.get('totalFare')

        return self

class TravelokaRoomListResponseBodyDataResultsInventoriesMealPlan(DaraModel):
    def __init__(
        self,
        code: str = None,
        pax: main_models.TravelokaRoomListResponseBodyDataResultsInventoriesMealPlanPax = None,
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
            temp_model = main_models.TravelokaRoomListResponseBodyDataResultsInventoriesMealPlanPax()
            self.pax = temp_model.from_map(m.get('pax'))

        return self

class TravelokaRoomListResponseBodyDataResultsInventoriesMealPlanPax(DaraModel):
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

class TravelokaRoomListResponseBodyDataResultsInventoriesCancellationPolicy(DaraModel):
    def __init__(
        self,
        provider_cancellation_policy_info_list: List[main_models.TravelokaRoomListResponseBodyDataResultsInventoriesCancellationPolicyProviderCancellationPolicyInfoList] = None,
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
                temp_model = main_models.TravelokaRoomListResponseBodyDataResultsInventoriesCancellationPolicyProviderCancellationPolicyInfoList()
                self.provider_cancellation_policy_info_list.append(temp_model.from_map(k1))

        return self

class TravelokaRoomListResponseBodyDataResultsInventoriesCancellationPolicyProviderCancellationPolicyInfoList(DaraModel):
    def __init__(
        self,
        cancel_date_time: str = None,
        cancellation_fee: float = None,
        currency: str = None,
        night_count: int = None,
    ):
        self.cancel_date_time = cancel_date_time
        self.cancellation_fee = cancellation_fee
        self.currency = currency
        self.night_count = night_count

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

        if self.currency is not None:
            result['currency'] = self.currency

        if self.night_count is not None:
            result['nightCount'] = self.night_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('cancelDateTime') is not None:
            self.cancel_date_time = m.get('cancelDateTime')

        if m.get('cancellationFee') is not None:
            self.cancellation_fee = m.get('cancellationFee')

        if m.get('currency') is not None:
            self.currency = m.get('currency')

        if m.get('nightCount') is not None:
            self.night_count = m.get('nightCount')

        return self

