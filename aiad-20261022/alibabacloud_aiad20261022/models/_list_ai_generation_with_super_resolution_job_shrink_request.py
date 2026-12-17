# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListAiGenerationWithSuperResolutionJobShrinkRequest(DaraModel):
    def __init__(
        self,
        end_time: str = None,
        page_number: int = None,
        page_size: int = None,
        start_time: str = None,
        statuses_shrink: str = None,
        team_id: str = None,
        yike_lang: str = None,
    ):
        # The upper limit of the creation time, inclusive. Specify the time in the ISO 8601 standard with a time zone. The value cannot be earlier than StartTime.
        # 
        # Use the UTC time format: yyyy-MM-ddTHH:mmZ
        self.end_time = end_time
        # The page number. Pages start from 1. Default value: 1. The pagination offset, which is calculated by using the formula (PageNumber - 1) × PageSize, cannot exceed 2147483647.
        self.page_number = page_number
        # The number of tasks to return on each page. Valid values: 1 to 100. Default value: 20.
        self.page_size = page_size
        # The lower limit of the creation time, inclusive. Specify the time in the ISO 8601 standard with a time zone.
        # 
        # Use the UTC time format: yyyy-MM-ddTHH:mmZ
        self.start_time = start_time
        # Filters tasks by status. You can specify up to four statuses. If you omit this parameter or pass an empty array, tasks of all statuses are queried.
        self.statuses_shrink = statuses_shrink
        # The ID of the team that defines the query scope. Only teams under the current account are supported. If you omit this parameter, the default team is used.
        self.team_id = team_id
        # The language for error messages when a request fails. Valid values: zh-CN (Simplified Chinese) and en-US (English). Default value: zh-CN. The ErrorMessage for a failed task is always in English.
        self.yike_lang = yike_lang

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.end_time is not None:
            result['EndTime'] = self.end_time

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.start_time is not None:
            result['StartTime'] = self.start_time

        if self.statuses_shrink is not None:
            result['Statuses'] = self.statuses_shrink

        if self.team_id is not None:
            result['TeamId'] = self.team_id

        if self.yike_lang is not None:
            result['YikeLang'] = self.yike_lang

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EndTime') is not None:
            self.end_time = m.get('EndTime')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        if m.get('Statuses') is not None:
            self.statuses_shrink = m.get('Statuses')

        if m.get('TeamId') is not None:
            self.team_id = m.get('TeamId')

        if m.get('YikeLang') is not None:
            self.yike_lang = m.get('YikeLang')

        return self

