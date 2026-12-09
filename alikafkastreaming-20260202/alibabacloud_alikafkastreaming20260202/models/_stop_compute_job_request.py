# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class StopComputeJobRequest(DaraModel):
    def __init__(
        self,
        instance_id: str = None,
        job_name: str = None,
        region_id: str = None,
        stop_strategy: str = None,
    ):
        # The ID of the computing instance, excluding the region name.
        # 
        # This parameter is required.
        self.instance_id = instance_id
        # The name of the computing job.
        # 
        # This parameter is required.
        self.job_name = job_name
        # The region ID.
        # 
        # This parameter is required.
        self.region_id = region_id
        # The job stop strategy. Default value: `CANCEL` if omitted.
        # 
        # - `CANCEL`: Stops the job directly and skips the current savepoint.
        # - `STOP_WITH_SAVEPOINT`: Creates a savepoint and then stops the job.
        # - `STOP_WITH_DRAIN`: Stops the job in drain mode and creates a savepoint, triggering the output of event time windows.
        # 
        # Strategies with savepoints apply only to running production jobs.
        self.stop_strategy = stop_strategy

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.job_name is not None:
            result['JobName'] = self.job_name

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.stop_strategy is not None:
            result['StopStrategy'] = self.stop_strategy

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('JobName') is not None:
            self.job_name = m.get('JobName')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('StopStrategy') is not None:
            self.stop_strategy = m.get('StopStrategy')

        return self

