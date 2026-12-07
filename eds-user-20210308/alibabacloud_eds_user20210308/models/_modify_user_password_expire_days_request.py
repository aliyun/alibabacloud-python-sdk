# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class ModifyUserPasswordExpireDaysRequest(DaraModel):
    def __init__(
        self,
        business_channel: str = None,
        end_user_ids: List[str] = None,
        password_expire_days: int = None,
    ):
        # The channel.
        self.business_channel = business_channel
        # The list of usernames for which to set the password expiration period.
        # 
        # This parameter is required.
        self.end_user_ids = end_user_ids
        # The password expiration period for the user, in days.
        self.password_expire_days = password_expire_days

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.business_channel is not None:
            result['BusinessChannel'] = self.business_channel

        if self.end_user_ids is not None:
            result['EndUserIds'] = self.end_user_ids

        if self.password_expire_days is not None:
            result['PasswordExpireDays'] = self.password_expire_days

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BusinessChannel') is not None:
            self.business_channel = m.get('BusinessChannel')

        if m.get('EndUserIds') is not None:
            self.end_user_ids = m.get('EndUserIds')

        if m.get('PasswordExpireDays') is not None:
            self.password_expire_days = m.get('PasswordExpireDays')

        return self

