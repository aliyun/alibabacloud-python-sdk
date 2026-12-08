# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeEnumItemsRequest(DaraModel):
    def __init__(
        self,
        enum_type: str = None,
        lang: str = None,
    ):
        # The type of the enumeration value. Valid values:
        # - **process**: the enumeration for handling scenarios.
        # 
        # This parameter is required.
        self.enum_type = enum_type
        # The language of the request and response messages. Valid values:
        # - **zh_cn**: Simplified Chinese. This is the default value.
        # - **en_us**: English (US).
        self.lang = lang

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.enum_type is not None:
            result['EnumType'] = self.enum_type

        if self.lang is not None:
            result['Lang'] = self.lang

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EnumType') is not None:
            self.enum_type = m.get('EnumType')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        return self

