# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListFeaturesRequest(DaraModel):
    def __init__(
        self,
        names: str = None,
    ):
        # The attribute names, separated by commas.
        self.names = names

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.names is not None:
            result['Names'] = self.names

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Names') is not None:
            self.names = m.get('Names')

        return self

