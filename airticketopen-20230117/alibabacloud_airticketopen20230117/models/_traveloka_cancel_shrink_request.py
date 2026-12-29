# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class TravelokaCancelShrinkRequest(DaraModel):
    def __init__(
        self,
        hotel_booking_shrink: str = None,
    ):
        self.hotel_booking_shrink = hotel_booking_shrink

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.hotel_booking_shrink is not None:
            result['hotelBooking'] = self.hotel_booking_shrink

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('hotelBooking') is not None:
            self.hotel_booking_shrink = m.get('hotelBooking')

        return self

