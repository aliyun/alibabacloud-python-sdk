# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeSiteResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        message: str = None,
        name: str = None,
        region_id: str = None,
        request_id: str = None,
        site_id: str = None,
        success: bool = None,
        type: str = None,
        user_security_group_id: str = None,
        vpc_id: str = None,
        zone_id: str = None,
    ):
        # The return code.
        self.code = code
        # The error message.
        self.message = message
        # The site name.
        self.name = name
        # The region ID of the site.
        self.region_id = region_id
        # The request ID.
        self.request_id = request_id
        # The site ID.
        self.site_id = site_id
        # Indicates whether the request is successful.
        self.success = success
        # The site type.
        self.type = type
        # The user security group ID.
        self.user_security_group_id = user_security_group_id
        # The VPC ID.
        self.vpc_id = vpc_id
        # The zone ID.
        self.zone_id = zone_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        if self.message is not None:
            result['Message'] = self.message

        if self.name is not None:
            result['Name'] = self.name

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.site_id is not None:
            result['SiteId'] = self.site_id

        if self.success is not None:
            result['Success'] = self.success

        if self.type is not None:
            result['Type'] = self.type

        if self.user_security_group_id is not None:
            result['UserSecurityGroupId'] = self.user_security_group_id

        if self.vpc_id is not None:
            result['VpcId'] = self.vpc_id

        if self.zone_id is not None:
            result['ZoneId'] = self.zone_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('SiteId') is not None:
            self.site_id = m.get('SiteId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        if m.get('UserSecurityGroupId') is not None:
            self.user_security_group_id = m.get('UserSecurityGroupId')

        if m.get('VpcId') is not None:
            self.vpc_id = m.get('VpcId')

        if m.get('ZoneId') is not None:
            self.zone_id = m.get('ZoneId')

        return self

