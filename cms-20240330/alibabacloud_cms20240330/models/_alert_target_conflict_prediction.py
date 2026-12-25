# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class AlertTargetConflictPrediction(DaraModel):
    def __init__(
        self,
        action: str = None,
        reason: str = None,
        selected_candidate_ref: str = None,
        selected_source: str = None,
        state: str = None,
    ):
        # CREATE_OBS、UPDATE_OBS、KEEP_OBS 或 REQUIRES_REVIEW；仅在预判可用时返回。
        self.action = action
        # 例如 TARGET_ABSENT、CONTENT_EQUAL、SOURCE_NEWER、TYPE_IMMUTABLE、SAME_SOURCE_TIME_AMBIGUOUS；是安全规则码。
        self.reason = reason
        # 选定候选的安全引用，未能选定时为空。
        self.selected_candidate_ref = selected_candidate_ref
        # 仅算法确实可选定完整来源时返回，优先级 CMS 高于 ARMS；未决时不以低优先来源兜底。
        self.selected_source = selected_source
        # AVAILABLE：可预判；UNAVAILABLE：同源内容或时间等未决，不任选候选；NOT_ENABLED：能力未启用。
        self.state = state

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.action is not None:
            result['action'] = self.action

        if self.reason is not None:
            result['reason'] = self.reason

        if self.selected_candidate_ref is not None:
            result['selectedCandidateRef'] = self.selected_candidate_ref

        if self.selected_source is not None:
            result['selectedSource'] = self.selected_source

        if self.state is not None:
            result['state'] = self.state

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('action') is not None:
            self.action = m.get('action')

        if m.get('reason') is not None:
            self.reason = m.get('reason')

        if m.get('selectedCandidateRef') is not None:
            self.selected_candidate_ref = m.get('selectedCandidateRef')

        if m.get('selectedSource') is not None:
            self.selected_source = m.get('selectedSource')

        if m.get('state') is not None:
            self.state = m.get('state')

        return self

