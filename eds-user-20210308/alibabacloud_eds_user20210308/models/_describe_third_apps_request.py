# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class DescribeThirdAppsRequest(DaraModel):
    def __init__(
        self,
        app_keys: List[str] = None,
        business_channel: str = None,
        name: str = None,
        page_number: int = None,
        page_size: int = None,
    ):
        # The list of identifiers used to filter third-party applications.
        self.app_keys = app_keys
        # The business channel.
        self.business_channel = business_channel
        # The name used to filter third-party applications.
        self.name = name
        # The page number to query.
        self.page_number = page_number
        # The number of records to return on each page.
        self.page_size = page_size

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.app_keys is not None:
            result['AppKeys'] = self.app_keys

        if self.business_channel is not None:
            result['BusinessChannel'] = self.business_channel

        if self.name is not None:
            result['Name'] = self.name

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AppKeys') is not None:
            self.app_keys = m.get('AppKeys')

        if m.get('BusinessChannel') is not None:
            self.business_channel = m.get('BusinessChannel')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        return self

