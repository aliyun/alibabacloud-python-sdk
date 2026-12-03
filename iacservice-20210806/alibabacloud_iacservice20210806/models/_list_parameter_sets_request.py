# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListParameterSetsRequest(DaraModel):
    def __init__(
        self,
        keyword: str = None,
        kms_key_id: str = None,
        page_number: int = None,
        page_size: int = None,
    ):
        # The keyword. The search is case-insensitive and performs an exact match.
        self.keyword = keyword
        # The key ID.
        self.kms_key_id = kms_key_id
        # The page number. Default value: 1.
        self.page_number = page_number
        # The number of entries to return on each page. Default value: 20. Minimum value: 1. Maximum value: 200.
        self.page_size = page_size

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.keyword is not None:
            result['keyword'] = self.keyword

        if self.kms_key_id is not None:
            result['kmsKeyId'] = self.kms_key_id

        if self.page_number is not None:
            result['pageNumber'] = self.page_number

        if self.page_size is not None:
            result['pageSize'] = self.page_size

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('keyword') is not None:
            self.keyword = m.get('keyword')

        if m.get('kmsKeyId') is not None:
            self.kms_key_id = m.get('kmsKeyId')

        if m.get('pageNumber') is not None:
            self.page_number = m.get('pageNumber')

        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')

        return self

