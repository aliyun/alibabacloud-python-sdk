# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateCnameTokenResponseBody(DaraModel):
    def __init__(
        self,
        expire_time: int = None,
        host_record: str = None,
        token: str = None,
    ):
        # The expiration time of the verification token. The value is a UNIX timestamp in seconds. By default, the token expires 72 hours after it is created.
        self.expire_time = expire_time
        # The full TXT host record name that must be added to the DNS provider. The fixed format is `_dnsauth.<cname>`.
        self.host_record = host_record
        # The system-generated domain ownership verification token, which is used as the DNS TXT record value.
        self.token = token

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.expire_time is not None:
            result['expireTime'] = self.expire_time

        if self.host_record is not None:
            result['hostRecord'] = self.host_record

        if self.token is not None:
            result['token'] = self.token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('expireTime') is not None:
            self.expire_time = m.get('expireTime')

        if m.get('hostRecord') is not None:
            self.host_record = m.get('hostRecord')

        if m.get('token') is not None:
            self.token = m.get('token')

        return self

