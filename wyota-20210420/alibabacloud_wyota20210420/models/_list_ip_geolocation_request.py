# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListIpGeolocationRequest(DaraModel):
    def __init__(
        self,
        client_type: int = None,
        main_biz_type: str = None,
    ):
        # The device type. Valid values: 0: Hardware terminal. 1: Software terminal.
        self.client_type = client_type
        # The main business type.
        self.main_biz_type = main_biz_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.client_type is not None:
            result['ClientType'] = self.client_type

        if self.main_biz_type is not None:
            result['MainBizType'] = self.main_biz_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClientType') is not None:
            self.client_type = m.get('ClientType')

        if m.get('MainBizType') is not None:
            self.main_biz_type = m.get('MainBizType')

        return self

