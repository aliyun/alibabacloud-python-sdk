# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class AlertTargetConflictDetail(DaraModel):
    def __init__(
        self,
        candidates: List[main_models.AlertTargetConflictCandidate] = None,
        conflict_kinds: List[str] = None,
        conflict_sources: List[str] = None,
        difference_fields: List[str] = None,
        field_rows: List[main_models.AlertTargetConflictFieldRow] = None,
        object_key: str = None,
        object_type: str = None,
        observed_at: str = None,
        pairs: List[main_models.AlertTargetConflictPair] = None,
        prediction: main_models.AlertTargetConflictPrediction = None,
        view: str = None,
    ):
        # The candidates saved during detection. Business identifiers and names from new detections are returned as-is without masking, preserving multi-values and origins from the same source.
        self.candidates = candidates
        # The non-mutually exclusive labels for differences between sources, between source and target, and among candidates from the same source.
        self.conflict_kinds = conflict_kinds
        # The source labels for CMS, ARMS, and OBS involved in the conflict.
        self.conflict_sources = conflict_sources
        # The difference field names or paths saved during detection. The original text of dynamic keys in new detections is preserved without masking.
        self.difference_fields = difference_fields
        # The field rows for this details page. Field values and paths in new detections are not masked, preserving original values and types. The page size and cursor are located at the top level of the response as MaxResults and NextToken. TotalCount is the total number of field rows for the selected comparison pair and view.
        self.field_rows = field_rows
        # The stable and opaque target identity key in the current successful result.
        self.object_key = object_key
        # The object type. Valid values: CONTACT, CONTACT_GROUP, ALERT_ROBOT, and WEBHOOK.
        self.object_type = object_type
        # The last complete observation time for this identity in ISO 8601 format with time zone. This is not the current configuration time.
        self.observed_at = observed_at
        # The saved comparison pairs selected by Pair or left and right CandidateRef. References from other objects or versions cannot be selected.
        self.pairs = pairs
        # The prediction saved during the detection phase. It is not recalculated during details queries.
        self.prediction = prediction
        # The field view. Valid values: DIFFERENCES for difference fields only, and COMPARED_FIELDS for all compared whitelist fields. Business values in these fields are not masked in new detections. The RAW view is not added or supported.
        self.view = view

    def validate(self):
        if self.candidates:
            for v1 in self.candidates:
                 if v1:
                    v1.validate()
        if self.field_rows:
            for v1 in self.field_rows:
                 if v1:
                    v1.validate()
        if self.pairs:
            for v1 in self.pairs:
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

        result['fieldRows'] = []
        if self.field_rows is not None:
            for k1 in self.field_rows:
                result['fieldRows'].append(k1.to_map() if k1 else None)

        if self.object_key is not None:
            result['objectKey'] = self.object_key

        if self.object_type is not None:
            result['objectType'] = self.object_type

        if self.observed_at is not None:
            result['observedAt'] = self.observed_at

        result['pairs'] = []
        if self.pairs is not None:
            for k1 in self.pairs:
                result['pairs'].append(k1.to_map() if k1 else None)

        if self.prediction is not None:
            result['prediction'] = self.prediction.to_map()

        if self.view is not None:
            result['view'] = self.view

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

        self.field_rows = []
        if m.get('fieldRows') is not None:
            for k1 in m.get('fieldRows'):
                temp_model = main_models.AlertTargetConflictFieldRow()
                self.field_rows.append(temp_model.from_map(k1))

        if m.get('objectKey') is not None:
            self.object_key = m.get('objectKey')

        if m.get('objectType') is not None:
            self.object_type = m.get('objectType')

        if m.get('observedAt') is not None:
            self.observed_at = m.get('observedAt')

        self.pairs = []
        if m.get('pairs') is not None:
            for k1 in m.get('pairs'):
                temp_model = main_models.AlertTargetConflictPair()
                self.pairs.append(temp_model.from_map(k1))

        if m.get('prediction') is not None:
            temp_model = main_models.AlertTargetConflictPrediction()
            self.prediction = temp_model.from_map(m.get('prediction'))

        if m.get('view') is not None:
            self.view = m.get('view')

        return self

