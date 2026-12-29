# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_airticketopen20230117 import models as main_models
from darabonba.model import DaraModel

class TravelokaCancelRequest(DaraModel):
    def __init__(
        self,
        hotel_booking: main_models.TravelokaCancelRequestHotelBooking = None,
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
            temp_model = main_models.TravelokaCancelRequestHotelBooking()
            self.hotel_booking = temp_model.from_map(m.get('hotelBooking'))

        return self

class TravelokaCancelRequestHotelBooking(DaraModel):
    def __init__(
        self,
        hotel_room_booking_ids: List[str] = None,
        issuance_id: str = None,
        unique_id: str = None,
    ):
        self.hotel_room_booking_ids = hotel_room_booking_ids
        self.issuance_id = issuance_id
        self.unique_id = unique_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.hotel_room_booking_ids is not None:
            result['hotelRoomBookingIds'] = self.hotel_room_booking_ids

        if self.issuance_id is not None:
            result['issuanceId'] = self.issuance_id

        if self.unique_id is not None:
            result['uniqueId'] = self.unique_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('hotelRoomBookingIds') is not None:
            self.hotel_room_booking_ids = m.get('hotelRoomBookingIds')

        if m.get('issuanceId') is not None:
            self.issuance_id = m.get('issuanceId')

        if m.get('uniqueId') is not None:
            self.unique_id = m.get('uniqueId')

        return self

