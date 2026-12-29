# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class TravelokaHotelOperationV2Request(DaraModel):
    def __init__(
        self,
        country_isos: List[str] = None,
        fields: List[str] = None,
        from_: str = None,
        last_update_time: str = None,
        locale: str = None,
        provider_hotel_ids: List[str] = None,
        to: str = None,
    ):
        self.country_isos = country_isos
        self.fields = fields
        self.from_ = from_
        self.last_update_time = last_update_time
        self.locale = locale
        self.provider_hotel_ids = provider_hotel_ids
        self.to = to

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.country_isos is not None:
            result['countryISOs'] = self.country_isos

        if self.fields is not None:
            result['fields'] = self.fields

        if self.from_ is not None:
            result['from'] = self.from_

        if self.last_update_time is not None:
            result['lastUpdateTime'] = self.last_update_time

        if self.locale is not None:
            result['locale'] = self.locale

        if self.provider_hotel_ids is not None:
            result['providerHotelIds'] = self.provider_hotel_ids

        if self.to is not None:
            result['to'] = self.to

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('countryISOs') is not None:
            self.country_isos = m.get('countryISOs')

        if m.get('fields') is not None:
            self.fields = m.get('fields')

        if m.get('from') is not None:
            self.from_ = m.get('from')

        if m.get('lastUpdateTime') is not None:
            self.last_update_time = m.get('lastUpdateTime')

        if m.get('locale') is not None:
            self.locale = m.get('locale')

        if m.get('providerHotelIds') is not None:
            self.provider_hotel_ids = m.get('providerHotelIds')

        if m.get('to') is not None:
            self.to = m.get('to')

        return self

