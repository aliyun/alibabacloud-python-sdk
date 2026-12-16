# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SetUserCreditLimitRequest(DaraModel):
    def __init__(
        self,
        credit_limit: float = None,
        user_group_ids: str = None,
        user_ids: str = None,
    ):
        # The individual credit limit. Valid values:
        # - Not specified: No limit is set for the individual.
        # - 0: The account is locked.
        # - Greater than 0: A specific limit that does not exceed the total quota of the organization. Negative values are invalid.
        self.credit_limit = credit_limit
        # The list of target user group IDs, separated by commas. Members of child user groups are recursively included.
        self.user_group_ids = user_group_ids
        # The list of target user IDs, separated by commas. You must specify at least one of UserIds and UserGroupIds. If both are specified, the union of the two is used.
        self.user_ids = user_ids

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.credit_limit is not None:
            result['CreditLimit'] = self.credit_limit

        if self.user_group_ids is not None:
            result['UserGroupIds'] = self.user_group_ids

        if self.user_ids is not None:
            result['UserIds'] = self.user_ids

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CreditLimit') is not None:
            self.credit_limit = m.get('CreditLimit')

        if m.get('UserGroupIds') is not None:
            self.user_group_ids = m.get('UserGroupIds')

        if m.get('UserIds') is not None:
            self.user_ids = m.get('UserIds')

        return self

