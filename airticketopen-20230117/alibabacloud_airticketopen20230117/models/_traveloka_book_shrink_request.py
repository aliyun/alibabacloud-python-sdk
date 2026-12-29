# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class TravelokaBookShrinkRequest(DaraModel):
    def __init__(
        self,
        check_in_date: str = None,
        check_out_date: str = None,
        children_ages_shrink: str = None,
        contact_shrink: str = None,
        guests_shrink: str = None,
        num_adults: int = None,
        num_children: int = None,
        num_rooms: int = None,
        provider_hotel_id: str = None,
        room_specs_shrink: str = None,
        special_request: str = None,
        unique_id: str = None,
    ):
        self.check_in_date = check_in_date
        self.check_out_date = check_out_date
        self.children_ages_shrink = children_ages_shrink
        self.contact_shrink = contact_shrink
        self.guests_shrink = guests_shrink
        self.num_adults = num_adults
        self.num_children = num_children
        self.num_rooms = num_rooms
        # This parameter is required.
        self.provider_hotel_id = provider_hotel_id
        # This parameter is required.
        self.room_specs_shrink = room_specs_shrink
        self.special_request = special_request
        self.unique_id = unique_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.check_in_date is not None:
            result['checkInDate'] = self.check_in_date

        if self.check_out_date is not None:
            result['checkOutDate'] = self.check_out_date

        if self.children_ages_shrink is not None:
            result['childrenAges'] = self.children_ages_shrink

        if self.contact_shrink is not None:
            result['contact'] = self.contact_shrink

        if self.guests_shrink is not None:
            result['guests'] = self.guests_shrink

        if self.num_adults is not None:
            result['numAdults'] = self.num_adults

        if self.num_children is not None:
            result['numChildren'] = self.num_children

        if self.num_rooms is not None:
            result['numRooms'] = self.num_rooms

        if self.provider_hotel_id is not None:
            result['providerHotelId'] = self.provider_hotel_id

        if self.room_specs_shrink is not None:
            result['roomSpecs'] = self.room_specs_shrink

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
            self.children_ages_shrink = m.get('childrenAges')

        if m.get('contact') is not None:
            self.contact_shrink = m.get('contact')

        if m.get('guests') is not None:
            self.guests_shrink = m.get('guests')

        if m.get('numAdults') is not None:
            self.num_adults = m.get('numAdults')

        if m.get('numChildren') is not None:
            self.num_children = m.get('numChildren')

        if m.get('numRooms') is not None:
            self.num_rooms = m.get('numRooms')

        if m.get('providerHotelId') is not None:
            self.provider_hotel_id = m.get('providerHotelId')

        if m.get('roomSpecs') is not None:
            self.room_specs_shrink = m.get('roomSpecs')

        if m.get('specialRequest') is not None:
            self.special_request = m.get('specialRequest')

        if m.get('uniqueId') is not None:
            self.unique_id = m.get('uniqueId')

        return self

