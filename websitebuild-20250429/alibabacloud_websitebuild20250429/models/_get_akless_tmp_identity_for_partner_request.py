# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetAklessTmpIdentityForPartnerRequest(DaraModel):
    def __init__(
        self,
        app_code: str = None,
        role_code: str = None,
    ):
        # The source system code, which can be omitted. This field is reserved for future extensions. Currently, the credential retrieval role is selected based on RoleCode.
        self.app_code = app_code
        # The zero-trust role code, which is case-sensitive. The default code ai-website-clouddream-oem corresponds to the OEM role, and ai-website-clouddream-oem-provider corresponds to the OEM service provider role. Specify one code per request.
        # 
        # This parameter is required.
        self.role_code = role_code

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.app_code is not None:
            result['AppCode'] = self.app_code

        if self.role_code is not None:
            result['RoleCode'] = self.role_code

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AppCode') is not None:
            self.app_code = m.get('AppCode')

        if m.get('RoleCode') is not None:
            self.role_code = m.get('RoleCode')

        return self

