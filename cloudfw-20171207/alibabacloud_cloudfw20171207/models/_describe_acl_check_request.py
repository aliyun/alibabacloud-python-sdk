# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeAclCheckRequest(DaraModel):
    def __init__(
        self,
        lang: str = None,
        page_no: int = None,
        page_size: int = None,
        process_status: str = None,
        task_id: str = None,
    ):
        # The language type for receiving messages.
        self.lang = lang
        # The page number.
        # 
        # This parameter is required.
        self.page_no = page_no
        # The number of entries per page.
        # 
        # This parameter is required.
        self.page_size = page_size
        # The processing status. Valid values:
        # 
        # - Pending: Unprocessed.
        # - Success: Processed successfully.
        # - Processing: In progress.
        # - Ignored: Ignored.
        # - Failed: Processing failed.
        # - PendingOrFailed: Unprocessed or processing failed.
        self.process_status = process_status
        # The task ID.
        # 
        # This parameter is required.
        self.task_id = task_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.lang is not None:
            result['Lang'] = self.lang

        if self.page_no is not None:
            result['PageNo'] = self.page_no

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.process_status is not None:
            result['ProcessStatus'] = self.process_status

        if self.task_id is not None:
            result['TaskId'] = self.task_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('PageNo') is not None:
            self.page_no = m.get('PageNo')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('ProcessStatus') is not None:
            self.process_status = m.get('ProcessStatus')

        if m.get('TaskId') is not None:
            self.task_id = m.get('TaskId')

        return self

