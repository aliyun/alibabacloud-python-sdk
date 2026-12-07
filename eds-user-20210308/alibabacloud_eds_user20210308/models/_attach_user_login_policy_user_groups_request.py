# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class AttachUserLoginPolicyUserGroupsRequest(DaraModel):
    def __init__(
        self,
        business_channel: str = None,
        policy_id: str = None,
        user_group_ids: List[str] = None,
    ):
        # The channel.
        self.business_channel = business_channel
        # The ID of the logon policy to which you want to associate the user groups.
        self.policy_id = policy_id
        # The list of user group IDs to associate.
        self.user_group_ids = user_group_ids

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.business_channel is not None:
            result['BusinessChannel'] = self.business_channel

        if self.policy_id is not None:
            result['PolicyId'] = self.policy_id

        if self.user_group_ids is not None:
            result['UserGroupIds'] = self.user_group_ids

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BusinessChannel') is not None:
            self.business_channel = m.get('BusinessChannel')

        if m.get('PolicyId') is not None:
            self.policy_id = m.get('PolicyId')

        if m.get('UserGroupIds') is not None:
            self.user_group_ids = m.get('UserGroupIds')

        return self

