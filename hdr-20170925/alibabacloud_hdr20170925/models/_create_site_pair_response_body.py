# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateSitePairResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        message: str = None,
        primary_site_id: str = None,
        request_id: str = None,
        secondary_site_id: str = None,
        site_pair_id: str = None,
        success: bool = None,
    ):
        # The return code.
        self.code = code
        # The error message.
        self.message = message
        # The ID of the primary site.
        self.primary_site_id = primary_site_id
        # The request ID.
        self.request_id = request_id
        # The ID of the secondary site.
        self.secondary_site_id = secondary_site_id
        # The site pair ID.
        self.site_pair_id = site_pair_id
        # Indicates whether the request is successful.
        self.success = success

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

        if self.primary_site_id is not None:
            result['PrimarySiteId'] = self.primary_site_id

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.secondary_site_id is not None:
            result['SecondarySiteId'] = self.secondary_site_id

        if self.site_pair_id is not None:
            result['SitePairId'] = self.site_pair_id

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('PrimarySiteId') is not None:
            self.primary_site_id = m.get('PrimarySiteId')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('SecondarySiteId') is not None:
            self.secondary_site_id = m.get('SecondarySiteId')

        if m.get('SitePairId') is not None:
            self.site_pair_id = m.get('SitePairId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

