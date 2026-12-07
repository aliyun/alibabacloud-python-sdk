# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_ecd20200930 import models as main_models
from darabonba.model import DaraModel

class DescribeUnusualDesktopUserResponseBody(DaraModel):
    def __init__(
        self,
        next_token: str = None,
        request_id: str = None,
        total_count: int = None,
        unusual_desktop_users: List[main_models.DescribeUnusualDesktopUserResponseBodyUnusualDesktopUsers] = None,
    ):
        # The token used to start the next query. If this parameter is empty, no more results are available.
        self.next_token = next_token
        # The request ID.
        self.request_id = request_id
        # The total number of query results.
        self.total_count = total_count
        # The list of resources associated with unavailable AD domain accounts, including the resource ID, name, workspace information, and the names of the unavailable AD domain accounts.
        self.unusual_desktop_users = unusual_desktop_users

    def validate(self):
        if self.unusual_desktop_users:
            for v1 in self.unusual_desktop_users:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        result['UnusualDesktopUsers'] = []
        if self.unusual_desktop_users is not None:
            for k1 in self.unusual_desktop_users:
                result['UnusualDesktopUsers'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        self.unusual_desktop_users = []
        if m.get('UnusualDesktopUsers') is not None:
            for k1 in m.get('UnusualDesktopUsers'):
                temp_model = main_models.DescribeUnusualDesktopUserResponseBodyUnusualDesktopUsers()
                self.unusual_desktop_users.append(temp_model.from_map(k1))

        return self

class DescribeUnusualDesktopUserResponseBodyUnusualDesktopUsers(DaraModel):
    def __init__(
        self,
        office_site_id: str = None,
        office_site_name: str = None,
        resource_id: str = None,
        resource_name: str = None,
        resource_type: str = None,
        unusual_user: str = None,
    ):
        # The workspace ID.
        self.office_site_id = office_site_id
        # The workspace name.
        self.office_site_name = office_site_name
        # The resource ID, which is the cloud desktop ID or cloud desktop pool ID.
        self.resource_id = resource_id
        # The resource name, which is the cloud desktop name or cloud desktop pool name.
        self.resource_name = resource_name
        # The resource type. A value of desktop indicates a cloud desktop, and a value of desktopGroup indicates a cloud desktop pool.
        self.resource_type = resource_type
        # The name of the unavailable AD domain account.
        self.unusual_user = unusual_user

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.office_site_id is not None:
            result['OfficeSiteId'] = self.office_site_id

        if self.office_site_name is not None:
            result['OfficeSiteName'] = self.office_site_name

        if self.resource_id is not None:
            result['ResourceId'] = self.resource_id

        if self.resource_name is not None:
            result['ResourceName'] = self.resource_name

        if self.resource_type is not None:
            result['ResourceType'] = self.resource_type

        if self.unusual_user is not None:
            result['UnusualUser'] = self.unusual_user

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('OfficeSiteId') is not None:
            self.office_site_id = m.get('OfficeSiteId')

        if m.get('OfficeSiteName') is not None:
            self.office_site_name = m.get('OfficeSiteName')

        if m.get('ResourceId') is not None:
            self.resource_id = m.get('ResourceId')

        if m.get('ResourceName') is not None:
            self.resource_name = m.get('ResourceName')

        if m.get('ResourceType') is not None:
            self.resource_type = m.get('ResourceType')

        if m.get('UnusualUser') is not None:
            self.unusual_user = m.get('UnusualUser')

        return self

