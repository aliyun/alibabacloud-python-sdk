# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class OpenServiceRequest(DaraModel):
    def __init__(
        self,
        open_benefits: bool = None,
        tenant_name: str = None,
    ):
        # Specifies whether to actually activate the service. This is a required JSON Boolean value with no default value. `false` only verifies the interface, authentication, identity, and request parameters, and returns `TEST_OK` upon success without actual activation. `true` initiates service activation; if `OPENING` is returned, it is still being processed. Repeatedly sending `true` is still an activation operation, not a read-only status query. The strings `"true"` and `"false"` are invalid.
        # 
        # This parameter is required.
        self.open_benefits = open_benefits
        # The tenant name displayed in the management console during the initial self-service activation.
        self.tenant_name = tenant_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.open_benefits is not None:
            result['openBenefits'] = self.open_benefits

        if self.tenant_name is not None:
            result['tenantName'] = self.tenant_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('openBenefits') is not None:
            self.open_benefits = m.get('openBenefits')

        if m.get('tenantName') is not None:
            self.tenant_name = m.get('tenantName')

        return self

