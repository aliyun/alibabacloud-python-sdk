# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_airticketopen20230117 import models as main_models
from darabonba.model import DaraModel

class TravelokaIssueRequest(DaraModel):
    def __init__(
        self,
        hotel_booking: main_models.TravelokaIssueRequestHotelBooking = None,
    ):
        self.hotel_booking = hotel_booking

    def validate(self):
        if self.hotel_booking:
            self.hotel_booking.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.hotel_booking is not None:
            result['hotelBooking'] = self.hotel_booking.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('hotelBooking') is not None:
            temp_model = main_models.TravelokaIssueRequestHotelBooking()
            self.hotel_booking = temp_model.from_map(m.get('hotelBooking'))

        return self

class TravelokaIssueRequestHotelBooking(DaraModel):
    def __init__(
        self,
        booking_token: str = None,
        provider_hotel_id: str = None,
        rooms: List[main_models.TravelokaIssueRequestHotelBookingRooms] = None,
        unique_id: str = None,
    ):
        self.booking_token = booking_token
        self.provider_hotel_id = provider_hotel_id
        self.rooms = rooms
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
        if self.booking_token is not None:
            result['bookingToken'] = self.booking_token

        if self.provider_hotel_id is not None:
            result['providerHotelId'] = self.provider_hotel_id

        result['rooms'] = []
        if self.rooms is not None:
            for k1 in self.rooms:
                result['rooms'].append(k1.to_map() if k1 else None)

        if self.unique_id is not None:
            result['uniqueId'] = self.unique_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('bookingToken') is not None:
            self.booking_token = m.get('bookingToken')

        if m.get('providerHotelId') is not None:
            self.provider_hotel_id = m.get('providerHotelId')

        self.rooms = []
        if m.get('rooms') is not None:
            for k1 in m.get('rooms'):
                temp_model = main_models.TravelokaIssueRequestHotelBookingRooms()
                self.rooms.append(temp_model.from_map(k1))

        if m.get('uniqueId') is not None:
            self.unique_id = m.get('uniqueId')

        return self

class TravelokaIssueRequestHotelBookingRooms(DaraModel):
    def __init__(
        self,
        availability_token: str = None,
        guest_info: main_models.TravelokaIssueRequestHotelBookingRoomsGuestInfo = None,
        per_room_booked_rate: main_models.TravelokaIssueRequestHotelBookingRoomsPerRoomBookedRate = None,
        provider_hotel_room_id: str = None,
    ):
        self.availability_token = availability_token
        self.guest_info = guest_info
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
            temp_model = main_models.TravelokaIssueRequestHotelBookingRoomsGuestInfo()
            self.guest_info = temp_model.from_map(m.get('guestInfo'))

        if m.get('perRoomBookedRate') is not None:
            temp_model = main_models.TravelokaIssueRequestHotelBookingRoomsPerRoomBookedRate()
            self.per_room_booked_rate = temp_model.from_map(m.get('perRoomBookedRate'))

        if m.get('providerHotelRoomId') is not None:
            self.provider_hotel_room_id = m.get('providerHotelRoomId')

        return self

class TravelokaIssueRequestHotelBookingRoomsPerRoomBookedRate(DaraModel):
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

class TravelokaIssueRequestHotelBookingRoomsGuestInfo(DaraModel):
    def __init__(
        self,
        guests: List[main_models.TravelokaIssueRequestHotelBookingRoomsGuestInfoGuests] = None,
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
                temp_model = main_models.TravelokaIssueRequestHotelBookingRoomsGuestInfoGuests()
                self.guests.append(temp_model.from_map(k1))

        if m.get('numAdults') is not None:
            self.num_adults = m.get('numAdults')

        if m.get('numChildren') is not None:
            self.num_children = m.get('numChildren')

        return self

class TravelokaIssueRequestHotelBookingRoomsGuestInfoGuests(DaraModel):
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

