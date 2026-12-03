# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UnbindCustomDomainRequest(DaraModel):
    def __init__(
        self,
        custom_domain: str = None,
        main_biz_type: str = None,
    ):
        # The custom domain name to be dissociated.
        self.custom_domain = custom_domain
        # The business type that corresponds to the custom domain name configuration.
        self.main_biz_type = main_biz_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.custom_domain is not None:
            result['CustomDomain'] = self.custom_domain

        if self.main_biz_type is not None:
            result['MainBizType'] = self.main_biz_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CustomDomain') is not None:
            self.custom_domain = m.get('CustomDomain')

        if m.get('MainBizType') is not None:
            self.main_biz_type = m.get('MainBizType')

        return self

