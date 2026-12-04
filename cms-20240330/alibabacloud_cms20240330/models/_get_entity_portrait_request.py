# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetEntityPortraitRequest(DaraModel):
    def __init__(
        self,
        dims: str = None,
    ):
        # The comma-separated cognitive dimension identifiers. If you do not specify this parameter, all dimensions are returned. Valid values:
        # - user_input: User input. Facts provided by the user, which serve as the foundation for other dimensions.
        # - infrastructure: Infrastructure and runtime foundation.
        # - compute: Computing power supply and elasticity.
        # - workload: Applications and workloads.
        # - delivery: CI/CD and changes.
        # - dependency: External dependencies.
        # - security: Security, identity, and compliance.
        # - resilience: Resilience, backup and recovery.
        # - observability: Observability overwrite and diagnostics capabilities.
        # acs.ack.cluster and k8s.cluster currently use the same set of dimensions.
        self.dims = dims

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.dims is not None:
            result['dims'] = self.dims

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('dims') is not None:
            self.dims = m.get('dims')

        return self

