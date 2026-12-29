# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_airticketopen20230117 import models as main_models
from darabonba.model import DaraModel

class TravelokaIssueResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.TravelokaIssueResponseBodyData = None,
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
            temp_model = main_models.TravelokaIssueResponseBodyData()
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

class TravelokaIssueResponseBodyData(DaraModel):
    def __init__(
        self,
        tracer_id: str = None,
        booking: main_models.TravelokaIssueResponseBodyDataBooking = None,
        failure_reason: str = None,
        status: str = None,
    ):
        self.tracer_id = tracer_id
        self.booking = booking
        self.failure_reason = failure_reason
        self.status = status

    def validate(self):
        if self.booking:
            self.booking.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.tracer_id is not None:
            result['TracerId'] = self.tracer_id

        if self.booking is not None:
            result['booking'] = self.booking.to_map()

        if self.failure_reason is not None:
            result['failureReason'] = self.failure_reason

        if self.status is not None:
            result['status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('TracerId') is not None:
            self.tracer_id = m.get('TracerId')

        if m.get('booking') is not None:
            temp_model = main_models.TravelokaIssueResponseBodyDataBooking()
            self.booking = temp_model.from_map(m.get('booking'))

        if m.get('failureReason') is not None:
            self.failure_reason = m.get('failureReason')

        if m.get('status') is not None:
            self.status = m.get('status')

        return self

class TravelokaIssueResponseBodyDataBooking(DaraModel):
    def __init__(
        self,
        issuance_id: str = None,
        provider_hotel_id: str = None,
        rooms: List[main_models.TravelokaIssueResponseBodyDataBookingRooms] = None,
        source_provider: str = None,
        unique_id: str = None,
    ):
        self.issuance_id = issuance_id
        self.provider_hotel_id = provider_hotel_id
        self.rooms = rooms
        self.source_provider = source_provider
        self.unique_id = unique_id

    def validate(self):
        if self.rooms:
            for v1 in self.rooms:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.issuance_id is not None:
            result['issuanceId'] = self.issuance_id

        if self.provider_hotel_id is not None:
            result['providerHotelId'] = self.provider_hotel_id

        result['rooms'] = []
        if self.rooms is not None:
            for k1 in self.rooms:
                result['rooms'].append(k1.to_map() if k1 else None)

        if self.source_provider is not None:
            result['sourceProvider'] = self.source_provider

        if self.unique_id is not None:
            result['uniqueId'] = self.unique_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('issuanceId') is not None:
            self.issuance_id = m.get('issuanceId')

        if m.get('providerHotelId') is not None:
            self.provider_hotel_id = m.get('providerHotelId')

        self.rooms = []
        if m.get('rooms') is not None:
            for k1 in m.get('rooms'):
                temp_model = main_models.TravelokaIssueResponseBodyDataBookingRooms()
                self.rooms.append(temp_model.from_map(k1))

        if m.get('sourceProvider') is not None:
            self.source_provider = m.get('sourceProvider')

        if m.get('uniqueId') is not None:
            self.unique_id = m.get('uniqueId')

        return self

class TravelokaIssueResponseBodyDataBookingRooms(DaraModel):
    def __init__(
        self,
        availability_token: str = None,
        guest_info: main_models.TravelokaIssueResponseBodyDataBookingRoomsGuestInfo = None,
        hotel_room_booking_id: str = None,
        per_room_booked_rate: main_models.TravelokaIssueResponseBodyDataBookingRoomsPerRoomBookedRate = None,
        provider_hotel_room_id: str = None,
    ):
        self.availability_token = availability_token
        self.guest_info = guest_info
        self.hotel_room_booking_id = hotel_room_booking_id
        self.per_room_booked_rate = per_room_booked_rate
        self.provider_hotel_room_id = provider_hotel_room_id

    def validate(self):
        if self.guest_info:
            self.guest_info.validate()
        if self.per_room_booked_rate:
            self.per_room_booked_rate.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.availability_token is not None:
            result['availabilityToken'] = self.availability_token

        if self.guest_info is not None:
            result['guestInfo'] = self.guest_info.to_map()

        if self.hotel_room_booking_id is not None:
            result['hotelRoomBookingId'] = self.hotel_room_booking_id

        if self.per_room_booked_rate is not None:
            result['perRoomBookedRate'] = self.per_room_booked_rate.to_map()

        if self.provider_hotel_room_id is not None:
            result['providerHotelRoomId'] = self.provider_hotel_room_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('availabilityToken') is not None:
            self.availability_token = m.get('availabilityToken')

        if m.get('guestInfo') is not None:
            temp_model = main_models.TravelokaIssueResponseBodyDataBookingRoomsGuestInfo()
            self.guest_info = temp_model.from_map(m.get('guestInfo'))

        if m.get('hotelRoomBookingId') is not None:
            self.hotel_room_booking_id = m.get('hotelRoomBookingId')

        if m.get('perRoomBookedRate') is not None:
            temp_model = main_models.TravelokaIssueResponseBodyDataBookingRoomsPerRoomBookedRate()
            self.per_room_booked_rate = temp_model.from_map(m.get('perRoomBookedRate'))

        if m.get('providerHotelRoomId') is not None:
            self.provider_hotel_room_id = m.get('providerHotelRoomId')

        return self

class TravelokaIssueResponseBodyDataBookingRoomsPerRoomBookedRate(DaraModel):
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

class TravelokaIssueResponseBodyDataBookingRoomsGuestInfo(DaraModel):
    def __init__(
        self,
        guests: List[main_models.TravelokaIssueResponseBodyDataBookingRoomsGuestInfoGuests] = None,
        num_adults: int = None,
        num_children: int = None,
    ):
        self.guests = guests
        self.num_adults = num_adults
        self.num_children = num_children

    def validate(self):
        if self.guests:
            for v1 in self.guests:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['guests'] = []
        if self.guests is not None:
            for k1 in self.guests:
                result['guests'].append(k1.to_map() if k1 else None)

        if self.num_adults is not None:
            result['numAdults'] = self.num_adults

        if self.num_children is not None:
            result['numChildren'] = self.num_children

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.guests = []
        if m.get('guests') is not None:
            for k1 in m.get('guests'):
                temp_model = main_models.TravelokaIssueResponseBodyDataBookingRoomsGuestInfoGuests()
                self.guests.append(temp_model.from_map(k1))

        if m.get('numAdults') is not None:
            self.num_adults = m.get('numAdults')

        if m.get('numChildren') is not None:
            self.num_children = m.get('numChildren')

        return self

class TravelokaIssueResponseBodyDataBookingRoomsGuestInfoGuests(DaraModel):
    def __init__(
        self,
        tracer_id: str = None,
        first_name: str = None,
        last_name: str = None,
        title: str = None,
    ):
        self.tracer_id = tracer_id
        self.first_name = first_name
        self.last_name = last_name
        self.title = title

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.tracer_id is not None:
            result['TracerId'] = self.tracer_id

        if self.first_name is not None:
            result['firstName'] = self.first_name

        if self.last_name is not None:
            result['lastName'] = self.last_name

        if self.title is not None:
            result['title'] = self.title

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('TracerId') is not None:
            self.tracer_id = m.get('TracerId')

        if m.get('firstName') is not None:
            self.first_name = m.get('firstName')

        if m.get('lastName') is not None:
            self.last_name = m.get('lastName')

        if m.get('title') is not None:
            self.title = m.get('title')

        return self

