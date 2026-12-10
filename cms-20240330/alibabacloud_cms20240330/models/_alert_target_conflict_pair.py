# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class AlertTargetConflictPair(DaraModel):
    def __init__(
        self,
        conflict_kind: str = None,
        difference_fields: List[str] = None,
        left_candidate_ref: str = None,
        pair: str = None,
        right_candidate_ref: str = None,
    ):
        # The conflict category. SOURCE_SOURCE_DIFFERENCE indicates differences between sources. SOURCE_TARGET_DIFFERENCE indicates differences between the source and OBS. SAME_SOURCE_DIFFERENCE indicates differences between candidates from the same source.
        self.conflict_kind = conflict_kind
        # The names or paths of the difference fields saved during detection. New detections retain the original text of dynamic keys without masking.
        self.difference_fields = difference_fields
        # The CandidateRef in the Candidates array.
        self.left_candidate_ref = left_candidate_ref
        # The opaque identifier of the saved comparison pair, which can be used as the Pair parameter in detail requests. It is valid only within the current result version and ObjectKey.
        self.pair = pair
        # The CandidateRef in the Candidates array.
        self.right_candidate_ref = right_candidate_ref

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.conflict_kind is not None:
            result['conflictKind'] = self.conflict_kind

        if self.difference_fields is not None:
            result['differenceFields'] = self.difference_fields

        if self.left_candidate_ref is not None:
            result['leftCandidateRef'] = self.left_candidate_ref

        if self.pair is not None:
            result['pair'] = self.pair

        if self.right_candidate_ref is not None:
            result['rightCandidateRef'] = self.right_candidate_ref

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('conflictKind') is not None:
            self.conflict_kind = m.get('conflictKind')

        if m.get('differenceFields') is not None:
            self.difference_fields = m.get('differenceFields')

        if m.get('leftCandidateRef') is not None:
            self.left_candidate_ref = m.get('leftCandidateRef')

        if m.get('pair') is not None:
            self.pair = m.get('pair')

        if m.get('rightCandidateRef') is not None:
            self.right_candidate_ref = m.get('rightCandidateRef')

        return self

