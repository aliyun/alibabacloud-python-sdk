# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_airticketopen20230117 import models as main_models
from darabonba.model import DaraModel

class TravelokaBookResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.TravelokaBookResponseBodyData = None,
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
            temp_model = main_models.TravelokaBookResponseBodyData()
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

class TravelokaBookResponseBodyData(DaraModel):
    def __init__(
        self,
        tracer_id: str = None,
        book_spec: main_models.TravelokaBookResponseBodyDataBookSpec = None,
        booking_token: str = None,
        failure_reason: str = None,
        status: str = None,
    ):
        self.tracer_id = tracer_id
        self.book_spec = book_spec
        self.booking_token = booking_token
        self.failure_reason = failure_reason
        self.status = status

    def validate(self):
        if self.book_spec:
            self.book_spec.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.tracer_id is not None:
            result['TracerId'] = self.tracer_id

        if self.book_spec is not None:
            result['bookSpec'] = self.book_spec.to_map()

        if self.booking_token is not None:
            result['bookingToken'] = self.booking_token

        if self.failure_reason is not None:
            result['failureReason'] = self.failure_reason

        if self.status is not None:
            result['status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('TracerId') is not None:
            self.tracer_id = m.get('TracerId')

        if m.get('bookSpec') is not None:
            temp_model = main_models.TravelokaBookResponseBodyDataBookSpec()
            self.book_spec = temp_model.from_map(m.get('bookSpec'))

        if m.get('bookingToken') is not None:
            self.booking_token = m.get('bookingToken')

        if m.get('failureReason') is not None:
            self.failure_reason = m.get('failureReason')

        if m.get('status') is not None:
            self.status = m.get('status')

        return self

class TravelokaBookResponseBodyDataBookSpec(DaraModel):
    def __init__(
        self,
        tracer_id: str = None,
        check_in_date: str = None,
        check_out_date: str = None,
        contact: main_models.TravelokaBookResponseBodyDataBookSpecContact = None,
        num_adults: int = None,
        num_children: int = None,
        num_rooms: int = None,
        provider_hotel_id: str = None,
        rate_type: str = None,
        room_specs: List[main_models.TravelokaBookResponseBodyDataBookSpecRoomSpecs] = None,
        selling_rate: main_models.TravelokaBookResponseBodyDataBookSpecSellingRate = None,
        total_search_rate: main_models.TravelokaBookResponseBodyDataBookSpecTotalSearchRate = None,
        unique_id: str = None,
        wifi_included: bool = None,
    ):
        self.tracer_id = tracer_id
        self.check_in_date = check_in_date
        self.check_out_date = check_out_date
        self.contact = contact
        self.num_adults = num_adults
        self.num_children = num_children
        self.num_rooms = num_rooms
        self.provider_hotel_id = provider_hotel_id
        self.rate_type = rate_type
        self.room_specs = room_specs
        self.selling_rate = selling_rate
        self.total_search_rate = total_search_rate
        self.unique_id = unique_id
        self.wifi_included = wifi_included

    def validate(self):
        if self.contact:
            self.contact.validate()
        if self.room_specs:
            for v1 in self.room_specs:
                 if v1:
                    v1.validate()
        if self.selling_rate:
            self.selling_rate.validate()
        if self.total_search_rate:
            self.total_search_rate.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.tracer_id is not None:
            result['TracerId'] = self.tracer_id

        if self.check_in_date is not None:
            result['checkInDate'] = self.check_in_date

        if self.check_out_date is not None:
            result['checkOutDate'] = self.check_out_date

        if self.contact is not None:
            result['contact'] = self.contact.to_map()

        if self.num_adults is not None:
            result['numAdults'] = self.num_adults

        if self.num_children is not None:
            result['numChildren'] = self.num_children

        if self.num_rooms is not None:
            result['numRooms'] = self.num_rooms

        if self.provider_hotel_id is not None:
            result['providerHotelId'] = self.provider_hotel_id

        if self.rate_type is not None:
            result['rateType'] = self.rate_type

        result['roomSpecs'] = []
        if self.room_specs is not None:
            for k1 in self.room_specs:
                result['roomSpecs'].append(k1.to_map() if k1 else None)

        if self.selling_rate is not None:
            result['sellingRate'] = self.selling_rate.to_map()

        if self.total_search_rate is not None:
            result['totalSearchRate'] = self.total_search_rate.to_map()

        if self.unique_id is not None:
            result['uniqueId'] = self.unique_id

        if self.wifi_included is not None:
            result['wifiIncluded'] = self.wifi_included

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('TracerId') is not None:
            self.tracer_id = m.get('TracerId')

        if m.get('checkInDate') is not None:
            self.check_in_date = m.get('checkInDate')

        if m.get('checkOutDate') is not None:
            self.check_out_date = m.get('checkOutDate')

        if m.get('contact') is not None:
            temp_model = main_models.TravelokaBookResponseBodyDataBookSpecContact()
            self.contact = temp_model.from_map(m.get('contact'))

        if m.get('numAdults') is not None:
            self.num_adults = m.get('numAdults')

        if m.get('numChildren') is not None:
            self.num_children = m.get('numChildren')

        if m.get('numRooms') is not None:
            self.num_rooms = m.get('numRooms')

        if m.get('providerHotelId') is not None:
            self.provider_hotel_id = m.get('providerHotelId')

        if m.get('rateType') is not None:
            self.rate_type = m.get('rateType')

        self.room_specs = []
        if m.get('roomSpecs') is not None:
            for k1 in m.get('roomSpecs'):
                temp_model = main_models.TravelokaBookResponseBodyDataBookSpecRoomSpecs()
                self.room_specs.append(temp_model.from_map(k1))

        if m.get('sellingRate') is not None:
            temp_model = main_models.TravelokaBookResponseBodyDataBookSpecSellingRate()
            self.selling_rate = temp_model.from_map(m.get('sellingRate'))

        if m.get('totalSearchRate') is not None:
            temp_model = main_models.TravelokaBookResponseBodyDataBookSpecTotalSearchRate()
            self.total_search_rate = temp_model.from_map(m.get('totalSearchRate'))

        if m.get('uniqueId') is not None:
            self.unique_id = m.get('uniqueId')

        if m.get('wifiIncluded') is not None:
            self.wifi_included = m.get('wifiIncluded')

        return self

class TravelokaBookResponseBodyDataBookSpecTotalSearchRate(DaraModel):
    def __init__(
        self,
        tracer_id: str = None,
        currency: str = None,
        fees: float = None,
        taxes: float = None,
        total_fare: float = None,
    ):
        self.tracer_id = tracer_id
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
        if self.tracer_id is not None:
            result['TracerId'] = self.tracer_id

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
        if m.get('TracerId') is not None:
            self.tracer_id = m.get('TracerId')

        if m.get('currency') is not None:
            self.currency = m.get('currency')

        if m.get('fees') is not None:
            self.fees = m.get('fees')

        if m.get('taxes') is not None:
            self.taxes = m.get('taxes')

        if m.get('totalFare') is not None:
            self.total_fare = m.get('totalFare')

        return self

class TravelokaBookResponseBodyDataBookSpecSellingRate(DaraModel):
    def __init__(
        self,
        tracer_id: str = None,
        currency: str = None,
        fees: float = None,
        taxes: float = None,
        total_fare: float = None,
    ):
        self.tracer_id = tracer_id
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
        if self.tracer_id is not None:
            result['TracerId'] = self.tracer_id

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
        if m.get('TracerId') is not None:
            self.tracer_id = m.get('TracerId')

        if m.get('currency') is not None:
            self.currency = m.get('currency')

        if m.get('fees') is not None:
            self.fees = m.get('fees')

        if m.get('taxes') is not None:
            self.taxes = m.get('taxes')

        if m.get('totalFare') is not None:
            self.total_fare = m.get('totalFare')

        return self

class TravelokaBookResponseBodyDataBookSpecRoomSpecs(DaraModel):
    def __init__(
        self,
        tracer_id: str = None,
        availability_token: str = None,
        breakfast_included: bool = None,
        provider_hotel_room_id: str = None,
        refundable: bool = None,
        selling_rate: main_models.TravelokaBookResponseBodyDataBookSpecRoomSpecsSellingRate = None,
        wifi_included: bool = None,
    ):
        self.tracer_id = tracer_id
        self.availability_token = availability_token
        self.breakfast_included = breakfast_included
        self.provider_hotel_room_id = provider_hotel_room_id
        self.refundable = refundable
        self.selling_rate = selling_rate
        self.wifi_included = wifi_included

    def validate(self):
        if self.selling_rate:
            self.selling_rate.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.tracer_id is not None:
            result['TracerId'] = self.tracer_id

        if self.availability_token is not None:
            result['availabilityToken'] = self.availability_token

        if self.breakfast_included is not None:
            result['breakfastIncluded'] = self.breakfast_included

        if self.provider_hotel_room_id is not None:
            result['providerHotelRoomId'] = self.provider_hotel_room_id

        if self.refundable is not None:
            result['refundable'] = self.refundable

        if self.selling_rate is not None:
            result['sellingRate'] = self.selling_rate.to_map()

        if self.wifi_included is not None:
            result['wifiIncluded'] = self.wifi_included

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('TracerId') is not None:
            self.tracer_id = m.get('TracerId')

        if m.get('availabilityToken') is not None:
            self.availability_token = m.get('availabilityToken')

        if m.get('breakfastIncluded') is not None:
            self.breakfast_included = m.get('breakfastIncluded')

        if m.get('providerHotelRoomId') is not None:
            self.provider_hotel_room_id = m.get('providerHotelRoomId')

        if m.get('refundable') is not None:
            self.refundable = m.get('refundable')

        if m.get('sellingRate') is not None:
            temp_model = main_models.TravelokaBookResponseBodyDataBookSpecRoomSpecsSellingRate()
            self.selling_rate = temp_model.from_map(m.get('sellingRate'))

        if m.get('wifiIncluded') is not None:
            self.wifi_included = m.get('wifiIncluded')

        return self

class TravelokaBookResponseBodyDataBookSpecRoomSpecsSellingRate(DaraModel):
    def __init__(
        self,
        tracer_id: str = None,
        currency: str = None,
        fees: float = None,
        taxes: float = None,
        total_fare: float = None,
    ):
        self.tracer_id = tracer_id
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
        if self.tracer_id is not None:
            result['TracerId'] = self.tracer_id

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
        if m.get('TracerId') is not None:
            self.tracer_id = m.get('TracerId')

        if m.get('currency') is not None:
            self.currency = m.get('currency')

        if m.get('fees') is not None:
            self.fees = m.get('fees')

        if m.get('taxes') is not None:
            self.taxes = m.get('taxes')

        if m.get('totalFare') is not None:
            self.total_fare = m.get('totalFare')

        return self

class TravelokaBookResponseBodyDataBookSpecContact(DaraModel):
    def __init__(
        self,
        tracer_id: str = None,
        email: str = None,
        first_name: str = None,
        last_name: str = None,
        person_title: str = None,
        phone: List[str] = None,
    ):
        self.tracer_id = tracer_id
        self.email = email
        self.first_name = first_name
        self.last_name = last_name
        self.person_title = person_title
        self.phone = phone

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.tracer_id is not None:
            result['TracerId'] = self.tracer_id

        if self.email is not None:
            result['email'] = self.email

        if self.first_name is not None:
            result['firstName'] = self.first_name

        if self.last_name is not None:
            result['lastName'] = self.last_name

        if self.person_title is not None:
            result['personTitle'] = self.person_title

        if self.phone is not None:
            result['phone'] = self.phone

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('TracerId') is not None:
            self.tracer_id = m.get('TracerId')

        if m.get('email') is not None:
            self.email = m.get('email')

        if m.get('firstName') is not None:
            self.first_name = m.get('firstName')

        if m.get('lastName') is not None:
            self.last_name = m.get('lastName')

        if m.get('personTitle') is not None:
            self.person_title = m.get('personTitle')

        if m.get('phone') is not None:
            self.phone = m.get('phone')

        return self

