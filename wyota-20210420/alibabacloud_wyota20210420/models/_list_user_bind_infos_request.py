# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class ListUserBindInfosRequest(DaraModel):
    def __init__(
        self,
        ad_domain: str = None,
        client_type: int = None,
        directory_id: str = None,
        end_user_ids: List[str] = None,
        main_biz_type: str = None,
        user_type: str = None,
    ):
        # The Active Directory (AD) domain.
        self.ad_domain = ad_domain
        # The client type. Valid values:
        # - 1: Zero client.
        # - 2: Software client.
        self.client_type = client_type
        # directoryId
        self.directory_id = directory_id
        # The list of user logon identifiers.
        self.end_user_ids = end_user_ids
        # The main business type.
        self.main_biz_type = main_biz_type
        # The user type. Valid values: SIMPLE and AD.
        self.user_type = user_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.ad_domain is not None:
            result['AdDomain'] = self.ad_domain

        if self.client_type is not None:
            result['ClientType'] = self.client_type

        if self.directory_id is not None:
            result['DirectoryId'] = self.directory_id

        if self.end_user_ids is not None:
            result['EndUserIds'] = self.end_user_ids

        if self.main_biz_type is not None:
            result['MainBizType'] = self.main_biz_type

        if self.user_type is not None:
            result['UserType'] = self.user_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AdDomain') is not None:
            self.ad_domain = m.get('AdDomain')

        if m.get('ClientType') is not None:
            self.client_type = m.get('ClientType')

        if m.get('DirectoryId') is not None:
            self.directory_id = m.get('DirectoryId')

        if m.get('EndUserIds') is not None:
            self.end_user_ids = m.get('EndUserIds')

        if m.get('MainBizType') is not None:
            self.main_biz_type = m.get('MainBizType')

        if m.get('UserType') is not None:
            self.user_type = m.get('UserType')

        return self

