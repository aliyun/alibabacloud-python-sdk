# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class TravelokaBookingSummaryRequest(DaraModel):
    def __init__(
        self,
        availability_token: str = None,
        booking_token: str = None,
        issuance_id: str = None,
        unique_id: str = None,
    ):
        self.availability_token = availability_token
        self.booking_token = booking_token
        self.issuance_id = issuance_id
        self.unique_id = unique_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.availability_token is not None:
            result['availabilityToken'] = self.availability_token

        if self.booking_token is not None:
            result['bookingToken'] = self.booking_token

        if self.issuance_id is not None:
            result['issuanceId'] = self.issuance_id

        if self.unique_id is not None:
            result['uniqueId'] = self.unique_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('availabilityToken') is not None:
            self.availability_token = m.get('availabilityToken')

        if m.get('bookingToken') is not None:
            self.booking_token = m.get('bookingToken')

        if m.get('issuanceId') is not None:
            self.issuance_id = m.get('issuanceId')

        if m.get('uniqueId') is not None:
            self.unique_id = m.get('uniqueId')

        return self

