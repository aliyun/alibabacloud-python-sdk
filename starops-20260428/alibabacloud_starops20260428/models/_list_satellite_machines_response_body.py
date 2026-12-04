# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict, Any

from alibabacloud_starops20260428 import models as main_models
from darabonba.model import DaraModel

class ListSatelliteMachinesResponseBody(DaraModel):
    def __init__(
        self,
        machines: List[main_models.ListSatelliteMachinesResponseBodyMachines] = None,
        max_results: int = None,
        next_token: str = None,
        request_id: str = None,
        total: int = None,
    ):
        # The list of machines bound to the environment agent. Currently, an environment agent can be bound to at most one machine.
        self.machines = machines
        # The maximum number of entries per page used for this query.
        self.max_results = max_results
        # The pagination token for the next page. An empty string indicates that no more results are available.
        self.next_token = next_token
        # The request ID.
        self.request_id = request_id
        # The total number of bound machines.
        self.total = total

    def validate(self):
        if self.machines:
            for v1 in self.machines:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['machines'] = []
        if self.machines is not None:
            for k1 in self.machines:
                result['machines'].append(k1.to_map() if k1 else None)

        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.total is not None:
            result['total'] = self.total

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.machines = []
        if m.get('machines') is not None:
            for k1 in m.get('machines'):
                temp_model = main_models.ListSatelliteMachinesResponseBodyMachines()
                self.machines.append(temp_model.from_map(k1))

        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('total') is not None:
            self.total = m.get('total')

        return self

class ListSatelliteMachinesResponseBodyMachines(DaraModel):
    def __init__(
        self,
        bound_at: str = None,
        capabilities: List[Dict[str, Any]] = None,
        last_seen_time: str = None,
        machine_id: str = None,
        machine_info: Dict[str, str] = None,
        offline_reason: str = None,
        online: bool = None,
    ):
        # The time when the machine was bound to the environment agent. The time is in ISO 8601 format (UTC) and accurate to seconds.
        self.bound_at = bound_at
        # The list of capabilities reported by the machine. This is an empty array if no capabilities are reported.
        self.capabilities = capabilities
        # The time when the machine was last online. The time is in ISO 8601 format (UTC) and accurate to seconds. This is an empty string if the machine has never reported status.
        self.last_seen_time = last_seen_time
        # The machine ID.
        self.machine_id = machine_id
        # The basic information reported by the machine, such as the hostname, IP address, and operating system. This is an empty object if the machine has not reported any information.
        self.machine_info = machine_info
        # The reason why the machine is offline. Valid values: NEVER_REPORTED (the machine has never reported status), DISCONNECTED (the connection is disconnected), and HEARTBEAT_TIMEOUT (the heartbeat timed out). This is an empty string when the machine is online.
        self.offline_reason = offline_reason
        # Indicates whether the machine is currently online.
        self.online = online

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.bound_at is not None:
            result['boundAt'] = self.bound_at

        if self.capabilities is not None:
            result['capabilities'] = self.capabilities

        if self.last_seen_time is not None:
            result['lastSeenTime'] = self.last_seen_time

        if self.machine_id is not None:
            result['machineId'] = self.machine_id

        if self.machine_info is not None:
            result['machineInfo'] = self.machine_info

        if self.offline_reason is not None:
            result['offlineReason'] = self.offline_reason

        if self.online is not None:
            result['online'] = self.online

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('boundAt') is not None:
            self.bound_at = m.get('boundAt')

        if m.get('capabilities') is not None:
            self.capabilities = m.get('capabilities')

        if m.get('lastSeenTime') is not None:
            self.last_seen_time = m.get('lastSeenTime')

        if m.get('machineId') is not None:
            self.machine_id = m.get('machineId')

        if m.get('machineInfo') is not None:
            self.machine_info = m.get('machineInfo')

        if m.get('offlineReason') is not None:
            self.offline_reason = m.get('offlineReason')

        if m.get('online') is not None:
            self.online = m.get('online')

        return self

