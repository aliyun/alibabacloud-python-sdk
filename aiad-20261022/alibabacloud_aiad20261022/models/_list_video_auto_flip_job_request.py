# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListVideoAutoFlipJobRequest(DaraModel):
    def __init__(
        self,
        page_number: int = None,
        page_size: int = None,
        status: str = None,
        yike_lang: str = None,
    ):
        # The page number. Pages start from 1. Default value: 1. An explicit null value is invalid. The offset, which is calculated by using the formula (PageNumber - 1) × PageSize, cannot exceed 2147483647. Minimum value: 1.
        self.page_number = page_number
        # The number of entries per page. Default value: 20. An explicit null value is invalid. Valid values: 1 to 100.
        self.page_size = page_size
        # Filters tasks by status. Valid values: CREATED, EXECUTING, FINISHED, and FAILED. The value is case-insensitive, and leading and trailing spaces are ignored. If you do not specify this parameter or leave it empty, all tasks are queried. The value cannot contain control characters and can be up to 32 characters in length.
        self.status = status
        # The optional language for displaying error messages, such as zh-CN or en-US. This parameter only affects the displayed text and does not change the error code or task status.
        self.yike_lang = yike_lang

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.status is not None:
            result['Status'] = self.status

        if self.yike_lang is not None:
            result['YikeLang'] = self.yike_lang

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('YikeLang') is not None:
            self.yike_lang = m.get('YikeLang')

        return self

