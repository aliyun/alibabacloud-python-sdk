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
        # 审批方填写的审批意见或拒绝原因，最长 1024 个字符。
        self.comment = comment
        # 提交该审批记录的时间，Unix 毫秒时间戳。
        self.created_at = created_at
        # 参与方给出的审批决定，取值：APPROVE（同意）、REJECT（拒绝）。
        self.decision = decision
        # 提交该审批记录的参与方别名。
        self.reviewer_alias = reviewer_alias
        # 该审批记录对应的分析修订版本号。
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

