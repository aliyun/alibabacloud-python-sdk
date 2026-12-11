# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class EvaluatorVariableExtractorMappingValue(DaraModel):
    def __init__(
        self,
        origin_field: str = None,
        type: str = None,
        expression: str = None,
    ):
        # The evaluation data field to be extracted. The extraction expression applies to the content of this field. This parameter is required when saving the evaluation task. It can be omitted in the test run API and is inferred by the backend from the expression. Multiple variables can share the same source field.
        self.origin_field = origin_field
        # The extraction method. jsonpath indicates that values are retrieved from the JSON content of the field by using JSONPath. regex indicates that regular expression matching is performed on the full text of the field. If capturing groups are included, the first capturing group is retrieved. If no capturing groups are included, the entire matched segment is retrieved.
        self.type = type
        # The extraction expression. The meaning is determined by type. If type is jsonpath, enter a JSONPath. You can write a relative path relative to originField (such as $.order.expected) or an absolute path starting from the root (such as $trace.output.order.expected). If type is regex, enter a regular expression. Note that backslashes must be escaped in JSON. The expression syntax is verified when saving. For regular expressions, RE2 compatibility is additionally verified. Syntax such as lookaheads, lookbehinds, backreferences, named groups, atomic groups, and possessive quantifiers is rejected.
        self.expression = expression

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.origin_field is not None:
            result['originField'] = self.origin_field

        if self.type is not None:
            result['type'] = self.type

        if self.expression is not None:
            result['expression'] = self.expression

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('originField') is not None:
            self.origin_field = m.get('originField')

        if m.get('type') is not None:
            self.type = m.get('type')

        if m.get('expression') is not None:
            self.expression = m.get('expression')

        return self

