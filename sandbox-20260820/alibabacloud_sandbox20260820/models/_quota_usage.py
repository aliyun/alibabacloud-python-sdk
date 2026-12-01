# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class QuotaUsage(DaraModel):
    def __init__(
        self,
        cpu_cores: float = None,
        create_sandbox_with_snapshot_concurrency: int = None,
        create_snapshot_concurrency: int = None,
        instance_count: int = None,
        memory_gb: float = None,
        pause_concurrency: int = None,
        resume_concurrency: int = None,
        scaling_cpu_cores_per_minute: float = None,
    ):
        # The consumed CPU quota in vCPUs, which is not the CPU utilization.
        self.cpu_cores = cpu_cores
        # The number of unreleased concurrency authorizations for snapshot-based sandbox creation.
        self.create_sandbox_with_snapshot_concurrency = create_sandbox_with_snapshot_concurrency
        # The number of unreleased concurrency authorizations for snapshot creation.
        self.create_snapshot_concurrency = create_snapshot_concurrency
        # The number of unreleased instance authorizations.
        self.instance_count = instance_count
        # The consumed memory quota in GB, which is not the actual memory used by processes.
        self.memory_gb = memory_gb
        # The number of unreleased concurrency authorizations for sandbox hibernation.
        self.pause_concurrency = pause_concurrency
        # The number of unreleased concurrency authorizations for resuming sandboxes.
        self.resume_concurrency = resume_concurrency
        # The number of cores consumed from the exclusive CPU creation quota of the team that have not yet been naturally replenished. This is not the cumulative creation volume over the last minute. This field is omitted when no valid exclusive bucket snapshot is available. Actual zeros and decimals are retained.
        self.scaling_cpu_cores_per_minute = scaling_cpu_cores_per_minute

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

        return self

