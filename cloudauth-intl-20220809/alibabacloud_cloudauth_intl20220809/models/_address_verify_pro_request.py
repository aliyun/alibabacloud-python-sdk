# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class AddressVerifyProRequest(DaraModel):
    def __init__(
        self,
        allowed_country: str = None,
        device_token: str = None,
        product_code: str = None,
    ):
        # The list of allowed countries and regions. Only PHL (Philippines) is supported.
        self.allowed_country = allowed_country
        # The device token collected by the client SDK.
        self.device_token = device_token
        # The product solution to be integrated. Valid values: ADD_VERIFY_PRO.
        self.product_code = product_code

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.allowed_country is not None:
            result['AllowedCountry'] = self.allowed_country

        if self.device_token is not None:
            result['DeviceToken'] = self.device_token

        if self.product_code is not None:
            result['ProductCode'] = self.product_code

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AllowedCountry') is not None:
            self.allowed_country = m.get('AllowedCountry')

        if m.get('DeviceToken') is not None:
            self.device_token = m.get('DeviceToken')

        if m.get('ProductCode') is not None:
            self.product_code = m.get('ProductCode')

        return self

