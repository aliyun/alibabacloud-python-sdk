# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CloseFeedbackIssueRequest(DaraModel):
    def __init__(
        self,
        close_reason: str = None,
        issue_id: int = None,
    ):
        # The reason for closing the feedback issue.
        self.close_reason = close_reason
        # The ID of the feedback issue to be closed.
        self.issue_id = issue_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.close_reason is not None:
            result['CloseReason'] = self.close_reason

        if self.issue_id is not None:
            result['IssueId'] = self.issue_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CloseReason') is not None:
            self.close_reason = m.get('CloseReason')

        if m.get('IssueId') is not None:
            self.issue_id = m.get('IssueId')

        return self

