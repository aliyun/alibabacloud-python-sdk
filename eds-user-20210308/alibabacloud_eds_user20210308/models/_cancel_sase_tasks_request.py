# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class CancelSaseTasksRequest(DaraModel):
    def __init__(
        self,
        business_channel: str = None,
        task_ids: List[str] = None,
    ):
        # The business channel.
        self.business_channel = business_channel
        # The IDs of the SASE tasks to cancel.
        self.task_ids = task_ids

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.business_channel is not None:
            result['BusinessChannel'] = self.business_channel

        if self.task_ids is not None:
            result['TaskIds'] = self.task_ids

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BusinessChannel') is not None:
            self.business_channel = m.get('BusinessChannel')

        if m.get('TaskIds') is not None:
            self.task_ids = m.get('TaskIds')

        return self

