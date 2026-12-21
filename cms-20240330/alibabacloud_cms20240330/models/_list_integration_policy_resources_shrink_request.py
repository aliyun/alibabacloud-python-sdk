# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListIntegrationPolicyResourcesShrinkRequest(DaraModel):
    def __init__(
        self,
        kind: str = None,
        label_selectors_shrink: str = None,
        namespace: str = None,
    ):
        # The name of the addon release.
        self.kind = kind
        # The label selector.
        self.label_selectors_shrink = label_selectors_shrink
        # The name of the workspace.
        self.namespace = namespace

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.kind is not None:
            result['kind'] = self.kind

        if self.label_selectors_shrink is not None:
            result['labelSelectors'] = self.label_selectors_shrink

        if self.namespace is not None:
            result['namespace'] = self.namespace

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('kind') is not None:
            self.kind = m.get('kind')

        if m.get('labelSelectors') is not None:
            self.label_selectors_shrink = m.get('labelSelectors')

        if m.get('namespace') is not None:
            self.namespace = m.get('namespace')

        return self

