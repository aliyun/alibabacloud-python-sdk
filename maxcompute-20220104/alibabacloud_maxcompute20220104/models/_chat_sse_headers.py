# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict

from darabonba.model import DaraModel

class ChatSseHeaders(DaraModel):
    def __init__(
        self,
        common_headers: Dict[str, str] = None,
        ak_proven: str = None,
        x_acs_accept_language: str = None,
    ):
        self.common_headers = common_headers
        # The credential used to verify the ownership of the AccessKey (AK) identity. This parameter is automatically injected by the POP gateway during request forwarding. Callers do not need to pass this parameter.
        self.ak_proven = ak_proven
        # The language of the reply. Valid values: zh-CN (default, Chinese) and en (English). Language values starting with en are processed as English. Values such as zh, zh-CN, zh-Hans, and zh-SG are processed as Chinese. Other values fall back to Chinese.
        self.x_acs_accept_language = x_acs_accept_language

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.common_headers is not None:
            result['commonHeaders'] = self.common_headers

        if self.ak_proven is not None:
            result['AkProven'] = self.ak_proven

        if self.x_acs_accept_language is not None:
            result['x-acs-accept-language'] = self.x_acs_accept_language

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('commonHeaders') is not None:
            self.common_headers = m.get('commonHeaders')

        if m.get('AkProven') is not None:
            self.ak_proven = m.get('AkProven')

        if m.get('x-acs-accept-language') is not None:
            self.x_acs_accept_language = m.get('x-acs-accept-language')

        return self

