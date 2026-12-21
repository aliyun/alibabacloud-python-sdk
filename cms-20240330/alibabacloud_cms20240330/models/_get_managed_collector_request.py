# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetManagedCollectorRequest(DaraModel):
    def __init__(
        self,
        include_config: bool = None,
    ):
        # Specifies whether to return the effective native YAML configuration. If set to true, the collector.configYaml field is returned. Default value: false, which indicates that the configuration body is not returned.
        self.include_config = include_config

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.include_config is not None:
            result['includeConfig'] = self.include_config

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('includeConfig') is not None:
            self.include_config = m.get('includeConfig')

        return self

