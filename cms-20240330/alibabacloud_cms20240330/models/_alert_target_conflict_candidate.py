# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class AlertTargetConflictCandidate(DaraModel):
    def __init__(
        self,
        candidate_ref: str = None,
        gmt_modified: str = None,
        identifier: str = None,
        name: str = None,
        observed_at: str = None,
        origin_kind: str = None,
        origins: List[main_models.AlertTargetConflictOrigin] = None,
        source: str = None,
    ):
        # The opaque reference that binds the current result version and ObjectKey. It is not a long-term business ID or authorization credential.
        self.candidate_ref = candidate_ref
        # The replica modification time in ISO 8601 format, including the time zone. It is interpreted based on the actual database time zone and precision, is not the DTS catch-up time, and can be empty.
        self.gmt_modified = gmt_modified
        # The original identifier variant of this candidate saved and returned as-is by the new detection. It is not masked and is not used to replace the opaque ObjectKey.
        self.identifier = identifier
        # The candidate name saved and returned as-is by the new detection. It is not masked, is displayed as plain text, and does not execute any embedded HTML.
        self.name = name
        # The observation time in ISO 8601 format, including the time zone. It indicates the time when this candidate was last fully observed during the current detection.
        self.observed_at = observed_at
        # The origin type, such as DIRECT_WEBHOOK or CONTACT_CALLBACK. It distinguishes independent objects from contact-derived artifacts.
        self.origin_kind = origin_kind
        # The origin summary. Equivalent candidates can retain multiple origins. The business identifiers and names of the origins from the new detection are saved and returned as-is without data masking, and physical row IDs are not returned.
        self.origins = origins
        # The source of the candidate, such as CMS, ARMS, or OBS. This is result metadata, not a customer input parameter for selecting the detection scope.
        self.source = source

    def validate(self):
        if self.origins:
            for v1 in self.origins:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.candidate_ref is not None:
            result['candidateRef'] = self.candidate_ref

        if self.gmt_modified is not None:
            result['gmtModified'] = self.gmt_modified

        if self.identifier is not None:
            result['identifier'] = self.identifier

        if self.name is not None:
            result['name'] = self.name

        if self.observed_at is not None:
            result['observedAt'] = self.observed_at

        if self.origin_kind is not None:
            result['originKind'] = self.origin_kind

        result['origins'] = []
        if self.origins is not None:
            for k1 in self.origins:
                result['origins'].append(k1.to_map() if k1 else None)

        if self.source is not None:
            result['source'] = self.source

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('candidateRef') is not None:
            self.candidate_ref = m.get('candidateRef')

        if m.get('gmtModified') is not None:
            self.gmt_modified = m.get('gmtModified')

        if m.get('identifier') is not None:
            self.identifier = m.get('identifier')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('observedAt') is not None:
            self.observed_at = m.get('observedAt')

        if m.get('originKind') is not None:
            self.origin_kind = m.get('originKind')

        self.origins = []
        if m.get('origins') is not None:
            for k1 in m.get('origins'):
                temp_model = main_models.AlertTargetConflictOrigin()
                self.origins.append(temp_model.from_map(k1))

        if m.get('source') is not None:
            self.source = m.get('source')

        return self

