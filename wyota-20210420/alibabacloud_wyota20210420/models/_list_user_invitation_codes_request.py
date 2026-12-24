# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListUserInvitationCodesRequest(DaraModel):
    def __init__(
        self,
        ad_domain: str = None,
        end_user_id: str = None,
        invitation_code: str = None,
        page_number: int = None,
        page_size: int = None,
        search_keyword: str = None,
        status: str = None,
        terminal_group_id: str = None,
        user_name: str = None,
        user_type: str = None,
    ):
        # Filters by enterprise AD domain name (applicable only to AD accounts). If this parameter is not specified, no filtering is performed.
        self.ad_domain = ad_domain
        # The user logon name. Queries all matching records of the user by exact match of the logon name.
        self.end_user_id = end_user_id
        # The user-specific eight-digit management invitation code. Exact match is performed as a string, and leading zeros are retained.
        self.invitation_code = invitation_code
        # The page number. Pages start from 1. Default value: 1.
        self.page_number = page_number
        # The number of entries to return on each page. Valid values: 1 to 100. Default value: 20.
        self.page_size = page_size
        # Specifies the keyword for exact matching of the invitation code or the user logon name EndUserId. Leading and trailing whitespaces are removed.
        self.search_keyword = search_keyword
        # Filters by usage status. ACTIVE indicates that the binding is not completed, and USED indicates that the binding is completed. To determine whether the code has expired, read Expired.
        self.status = status
        # Filters by the ID of the terminal group to which the invitation code belongs.
        self.terminal_group_id = terminal_group_id
        # The display name used to search for the user. If no matching user is found, an empty list is returned.
        self.user_name = user_name
        # Filters by account type. Valid values: SIMPLE (convenience account) and AD (enterprise AD domain account). If this parameter is not specified, no filtering is performed.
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

        if self.end_user_id is not None:
            result['EndUserId'] = self.end_user_id

        if self.invitation_code is not None:
            result['InvitationCode'] = self.invitation_code

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.search_keyword is not None:
            result['SearchKeyword'] = self.search_keyword

        if self.status is not None:
            result['Status'] = self.status

        if self.terminal_group_id is not None:
            result['TerminalGroupId'] = self.terminal_group_id

        if self.user_name is not None:
            result['UserName'] = self.user_name

        if self.user_type is not None:
            result['UserType'] = self.user_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AdDomain') is not None:
            self.ad_domain = m.get('AdDomain')

        if m.get('EndUserId') is not None:
            self.end_user_id = m.get('EndUserId')

        if m.get('InvitationCode') is not None:
            self.invitation_code = m.get('InvitationCode')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('SearchKeyword') is not None:
            self.search_keyword = m.get('SearchKeyword')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('TerminalGroupId') is not None:
            self.terminal_group_id = m.get('TerminalGroupId')

        if m.get('UserName') is not None:
            self.user_name = m.get('UserName')

        if m.get('UserType') is not None:
            self.user_type = m.get('UserType')

        return self

