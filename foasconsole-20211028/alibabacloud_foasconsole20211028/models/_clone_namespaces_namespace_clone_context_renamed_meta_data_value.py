# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CloneNamespacesNamespaceCloneContextRenamedMetaDataValue(DaraModel):
    def __init__(
        self,
        original_name: str = None,
        new_name: str = None,
    ):
        # The original name of the metadata object.
        self.original_name = original_name
        # The new name of the metadata object in the target project namespace.
        self.new_name = new_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.original_name is not None:
            result['OriginalName'] = self.original_name

        if self.new_name is not None:
            result['NewName'] = self.new_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('OriginalName') is not None:
            self.original_name = m.get('OriginalName')

        if m.get('NewName') is not None:
            self.new_name = m.get('NewName')

        return self

