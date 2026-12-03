# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class QueryGateVerifyStatisticPublicRequest(DaraModel):
    def __init__(
        self,
        authentication_type: int = None,
        end_date: str = None,
        os_type: str = None,
        owner_id: int = None,
        resource_owner_account: str = None,
        scene_code: str = None,
        start_date: str = None,
    ):
        # The authentication method. Valid values:
        # 
        # - **1**: One-click logon.
        # 
        # - **2**: Local phone number verification (including H5 local phone number verification).
        # 
        # - **3**: SMS authentication.
        # 
        # - **4**: Liveness detection.
        # 
        # This parameter is required.
        self.authentication_type = authentication_type
        # The end date. The format is YYYYMMDD, such as 20220106.
        # 
        # This parameter is required.
        self.end_date = end_date
        # The operating system type. Valid values:
        # 
        # - **Android**
        # 
        # - **iOS**
        self.os_type = os_type
        self.owner_id = owner_id
        self.resource_owner_account = resource_owner_account
        # The solution code.
        self.scene_code = scene_code
        # The start date. The format is YYYYMMDD, such as 20220101.
        # 
        # This parameter is required.
        self.start_date = start_date

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.authentication_type is not None:
            result['AuthenticationType'] = self.authentication_type

        if self.end_date is not None:
            result['EndDate'] = self.end_date

        if self.os_type is not None:
            result['OsType'] = self.os_type

        if self.owner_id is not None:
            result['OwnerId'] = self.owner_id

        if self.resource_owner_account is not None:
            result['ResourceOwnerAccount'] = self.resource_owner_account

        if self.scene_code is not None:
            result['SceneCode'] = self.scene_code

        if self.start_date is not None:
            result['StartDate'] = self.start_date

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AuthenticationType') is not None:
            self.authentication_type = m.get('AuthenticationType')

        if m.get('EndDate') is not None:
            self.end_date = m.get('EndDate')

        if m.get('OsType') is not None:
            self.os_type = m.get('OsType')

        if m.get('OwnerId') is not None:
            self.owner_id = m.get('OwnerId')

        if m.get('ResourceOwnerAccount') is not None:
            self.resource_owner_account = m.get('ResourceOwnerAccount')

        if m.get('SceneCode') is not None:
            self.scene_code = m.get('SceneCode')

        if m.get('StartDate') is not None:
            self.start_date = m.get('StartDate')

        return self

