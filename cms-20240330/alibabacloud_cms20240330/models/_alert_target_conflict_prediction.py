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
        # The predicted action. Valid values: CREATE_OBS, UPDATE_OBS, KEEP_OBS, and REQUIRES_REVIEW. This parameter is returned only when the prediction is available.
        self.action = action
        # The predicted reason, such as TARGET_ABSENT, CONTENT_EQUAL, SOURCE_NEWER, TYPE_IMMUTABLE, or SAME_SOURCE_TIME_AMBIGUOUS. This is a security rule code.
        self.reason = reason
        # The security reference of the selected candidate. This parameter is empty when no candidate is selected.
        self.selected_candidate_ref = selected_candidate_ref
        # The selected source. This parameter is returned only when the algorithm can definitively select a complete source. The priority of CMS is higher than that of ARMS. A lower-priority source is not used as a fallback when the selection is unresolved.
        self.selected_source = selected_source
        # The prediction state. Valid values:
        # - AVAILABLE: Predictable.
        # - UNAVAILABLE: Unresolved due to identical source content or sequence order, and no candidate is selected.
        # - NOT_ENABLED: The capability is not enabled.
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

