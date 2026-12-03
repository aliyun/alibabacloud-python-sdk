# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeSitePairResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        created_time: int = None,
        message: str = None,
        primary_site_id: str = None,
        primary_site_name: str = None,
        request_id: str = None,
        secondary_site_id: str = None,
        secondary_site_name: str = None,
        site_pair_id: str = None,
        site_pair_type: str = None,
        success: bool = None,
        version: str = None,
    ):
        # The status code.
        self.code = code
        # The creation time.
        self.created_time = created_time
        # The error message.
        self.message = message
        # The primary site ID.
        self.primary_site_id = primary_site_id
        # The primary site name.
        self.primary_site_name = primary_site_name
        # The request ID.
        self.request_id = request_id
        # The secondary site ID.
        self.secondary_site_id = secondary_site_id
        # The secondary site name.
        self.secondary_site_name = secondary_site_name
        # The site pair ID.
        self.site_pair_id = site_pair_id
        # The site pair type.
        self.site_pair_type = site_pair_type
        # Indicates whether the request is successful.
        self.success = success
        # The version number.
        self.version = version

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        if self.created_time is not None:
            result['CreatedTime'] = self.created_time

        if self.message is not None:
            result['Message'] = self.message

        if self.primary_site_id is not None:
            result['PrimarySiteId'] = self.primary_site_id

        if self.primary_site_name is not None:
            result['PrimarySiteName'] = self.primary_site_name

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.secondary_site_id is not None:
            result['SecondarySiteId'] = self.secondary_site_id

        if self.secondary_site_name is not None:
            result['SecondarySiteName'] = self.secondary_site_name

        if self.site_pair_id is not None:
            result['SitePairId'] = self.site_pair_id

        if self.site_pair_type is not None:
            result['SitePairType'] = self.site_pair_type

        if self.success is not None:
            result['Success'] = self.success

        if self.version is not None:
            result['Version'] = self.version

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('CreatedTime') is not None:
            self.created_time = m.get('CreatedTime')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('PrimarySiteId') is not None:
            self.primary_site_id = m.get('PrimarySiteId')

        if m.get('PrimarySiteName') is not None:
            self.primary_site_name = m.get('PrimarySiteName')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('SecondarySiteId') is not None:
            self.secondary_site_id = m.get('SecondarySiteId')

        if m.get('SecondarySiteName') is not None:
            self.secondary_site_name = m.get('SecondarySiteName')

        if m.get('SitePairId') is not None:
            self.site_pair_id = m.get('SitePairId')

        if m.get('SitePairType') is not None:
            self.site_pair_type = m.get('SitePairType')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        if m.get('Version') is not None:
            self.version = m.get('Version')

        return self

