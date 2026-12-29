# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_airticketopen20230117 import models as main_models
from darabonba.model import DaraModel

class TravelokaHotelListResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.TravelokaHotelListResponseBodyData = None,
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
            temp_model = main_models.TravelokaHotelListResponseBodyData()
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

class TravelokaHotelListResponseBodyData(DaraModel):
    def __init__(
        self,
        results: List[main_models.TravelokaHotelListResponseBodyDataResults] = None,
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
                temp_model = main_models.TravelokaHotelListResponseBodyDataResults()
                self.results.append(temp_model.from_map(k1))

        return self

class TravelokaHotelListResponseBodyDataResults(DaraModel):
    def __init__(
        self,
        tracer_id: str = None,
        hotel_inventory: main_models.TravelokaHotelListResponseBodyDataResultsHotelInventory = None,
        provider_hotel_id: str = None,
        rooms: List[main_models.TravelokaHotelListResponseBodyDataResultsRooms] = None,
    ):
        self.tracer_id = tracer_id
        self.hotel_inventory = hotel_inventory
        self.provider_hotel_id = provider_hotel_id
        self.rooms = rooms

    def validate(self):
        if self.hotel_inventory:
            self.hotel_inventory.validate()
        if self.rooms:
            for v1 in self.rooms:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.tracer_id is not None:
            result['TracerId'] = self.tracer_id

        if self.hotel_inventory is not None:
            result['hotelInventory'] = self.hotel_inventory.to_map()

        if self.provider_hotel_id is not None:
            result['providerHotelId'] = self.provider_hotel_id

        result['rooms'] = []
        if self.rooms is not None:
            for k1 in self.rooms:
                result['rooms'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('TracerId') is not None:
            self.tracer_id = m.get('TracerId')

        if m.get('hotelInventory') is not None:
            temp_model = main_models.TravelokaHotelListResponseBodyDataResultsHotelInventory()
            self.hotel_inventory = temp_model.from_map(m.get('hotelInventory'))

        if m.get('providerHotelId') is not None:
            self.provider_hotel_id = m.get('providerHotelId')

        self.rooms = []
        if m.get('rooms') is not None:
            for k1 in m.get('rooms'):
                temp_model = main_models.TravelokaHotelListResponseBodyDataResultsRooms()
                self.rooms.append(temp_model.from_map(k1))

        return self

class TravelokaHotelListResponseBodyDataResultsRooms(DaraModel):
    def __init__(
        self,
        beds: List[main_models.TravelokaHotelListResponseBodyDataResultsRoomsBeds] = None,
        occupancy_policy: main_models.TravelokaHotelListResponseBodyDataResultsRoomsOccupancyPolicy = None,
        provider_hotel_room_id: str = None,
        rate_type: str = None,
    ):
        self.beds = beds
        self.occupancy_policy = occupancy_policy
        self.provider_hotel_room_id = provider_hotel_room_id
        self.rate_type = rate_type

    def validate(self):
        if self.beds:
            for v1 in self.beds:
                 if v1:
                    v1.validate()
        if self.occupancy_policy:
            self.occupancy_policy.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['beds'] = []
        if self.beds is not None:
            for k1 in self.beds:
                result['beds'].append(k1.to_map() if k1 else None)

        if self.occupancy_policy is not None:
            result['occupancyPolicy'] = self.occupancy_policy.to_map()

        if self.provider_hotel_room_id is not None:
            result['providerHotelRoomId'] = self.provider_hotel_room_id

        if self.rate_type is not None:
            result['rateType'] = self.rate_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.beds = []
        if m.get('beds') is not None:
            for k1 in m.get('beds'):
                temp_model = main_models.TravelokaHotelListResponseBodyDataResultsRoomsBeds()
                self.beds.append(temp_model.from_map(k1))

        if m.get('occupancyPolicy') is not None:
            temp_model = main_models.TravelokaHotelListResponseBodyDataResultsRoomsOccupancyPolicy()
            self.occupancy_policy = temp_model.from_map(m.get('occupancyPolicy'))

        if m.get('providerHotelRoomId') is not None:
            self.provider_hotel_room_id = m.get('providerHotelRoomId')

        if m.get('rateType') is not None:
            self.rate_type = m.get('rateType')

        return self

class TravelokaHotelListResponseBodyDataResultsRoomsOccupancyPolicy(DaraModel):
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

class TravelokaHotelListResponseBodyDataResultsRoomsBeds(DaraModel):
    def __init__(
        self,
        bed_type: str = None,
        num_beds: int = None,
    ):
        self.bed_type = bed_type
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

        if self.num_beds is not None:
            result['numBeds'] = self.num_beds

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('bedType') is not None:
            self.bed_type = m.get('bedType')

        if m.get('numBeds') is not None:
            self.num_beds = m.get('numBeds')

        return self

class TravelokaHotelListResponseBodyDataResultsHotelInventory(DaraModel):
    def __init__(
        self,
        currency: str = None,
        hotel_room_name: str = None,
        max_extra_beds: int = None,
        num_charged_rooms: int = None,
        provider_original_rate: main_models.TravelokaHotelListResponseBodyDataResultsHotelInventoryProviderOriginalRate = None,
    ):
        self.currency = currency
        self.hotel_room_name = hotel_room_name
        self.max_extra_beds = max_extra_beds
        self.num_charged_rooms = num_charged_rooms
        self.provider_original_rate = provider_original_rate

    def validate(self):
        if self.provider_original_rate:
            self.provider_original_rate.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.currency is not None:
            result['currency'] = self.currency

        if self.hotel_room_name is not None:
            result['hotelRoomName'] = self.hotel_room_name

        if self.max_extra_beds is not None:
            result['maxExtraBeds'] = self.max_extra_beds

        if self.num_charged_rooms is not None:
            result['numChargedRooms'] = self.num_charged_rooms

        if self.provider_original_rate is not None:
            result['providerOriginalRate'] = self.provider_original_rate.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('currency') is not None:
            self.currency = m.get('currency')

        if m.get('hotelRoomName') is not None:
            self.hotel_room_name = m.get('hotelRoomName')

        if m.get('maxExtraBeds') is not None:
            self.max_extra_beds = m.get('maxExtraBeds')

        if m.get('numChargedRooms') is not None:
            self.num_charged_rooms = m.get('numChargedRooms')

        if m.get('providerOriginalRate') is not None:
            temp_model = main_models.TravelokaHotelListResponseBodyDataResultsHotelInventoryProviderOriginalRate()
            self.provider_original_rate = temp_model.from_map(m.get('providerOriginalRate'))

        return self

class TravelokaHotelListResponseBodyDataResultsHotelInventoryProviderOriginalRate(DaraModel):
    def __init__(
        self,
        fees: float = None,
        taxes: float = None,
        total_fare: float = None,
    ):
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
        if self.fees is not None:
            result['fees'] = self.fees

        if self.taxes is not None:
            result['taxes'] = self.taxes

        if self.total_fare is not None:
            result['totalFare'] = self.total_fare

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('fees') is not None:
            self.fees = m.get('fees')

        if m.get('taxes') is not None:
            self.taxes = m.get('taxes')

        if m.get('totalFare') is not None:
            self.total_fare = m.get('totalFare')

        return self

