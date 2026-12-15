# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CleanRoomReview(DaraModel):
    def __init__(
        self,
        comment: str = None,
        created_at: int = None,
        decision: str = None,
        reviewer_alias: str = None,
        revision: int = None,
    ):
        # The approval comments or rejection reasons provided by the reviewer, up to 1,024 characters in length.
        self.comment = comment
        # The time when the approval record was submitted. The value is a UNIX timestamp in milliseconds.
        self.created_at = created_at
        # The approval decision made by the participant. Valid values: APPROVE (approved) and REJECT (rejected).
        self.decision = decision
        # The alias of the participant who submitted the approval record.
        self.reviewer_alias = reviewer_alias
        # The revision number of the analysis corresponding to this approval record.
        self.revision = revision

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.comment is not None:
            result['comment'] = self.comment

        if self.created_at is not None:
            result['createdAt'] = self.created_at

        if self.decision is not None:
            result['decision'] = self.decision

        if self.reviewer_alias is not None:
            result['reviewerAlias'] = self.reviewer_alias

        if self.revision is not None:
            result['revision'] = self.revision

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('comment') is not None:
            self.comment = m.get('comment')

        if m.get('createdAt') is not None:
            self.created_at = m.get('createdAt')

        if m.get('decision') is not None:
            self.decision = m.get('decision')

        if m.get('reviewerAlias') is not None:
            self.reviewer_alias = m.get('reviewerAlias')

        if m.get('revision') is not None:
            self.revision = m.get('revision')

        return self

