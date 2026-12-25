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
        # SOURCE_SOURCE_DIFFERENCE：来源之间不同；SOURCE_TARGET_DIFFERENCE：来源与 OBS 不同；SAME_SOURCE_DIFFERENCE：同源候选不同。
        self.conflict_kind = conflict_kind
        # 检测时保存的差异字段名或路径；新检测保留动态键原文，不脱敏。
        self.difference_fields = difference_fields
        # 对应 Candidates 数组中的 CandidateRef。
        self.left_candidate_ref = left_candidate_ref
        # 保存的比较对不透明标识，可作为详情请求 Pair；仅在本结果版本和 ObjectKey 内有效。
        self.pair = pair
        # 对应 Candidates 数组中的 CandidateRef。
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

