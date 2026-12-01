# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateKBSyncLinkResponseBody(DaraModel):
    def __init__(
        self,
        link_id: str = None,
        request_id: str = None,
        selection_mode: str = None,
        selection_rules: str = None,
        sync_schedule: str = None,
        task_id: int = None,
    ):
        # The ID of the synchronization link.
        self.link_id = link_id
        # The request ID.
        self.request_id = request_id
        # Returns the current configuration, which does not mean that the synchronization is completed. This parameter may not be returned if it is not set.
        self.selection_mode = selection_mode
        # Returns the current configuration, which does not mean that the synchronization is completed. This parameter may not be returned if it is not set.
        self.selection_rules = selection_rules
        # The schedule time of the synchronization task.
        self.sync_schedule = sync_schedule
        # The ID of the asynchronous configuration task.
        self.task_id = task_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.link_id is not None:
            result['LinkId'] = self.link_id

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.selection_mode is not None:
            result['SelectionMode'] = self.selection_mode

        if self.selection_rules is not None:
            result['SelectionRules'] = self.selection_rules

        if self.sync_schedule is not None:
            result['SyncSchedule'] = self.sync_schedule

        if self.task_id is not None:
            result['TaskId'] = self.task_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('LinkId') is not None:
            self.link_id = m.get('LinkId')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('SelectionMode') is not None:
            self.selection_mode = m.get('SelectionMode')

        if m.get('SelectionRules') is not None:
            self.selection_rules = m.get('SelectionRules')

        if m.get('SyncSchedule') is not None:
            self.sync_schedule = m.get('SyncSchedule')

        if m.get('TaskId') is not None:
            self.task_id = m.get('TaskId')

        return self

