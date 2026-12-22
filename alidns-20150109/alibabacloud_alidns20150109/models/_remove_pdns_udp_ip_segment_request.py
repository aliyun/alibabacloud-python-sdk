# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class RemovePdnsUdpIpSegmentRequest(DaraModel):
    def __init__(
        self,
        ip: str = None,
        lang: str = None,
    ):
        # The IP address of the enterprise recursive gateway for public DNS.
        self.ip = ip
        # Specifies the language of the request and response. Valid values: zh: Chinese. en: English. Default value: zh.
        self.lang = lang

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.ip is not None:
            result['Ip'] = self.ip

        if self.lang is not None:
            result['Lang'] = self.lang

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Ip') is not None:
            self.ip = m.get('Ip')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        return self

