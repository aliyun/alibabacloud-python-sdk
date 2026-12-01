# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class OpenServiceRequest(DaraModel):
    def __init__(
        self,
        open_benefits: bool = None,
    ):
        # Required. The JSON boolean value with no default value. If set to false, the API only validates the interface, authentication, identity, and request parameters, and returns TEST_OK upon success without actual activation. If set to true, the API initiates service activation. If OPENING is returned, the activation is still being processed. Repeatedly sending true still triggers the activation operation and is not a read-only status query. String values such as true or false are invalid.
        # 
        # This parameter is required.
        self.open_benefits = open_benefits

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.open_benefits is not None:
            result['openBenefits'] = self.open_benefits

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('openBenefits') is not None:
            self.open_benefits = m.get('openBenefits')

        return self

