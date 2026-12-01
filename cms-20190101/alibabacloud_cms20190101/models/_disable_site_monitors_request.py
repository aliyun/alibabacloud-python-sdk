# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DisableSiteMonitorsRequest(DaraModel):
    def __init__(
        self,
        dry_run: bool = None,
        region_id: str = None,
        task_ids: str = None,
    ):
        # Specifies whether to perform a dry run. Valid values:
        # - true: performs a dry run. The system validates parameters, permissions, resources, quotas, and dependencies. No resources are created or modified, and no probes, billing, or notifications are triggered. If the validation passes, an HTTP 400 error with the DryRunOperation code is returned. If the validation fails, the actual business error is returned.
        # - false: performs the actual operation.
        # Default value: false.
        self.dry_run = dry_run
        self.region_id = region_id
        # The IDs of the site monitoring tasks. Separate multiple IDs with commas (,).
        # 
        # This parameter is required.
        self.task_ids = task_ids

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.dry_run is not None:
            result['DryRun'] = self.dry_run

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.task_ids is not None:
            result['TaskIds'] = self.task_ids

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DryRun') is not None:
            self.dry_run = m.get('DryRun')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('TaskIds') is not None:
            self.task_ids = m.get('TaskIds')

        return self

