# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class AlertTargetConflictSummary(DaraModel):
    def __init__(
        self,
        candidates: List[main_models.AlertTargetConflictCandidate] = None,
        conflict_kinds: List[str] = None,
        conflict_sources: List[str] = None,
        difference_fields: List[str] = None,
        object_key: str = None,
        object_type: str = None,
        observed_at: str = None,
        prediction: main_models.AlertTargetConflictPrediction = None,
    ):
        # The complete candidate array saved during detection. Business identifiers and names from new detections are returned as-is without masking. Multiple items from the same source are allowed, and source-to-single-value mapping overrides are not used.
        self.candidates = candidates
        # The non-mutually exclusive tags, including inter-source, source-to-target, and same-source candidate differences.
        self.conflict_kinds = conflict_kinds
        # The CMS, ARMS, and OBS source tags involved in the conflict.
        self.conflict_sources = conflict_sources
        # The difference field names or paths saved during detection. The original text of dynamic keys from new detections is retained without masking.
        self.difference_fields = difference_fields
        # The stable and opaque target identity key, which is not a raw identifier, content hash, or authorization credential.
        self.object_key = object_key
        # The object type, such as CONTACT, CONTACT_GROUP, ALERT_ROBOT, or WEBHOOK. Schedules are not included.
        self.object_type = object_type
        # The observation time in ISO 8601 format with time zone, indicating the last complete evaluation time for this identity.
        self.observed_at = observed_at
        # The prediction saved along with the detection. When disabled, the state is NOT_ENABLED.
        self.prediction = prediction

    def validate(self):
        if self.candidates:
            for v1 in self.candidates:
                 if v1:
                    v1.validate()
        if self.prediction:
            self.prediction.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['candidates'] = []
        if self.candidates is not None:
            for k1 in self.candidates:
                result['candidates'].append(k1.to_map() if k1 else None)

        if self.conflict_kinds is not None:
            result['conflictKinds'] = self.conflict_kinds

        if self.conflict_sources is not None:
            result['conflictSources'] = self.conflict_sources

        if self.difference_fields is not None:
            result['differenceFields'] = self.difference_fields

        if self.object_key is not None:
            result['objectKey'] = self.object_key

        if self.object_type is not None:
            result['objectType'] = self.object_type

        if self.observed_at is not None:
            result['observedAt'] = self.observed_at

        if self.prediction is not None:
            result['prediction'] = self.prediction.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.candidates = []
        if m.get('candidates') is not None:
            for k1 in m.get('candidates'):
                temp_model = main_models.AlertTargetConflictCandidate()
                self.candidates.append(temp_model.from_map(k1))

        if m.get('conflictKinds') is not None:
            self.conflict_kinds = m.get('conflictKinds')

        if m.get('conflictSources') is not None:
            self.conflict_sources = m.get('conflictSources')

        if m.get('differenceFields') is not None:
            self.difference_fields = m.get('differenceFields')

        if m.get('objectKey') is not None:
            self.object_key = m.get('objectKey')

        if m.get('objectType') is not None:
            self.object_type = m.get('objectType')

        if m.get('observedAt') is not None:
            self.observed_at = m.get('observedAt')

        if m.get('prediction') is not None:
            temp_model = main_models.AlertTargetConflictPrediction()
            self.prediction = temp_model.from_map(m.get('prediction'))

        return self

