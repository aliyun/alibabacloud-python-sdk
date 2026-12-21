# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class GetCheckAiAnalysisRequest(DaraModel):
    def __init__(
        self,
        check_id: int = None,
        types: List[str] = None,
    ):
        # The ID of the check item.
        # > You can call the [ListCheckItemWarningSummary](~~ListCheckItemWarningSummary~~) operation to obtain this parameter. This parameter is not required when Types includes only recommendation.
        self.check_id = check_id
        # The list of analysis types. If this parameter is not specified or is left empty, all types are returned.
        self.types = types

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.check_id is not None:
            result['CheckId'] = self.check_id

        if self.types is not None:
            result['Types'] = self.types

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CheckId') is not None:
            self.check_id = m.get('CheckId')

        if m.get('Types') is not None:
            self.types = m.get('Types')

        return self

