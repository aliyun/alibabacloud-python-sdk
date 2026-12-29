# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class TravelokaBulkRoomListShrinkRequest(DaraModel):
    def __init__(
        self,
        cache: bool = None,
        cheapest_only: bool = None,
        check_in_date: str = None,
        check_out_date: str = None,
        children_ages_shrink: str = None,
        currency: str = None,
        hotel_rate_plan_type: str = None,
        locale: str = None,
        num_adults: int = None,
        num_children: int = None,
        num_rooms: int = None,
        provider_hotel_ids_shrink: str = None,
        rate_types_shrink: str = None,
        source_market: str = None,
    ):
        self.cache = cache
        self.cheapest_only = cheapest_only
        self.check_in_date = check_in_date
        self.check_out_date = check_out_date
        self.children_ages_shrink = children_ages_shrink
        self.currency = currency
        self.hotel_rate_plan_type = hotel_rate_plan_type
        self.locale = locale
        self.num_adults = num_adults
        self.num_children = num_children
        self.num_rooms = num_rooms
        self.provider_hotel_ids_shrink = provider_hotel_ids_shrink
        self.rate_types_shrink = rate_types_shrink
        self.source_market = source_market

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cache is not None:
            result['cache'] = self.cache

        if self.cheapest_only is not None:
            result['cheapestOnly'] = self.cheapest_only

        if self.check_in_date is not None:
            result['checkInDate'] = self.check_in_date

        if self.check_out_date is not None:
            result['checkOutDate'] = self.check_out_date

        if self.children_ages_shrink is not None:
            result['childrenAges'] = self.children_ages_shrink

        if self.currency is not None:
            result['currency'] = self.currency

        if self.hotel_rate_plan_type is not None:
            result['hotelRatePlanType'] = self.hotel_rate_plan_type

        if self.locale is not None:
            result['locale'] = self.locale

        if self.num_adults is not None:
            result['numAdults'] = self.num_adults

        if self.num_children is not None:
            result['numChildren'] = self.num_children

        if self.num_rooms is not None:
            result['numRooms'] = self.num_rooms

        if self.provider_hotel_ids_shrink is not None:
            result['providerHotelIds'] = self.provider_hotel_ids_shrink

        if self.rate_types_shrink is not None:
            result['rateTypes'] = self.rate_types_shrink

        if self.source_market is not None:
            result['sourceMarket'] = self.source_market

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('cache') is not None:
            self.cache = m.get('cache')

        if m.get('cheapestOnly') is not None:
            self.cheapest_only = m.get('cheapestOnly')

        if m.get('checkInDate') is not None:
            self.check_in_date = m.get('checkInDate')

        if m.get('checkOutDate') is not None:
            self.check_out_date = m.get('checkOutDate')

        if m.get('childrenAges') is not None:
            self.children_ages_shrink = m.get('childrenAges')

        if m.get('currency') is not None:
            self.currency = m.get('currency')

        if m.get('hotelRatePlanType') is not None:
            self.hotel_rate_plan_type = m.get('hotelRatePlanType')

        if m.get('locale') is not None:
            self.locale = m.get('locale')

        if m.get('numAdults') is not None:
            self.num_adults = m.get('numAdults')

        if m.get('numChildren') is not None:
            self.num_children = m.get('numChildren')

        if m.get('numRooms') is not None:
            self.num_rooms = m.get('numRooms')

        if m.get('providerHotelIds') is not None:
            self.provider_hotel_ids_shrink = m.get('providerHotelIds')

        if m.get('rateTypes') is not None:
            self.rate_types_shrink = m.get('rateTypes')

        if m.get('sourceMarket') is not None:
            self.source_market = m.get('sourceMarket')

        return self

