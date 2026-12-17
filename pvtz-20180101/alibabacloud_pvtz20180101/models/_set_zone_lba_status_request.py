# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SetZoneLbaStatusRequest(DaraModel):
    def __init__(
        self,
        client_token: str = None,
        lang: str = None,
        line: str = None,
        open: bool = None,
        rr: str = None,
        type: str = None,
        user_client_ip: str = None,
        zone_id: str = None,
    ):
        # Ensures the idempotence of the request. You can generate a parameter value on your client to ensure that the value is unique across different requests. The ClientToken parameter supports only ASCII characters and can be up to 64 characters in length. For more information, see How to ensure idempotence.
        self.client_token = client_token
        # The language.
        self.lang = lang
        # The DNS line.
        # 
        # This parameter is required.
        self.line = line
        # Specifies whether to enable weight configuration. Valid values:
        # 
        # - **true**: Enabled.
        # - **false**: Disabled.
        # 
        # This parameter is required.
        self.open = open
        # The hostname record.
        # 
        # This parameter is required.
        self.rr = rr
        # The DNS record type. Only **A** and **AAAA** records support the weight switch.
        # 
        # This parameter is required.
        self.type = type
        # The user IP address.
        self.user_client_ip = user_client_ip
        # The zone ID.
        # 
        # This parameter is required.
        self.zone_id = zone_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.line is not None:
            result['Line'] = self.line

        if self.open is not None:
            result['Open'] = self.open

        if self.rr is not None:
            result['Rr'] = self.rr

        if self.type is not None:
            result['Type'] = self.type

        if self.user_client_ip is not None:
            result['UserClientIp'] = self.user_client_ip

        if self.zone_id is not None:
            result['ZoneId'] = self.zone_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('Line') is not None:
            self.line = m.get('Line')

        if m.get('Open') is not None:
            self.open = m.get('Open')

        if m.get('Rr') is not None:
            self.rr = m.get('Rr')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        if m.get('UserClientIp') is not None:
            self.user_client_ip = m.get('UserClientIp')

        if m.get('ZoneId') is not None:
            self.zone_id = m.get('ZoneId')

        return self

