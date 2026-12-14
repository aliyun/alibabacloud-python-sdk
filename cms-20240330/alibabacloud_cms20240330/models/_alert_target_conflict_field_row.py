# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class AlertTargetConflictFieldRow(DaraModel):
    def __init__(
        self,
        different: bool = None,
        field_ref: str = None,
        label: str = None,
        left: main_models.AlertTargetConflictFieldValue = None,
        path_segments: List[str] = None,
        right: main_models.AlertTargetConflictFieldValue = None,
    ):
        # Indicates whether the actual content differs based on the comparison at the time of detection. For legacy results, this field may still be true even if the masked values on both sides are identical.
        self.different = different
        # The opaque reference used to locate the saved field row. It is separate from the original field path text in pathSegments and is not a business value.
        self.field_ref = field_ref
        # The field label saved during detection. New detections are not masked and are used for plain text rendering.
        self.label = label
        # The saved existence, display value, and legacy-compatible masking flag of the left candidate field. New detections retain the original value and type, and the masked flag is fixed to false.
        self.left = left
        # The field path segments saved during detection, which include static field names and original dynamic keys. New detections are not masked or replaced with secure aliases.
        self.path_segments = path_segments
        # The saved existence, display value, and legacy-compatible masking flag of the right candidate field. New detections retain the original value and type, and the masked flag is fixed to false.
        self.right = right

    def validate(self):
        if self.left:
            self.left.validate()
        if self.right:
            self.right.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.different is not None:
            result['different'] = self.different

        if self.field_ref is not None:
            result['fieldRef'] = self.field_ref

        if self.label is not None:
            result['label'] = self.label

        if self.left is not None:
            result['left'] = self.left.to_map()

        if self.path_segments is not None:
            result['pathSegments'] = self.path_segments

        if self.right is not None:
            result['right'] = self.right.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('different') is not None:
            self.different = m.get('different')

        if m.get('fieldRef') is not None:
            self.field_ref = m.get('fieldRef')

        if m.get('label') is not None:
            self.label = m.get('label')

        if m.get('left') is not None:
            temp_model = main_models.AlertTargetConflictFieldValue()
            self.left = temp_model.from_map(m.get('left'))

        if m.get('pathSegments') is not None:
            self.path_segments = m.get('pathSegments')

        if m.get('right') is not None:
            temp_model = main_models.AlertTargetConflictFieldValue()
            self.right = temp_model.from_map(m.get('right'))

        return self

