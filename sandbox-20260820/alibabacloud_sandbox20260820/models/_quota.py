# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class Quota(DaraModel):
    def __init__(
        self,
        cpu_cores: int = None,
        create_sandbox_with_snapshot_concurrency: int = None,
        create_snapshot_concurrency: int = None,
        instance_count: int = None,
        memory_gb: int = None,
        pause_concurrency: int = None,
        resume_concurrency: int = None,
        scaling_cpu_cores_per_minute: int = None,
        tag_value: str = None,
    ):
        # The vCPU quota, in cores.
        self.cpu_cores = cpu_cores
        # The team snapshot-based sandbox creation concurrency quota, in requests. This value represents the maximum number of snapshot-based sandbox creation requests that can be executed at the same time. When updating, omit this parameter or set it to null to retain the original configuration. Set it to a positive integer to specify an exclusive quota. Set it to 0 to prohibit snapshot-based sandbox creation. Set it to -1 to clear the exclusive quota and restore the remaining quota of the shared account. In query responses, this parameter is omitted if it is not configured. An explicit value of 0 is retained, and -1 is not returned.
        self.create_sandbox_with_snapshot_concurrency = create_sandbox_with_snapshot_concurrency
        # The team snapshot creation concurrency quota, in requests. This value represents the maximum number of snapshot creation requests that can be executed at the same time. When updating, omit this parameter or set it to null to retain the original configuration. Set it to a positive integer to specify an exclusive quota. Set it to 0 to prohibit snapshot creation. Set it to -1 to clear the exclusive quota and restore the remaining quota of the shared account. In query responses, this parameter is omitted if it is not configured. An explicit value of 0 is retained, and -1 is not returned.
        self.create_snapshot_concurrency = create_snapshot_concurrency
        # The quota for active instances.
        self.instance_count = instance_count
        # The memory quota, in GB.
        self.memory_gb = memory_gb
        # The team sandbox hibernation concurrency quota, in requests. This value represents the maximum number of sandbox hibernation requests that can be executed at the same time. When updating, omit this parameter or set it to null to retain the original configuration. Set it to a positive integer to specify an exclusive quota. Set it to 0 to prohibit sandbox hibernation. Set it to -1 to clear the exclusive quota and restore the remaining quota of the shared account. In query responses, this parameter is omitted if it is not configured. An explicit value of 0 is retained, and -1 is not returned.
        self.pause_concurrency = pause_concurrency
        # The team sandbox wake-up concurrency quota, in requests. This value represents the maximum number of sandbox wake-up requests that can be executed at the same time. When updating, omit this parameter or set it to null to retain the original configuration. Set it to a positive integer to specify an exclusive quota. Set it to 0 to prohibit sandbox wake-up. Set it to -1 to clear the exclusive quota and restore the remaining quota of the shared account. In query responses, this parameter is omitted if it is not configured. An explicit value of 0 is retained, and -1 is not returned.
        self.resume_concurrency = resume_concurrency
        # The team CPU creation rate, in cores per minute. When updating, omit this parameter or set it to null to retain the original configuration. Set it to a positive integer to specify an exclusive rate. Set it to 0 to prohibit new CPU capacity. Set it to -1 to clear the exclusive rate and restore the remaining rate of the shared account. In query responses, this parameter is omitted if it is not configured. An explicit value of 0 is retained, and -1 is not returned.
        self.scaling_cpu_cores_per_minute = scaling_cpu_cores_per_minute
        # The quota tag value, which represents the team ID. Quotas are independently calculated based on this dimension.
        self.tag_value = tag_value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cpu_cores is not None:
            result['cpuCores'] = self.cpu_cores

        if self.create_sandbox_with_snapshot_concurrency is not None:
            result['createSandboxWithSnapshotConcurrency'] = self.create_sandbox_with_snapshot_concurrency

        if self.create_snapshot_concurrency is not None:
            result['createSnapshotConcurrency'] = self.create_snapshot_concurrency

        if self.instance_count is not None:
            result['instanceCount'] = self.instance_count

        if self.memory_gb is not None:
            result['memoryGB'] = self.memory_gb

        if self.pause_concurrency is not None:
            result['pauseConcurrency'] = self.pause_concurrency

        if self.resume_concurrency is not None:
            result['resumeConcurrency'] = self.resume_concurrency

        if self.scaling_cpu_cores_per_minute is not None:
            result['scalingCpuCoresPerMinute'] = self.scaling_cpu_cores_per_minute

        if self.tag_value is not None:
            result['tagValue'] = self.tag_value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('cpuCores') is not None:
            self.cpu_cores = m.get('cpuCores')

        if m.get('createSandboxWithSnapshotConcurrency') is not None:
            self.create_sandbox_with_snapshot_concurrency = m.get('createSandboxWithSnapshotConcurrency')

        if m.get('createSnapshotConcurrency') is not None:
            self.create_snapshot_concurrency = m.get('createSnapshotConcurrency')

        if m.get('instanceCount') is not None:
            self.instance_count = m.get('instanceCount')

        if m.get('memoryGB') is not None:
            self.memory_gb = m.get('memoryGB')

        if m.get('pauseConcurrency') is not None:
            self.pause_concurrency = m.get('pauseConcurrency')

        if m.get('resumeConcurrency') is not None:
            self.resume_concurrency = m.get('resumeConcurrency')

        if m.get('scalingCpuCoresPerMinute') is not None:
            self.scaling_cpu_cores_per_minute = m.get('scalingCpuCoresPerMinute')

        if m.get('tagValue') is not None:
            self.tag_value = m.get('tagValue')

        return self

