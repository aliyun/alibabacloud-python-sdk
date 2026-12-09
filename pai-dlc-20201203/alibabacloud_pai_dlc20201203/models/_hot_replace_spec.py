# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class HotReplaceSpec(DaraModel):
    def __init__(
        self,
        pod_names: List[str] = None,
        preparation_timeout_seconds: int = None,
    ):
        # The list of pods to be replaced, such as dlcxxx-master-0 and dlcxxx-worker-1.
        self.pod_names = pod_names
        # The timeout period for preparing standby resources. Default value: 600 seconds.
        self.preparation_timeout_seconds = preparation_timeout_seconds

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.pod_names is not None:
            result['PodNames'] = self.pod_names

        if self.preparation_timeout_seconds is not None:
            result['PreparationTimeoutSeconds'] = self.preparation_timeout_seconds

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('PodNames') is not None:
            self.pod_names = m.get('PodNames')

        if m.get('PreparationTimeoutSeconds') is not None:
            self.preparation_timeout_seconds = m.get('PreparationTimeoutSeconds')

        return self

