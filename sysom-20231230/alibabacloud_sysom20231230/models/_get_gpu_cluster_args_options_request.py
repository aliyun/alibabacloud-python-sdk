# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Any

from darabonba.model import DaraModel

class GetGpuClusterArgsOptionsRequest(DaraModel):
    def __init__(
        self,
        filter_type: str = None,
        filter_values: Any = None,
    ):
        # 1. Cluster machine list query scenario:
        # Specify the retrieval type as comm_instance_id_list or instance_id_list.
        # comm_instance_id_list: retrieves only the list of machines in the specified cluster that participate in collective communication.
        # instance_id_list: retrieves the list of all machines in the specified cluster.
        # 
        # 2. Cluster AI task list query scenario:
        # Specify the retrieval type as comm_task_id_list or task_id_list.
        # comm_task_id_list: retrieves only the list of tasks in the specified cluster that involve collective communication.
        # task_id_list: retrieves the list of all tasks in the specified cluster.
        # 
        # 3. Cluster AI job pod list query scenario:
        # Specify the retrieval type as comm_pod_list or pod_list.
        # comm_pod_list: retrieves only the list of pods in the specified cluster that participate in collective communication.
        # pod_list: retrieves the list of all pods in the specified cluster.
        # 
        # 4. Collective communication topology query scenario:
        # communication: retrieves all communication group IDs.
        # channel: retrieves the list of channels under the specified communication group ID.
        # topoType: retrieves the topology types under the specified channel of the specified communication group ID.
        # 
        # This parameter is required.
        self.filter_type = filter_type
        # The filter conditions in JSON format. The cluster_id field is required. Other supported filter conditions include:
        # - instance_id_list
        # - comm_instance_id_list
        # - pod_list
        # - comm_pod_list
        # - communication
        # - task_id_list
        # - comm_task_id_list
        # - channel
        # - topoType
        self.filter_values = filter_values

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.filter_type is not None:
            result['filterType'] = self.filter_type

        if self.filter_values is not None:
            result['filterValues'] = self.filter_values

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('filterType') is not None:
            self.filter_type = m.get('filterType')

        if m.get('filterValues') is not None:
            self.filter_values = m.get('filterValues')

        return self

