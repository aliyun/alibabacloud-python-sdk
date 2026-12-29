# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class TravelokaRoomListShrinkRequest(DaraModel):
    def __init__(
        self,
        account_no: int = None,
        availability_token: str = None,
        cache: bool = None,
        check_in_date: str = None,
        check_out_date: str = None,
        children_ages_shrink: str = None,
        currency: str = None,
        locale: str = None,
        num_adults: int = None,
        num_children: int = None,
        num_rooms: int = None,
        provider_hotel_id: str = None,
        provider_hotel_room_id: str = None,
        rate_types_shrink: str = None,
    ):
        self.account_no = account_no
        self.availability_token = availability_token
        self.cache = cache
        self.check_in_date = check_in_date
        self.check_out_date = check_out_date
        self.children_ages_shrink = children_ages_shrink
        self.currency = currency
        self.locale = locale
        self.num_adults = num_adults
        self.num_children = num_children
        self.num_rooms = num_rooms
        self.provider_hotel_id = provider_hotel_id
        self.provider_hotel_room_id = provider_hotel_room_id
        self.rate_types_shrink = rate_types_shrink

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.account_no is not None:
            result['AccountNo'] = self.account_no

        if self.availability_token is not None:
            result['availabilityToken'] = self.availability_token

        if self.cache is not None:
            result['cache'] = self.cache

        if self.check_in_date is not None:
            result['checkInDate'] = self.check_in_date

        if self.check_out_date is not None:
            result['checkOutDate'] = self.check_out_date

        if self.children_ages_shrink is not None:
            result['childrenAges'] = self.children_ages_shrink

        if self.currency is not None:
            result['currency'] = self.currency

        if self.locale is not None:
            result['locale'] = self.locale

        if self.num_adults is not None:
            result['numAdults'] = self.num_adults

        if self.num_children is not None:
            result['numChildren'] = self.num_children

        if self.num_rooms is not None:
            result['numRooms'] = self.num_rooms

        if self.provider_hotel_id is not None:
            result['providerHotelId'] = self.provider_hotel_id

        if self.provider_hotel_room_id is not None:
            result['providerHotelRoomId'] = self.provider_hotel_room_id

        if self.rate_types_shrink is not None:
            result['rateTypes'] = self.rate_types_shrink

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccountNo') is not None:
            self.account_no = m.get('AccountNo')

        if m.get('availabilityToken') is not None:
            self.availability_token = m.get('availabilityToken')

        if m.get('cache') is not None:
            self.cache = m.get('cache')

        if m.get('checkInDate') is not None:
            self.check_in_date = m.get('checkInDate')

        if m.get('checkOutDate') is not None:
            self.check_out_date = m.get('checkOutDate')

        if m.get('childrenAges') is not None:
            self.children_ages_shrink = m.get('childrenAges')

        if m.get('currency') is not None:
            self.currency = m.get('currency')

        if m.get('locale') is not None:
            self.locale = m.get('locale')

        if m.get('numAdults') is not None:
            self.num_adults = m.get('numAdults')

        if m.get('numChildren') is not None:
            self.num_children = m.get('numChildren')

        if m.get('numRooms') is not None:
            self.num_rooms = m.get('numRooms')

        if m.get('providerHotelId') is not None:
            self.provider_hotel_id = m.get('providerHotelId')

        if m.get('providerHotelRoomId') is not None:
            self.provider_hotel_room_id = m.get('providerHotelRoomId')

        if m.get('rateTypes') is not None:
            self.rate_types_shrink = m.get('rateTypes')

        return self

