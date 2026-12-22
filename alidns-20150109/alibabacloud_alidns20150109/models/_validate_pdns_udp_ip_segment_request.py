# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ValidatePdnsUdpIpSegmentRequest(DaraModel):
    def __init__(
        self,
        ip: str = None,
        ip_token: str = None,
        lang: str = None,
    ):
        # The IP address of the Public DNS enterprise recursive gateway.
        self.ip = ip
        # The client IP validation token. The service uses this token to look up cached client IP addresses. If no match is found, the client IP address in the request is used.
        self.ip_token = ip_token
        # Specifies the language of the request and response messages. Valid values: zh for Chinese and en for English. Default value: zh.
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

        if self.ip_token is not None:
            result['IpToken'] = self.ip_token

        if self.lang is not None:
            result['Lang'] = self.lang

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Ip') is not None:
            self.ip = m.get('Ip')

        if m.get('IpToken') is not None:
            self.ip_token = m.get('IpToken')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        return self

