# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateWhiteListRequest(DaraModel):
    def __init__(
        self,
        registry_id: int = None,
        white_list: str = None,
    ):
        # The ID of the image registry. You can call the [PageImageRegistry](~~PageImageRegistry~~) operation to retrieve the value of this parameter.
        # 
        # This parameter is required.
        self.registry_id = registry_id
        # The whitelist. If you specify multiple IP addresses to be added to the whitelist, separate them with semicolons (;). You can specify up to 20 IP addresses. Each entry supports a single IPv4 address or a CIDR block. Only the /8, /16, and /24 subnet masks are supported. If you use commas (,) as separators, the validation fails and an IllegalParameter error (HTTP 400, error code -101) is returned.
        # 
        # This parameter is required.
        self.white_list = white_list

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.registry_id is not None:
            result['RegistryId'] = self.registry_id

        if self.white_list is not None:
            result['WhiteList'] = self.white_list

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('RegistryId') is not None:
            self.registry_id = m.get('RegistryId')

        if m.get('WhiteList') is not None:
            self.white_list = m.get('WhiteList')

        return self

