# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_airticketopen20230117 import models as main_models
from darabonba.model import DaraModel

class TravelokaBookRequest(DaraModel):
    def __init__(
        self,
        check_in_date: str = None,
        check_out_date: str = None,
        children_ages: List[int] = None,
        contact: main_models.TravelokaBookRequestContact = None,
        guests: List[main_models.TravelokaBookRequestGuests] = None,
        num_adults: int = None,
        num_children: int = None,
        num_rooms: int = None,
        provider_hotel_id: str = None,
        room_specs: List[main_models.TravelokaBookRequestRoomSpecs] = None,
        special_request: str = None,
        unique_id: str = None,
    ):
        self.check_in_date = check_in_date
        self.check_out_date = check_out_date
        self.children_ages = children_ages
        self.contact = contact
        self.guests = guests
        self.num_adults = num_adults
        self.num_children = num_children
        self.num_rooms = num_rooms
        # This parameter is required.
        self.provider_hotel_id = provider_hotel_id
        # This parameter is required.
        self.room_specs = room_specs
        self.special_request = special_request
        self.unique_id = unique_id

    def validate(self):
        if self.contact:
            self.contact.validate()
        if self.guests:
            for v1 in self.guests:
                 if v1:
                    v1.validate()
        if self.room_specs:
            for v1 in self.room_specs:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.check_in_date is not None:
            result['checkInDate'] = self.check_in_date

        if self.check_out_date is not None:
            result['checkOutDate'] = self.check_out_date

        if self.children_ages is not None:
            result['childrenAges'] = self.children_ages

        if self.contact is not None:
            result['contact'] = self.contact.to_map()

        result['guests'] = []
        if self.guests is not None:
            for k1 in self.guests:
                result['guests'].append(k1.to_map() if k1 else None)

        if self.num_adults is not None:
            result['numAdults'] = self.num_adults

        if self.num_children is not None:
            result['numChildren'] = self.num_children

        if self.num_rooms is not None:
            result['numRooms'] = self.num_rooms

        if self.provider_hotel_id is not None:
            result['providerHotelId'] = self.provider_hotel_id

        result['roomSpecs'] = []
        if self.room_specs is not None:
            for k1 in self.room_specs:
                result['roomSpecs'].append(k1.to_map() if k1 else None)

        if self.special_request is not None:
            result['specialRequest'] = self.special_request

        if self.unique_id is not None:
            result['uniqueId'] = self.unique_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('checkInDate') is not None:
            self.check_in_date = m.get('checkInDate')

        if m.get('checkOutDate') is not None:
            self.check_out_date = m.get('checkOutDate')

        if m.get('childrenAges') is not None:
            self.children_ages = m.get('childrenAges')

        if m.get('contact') is not None:
            temp_model = main_models.TravelokaBookRequestContact()
            self.contact = temp_model.from_map(m.get('contact'))

        self.guests = []
        if m.get('guests') is not None:
            for k1 in m.get('guests'):
                temp_model = main_models.TravelokaBookRequestGuests()
                self.guests.append(temp_model.from_map(k1))

        if m.get('numAdults') is not None:
            self.num_adults = m.get('numAdults')

        if m.get('numChildren') is not None:
            self.num_children = m.get('numChildren')

        if m.get('numRooms') is not None:
            self.num_rooms = m.get('numRooms')

        if m.get('providerHotelId') is not None:
            self.provider_hotel_id = m.get('providerHotelId')

        self.room_specs = []
        if m.get('roomSpecs') is not None:
            for k1 in m.get('roomSpecs'):
                temp_model = main_models.TravelokaBookRequestRoomSpecs()
                self.room_specs.append(temp_model.from_map(k1))

        if m.get('specialRequest') is not None:
            self.special_request = m.get('specialRequest')

        if m.get('uniqueId') is not None:
            self.unique_id = m.get('uniqueId')

        return self

class TravelokaBookRequestRoomSpecs(DaraModel):
    def __init__(
        self,
        tracer_id: str = None,
        availability_token: str = None,
        breakfast_included: bool = None,
        provider_hotel_room_id: str = None,
        refundable: bool = None,
        selling_rate: main_models.TravelokaBookRequestRoomSpecsSellingRate = None,
        wifi_included: bool = None,
    ):
        self.tracer_id = tracer_id
        # This parameter is required.
        self.availability_token = availability_token
        self.breakfast_included = breakfast_included
        # This parameter is required.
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
            temp_model = main_models.TravelokaBookRequestRoomSpecsSellingRate()
            self.selling_rate = temp_model.from_map(m.get('sellingRate'))

        if m.get('wifiIncluded') is not None:
            self.wifi_included = m.get('wifiIncluded')

        return self

class TravelokaBookRequestRoomSpecsSellingRate(DaraModel):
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

class TravelokaBookRequestGuests(DaraModel):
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

class TravelokaBookRequestContact(DaraModel):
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

