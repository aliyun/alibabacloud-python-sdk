# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_paistudio20220112 import models as main_models
from darabonba.model import DaraModel

class GetQuotaWorkloadDiagnosisResponseBody(DaraModel):
    def __init__(
        self,
        diagnosis: main_models.GetQuotaWorkloadDiagnosisResponseBodyDiagnosis = None,
        request_id: str = None,
        scheduling_diagnosis: main_models.GetQuotaWorkloadDiagnosisResponseBodySchedulingDiagnosis = None,
    ):
        # The diagnostic information.
        self.diagnosis = diagnosis
        # Id of the request
        self.request_id = request_id
        # The scheduling diagnostic information.
        self.scheduling_diagnosis = scheduling_diagnosis

    def validate(self):
        if self.diagnosis:
            self.diagnosis.validate()
        if self.scheduling_diagnosis:
            self.scheduling_diagnosis.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.diagnosis is not None:
            result['Diagnosis'] = self.diagnosis.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.scheduling_diagnosis is not None:
            result['SchedulingDiagnosis'] = self.scheduling_diagnosis.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Diagnosis') is not None:
            temp_model = main_models.GetQuotaWorkloadDiagnosisResponseBodyDiagnosis()
            self.diagnosis = temp_model.from_map(m.get('Diagnosis'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('SchedulingDiagnosis') is not None:
            temp_model = main_models.GetQuotaWorkloadDiagnosisResponseBodySchedulingDiagnosis()
            self.scheduling_diagnosis = temp_model.from_map(m.get('SchedulingDiagnosis'))

        return self

class GetQuotaWorkloadDiagnosisResponseBodySchedulingDiagnosis(DaraModel):
    def __init__(
        self,
        available_node_names: List[str] = None,
        schedulable_num: int = None,
        task_num: int = None,
        total_nodes: List[main_models.NodeSnapshot] = None,
        unschedulable_nodes: List[main_models.UnschedulableNodeDetail] = None,
    ):
        # The names of available nodes.
        self.available_node_names = available_node_names
        # The number of schedulable instances.
        self.schedulable_num = schedulable_num
        # The number of instances.
        self.task_num = task_num
        # The information about all nodes.
        self.total_nodes = total_nodes
        # The information about unschedulable nodes.
        self.unschedulable_nodes = unschedulable_nodes

    def validate(self):
        if self.total_nodes:
            for v1 in self.total_nodes:
                 if v1:
                    v1.validate()
        if self.unschedulable_nodes:
            for v1 in self.unschedulable_nodes:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.available_node_names is not None:
            result['AvailableNodeNames'] = self.available_node_names

        if self.schedulable_num is not None:
            result['SchedulableNum'] = self.schedulable_num

        if self.task_num is not None:
            result['TaskNum'] = self.task_num

        result['TotalNodes'] = []
        if self.total_nodes is not None:
            for k1 in self.total_nodes:
                result['TotalNodes'].append(k1.to_map() if k1 else None)

        result['UnschedulableNodes'] = []
        if self.unschedulable_nodes is not None:
            for k1 in self.unschedulable_nodes:
                result['UnschedulableNodes'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AvailableNodeNames') is not None:
            self.available_node_names = m.get('AvailableNodeNames')

        if m.get('SchedulableNum') is not None:
            self.schedulable_num = m.get('SchedulableNum')

        if m.get('TaskNum') is not None:
            self.task_num = m.get('TaskNum')

        self.total_nodes = []
        if m.get('TotalNodes') is not None:
            for k1 in m.get('TotalNodes'):
                temp_model = main_models.NodeSnapshot()
                self.total_nodes.append(temp_model.from_map(k1))

        self.unschedulable_nodes = []
        if m.get('UnschedulableNodes') is not None:
            for k1 in m.get('UnschedulableNodes'):
                temp_model = main_models.UnschedulableNodeDetail()
                self.unschedulable_nodes.append(temp_model.from_map(k1))

        return self

class GetQuotaWorkloadDiagnosisResponseBodyDiagnosis(DaraModel):
    def __init__(
        self,
        resource_diagnosis: main_models.GetQuotaWorkloadDiagnosisResponseBodyDiagnosisResourceDiagnosis = None,
        scheduling_diagnosis: main_models.GetQuotaWorkloadDiagnosisResponseBodyDiagnosisSchedulingDiagnosis = None,
        workload_id: str = None,
    ):
        # The resource diagnostic information.
        self.resource_diagnosis = resource_diagnosis
        self.scheduling_diagnosis = scheduling_diagnosis
        # The workload ID.
        self.workload_id = workload_id

    def validate(self):
        if self.resource_diagnosis:
            self.resource_diagnosis.validate()
        if self.scheduling_diagnosis:
            self.scheduling_diagnosis.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.resource_diagnosis is not None:
            result['ResourceDiagnosis'] = self.resource_diagnosis.to_map()

        if self.scheduling_diagnosis is not None:
            result['SchedulingDiagnosis'] = self.scheduling_diagnosis.to_map()

        if self.workload_id is not None:
            result['WorkloadId'] = self.workload_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ResourceDiagnosis') is not None:
            temp_model = main_models.GetQuotaWorkloadDiagnosisResponseBodyDiagnosisResourceDiagnosis()
            self.resource_diagnosis = temp_model.from_map(m.get('ResourceDiagnosis'))

        if m.get('SchedulingDiagnosis') is not None:
            temp_model = main_models.GetQuotaWorkloadDiagnosisResponseBodyDiagnosisSchedulingDiagnosis()
            self.scheduling_diagnosis = temp_model.from_map(m.get('SchedulingDiagnosis'))

        if m.get('WorkloadId') is not None:
            self.workload_id = m.get('WorkloadId')

        return self

class GetQuotaWorkloadDiagnosisResponseBodyDiagnosisSchedulingDiagnosis(DaraModel):
    def __init__(
        self,
        available_node_names: List[str] = None,
        schedulable_num: int = None,
        task_num: int = None,
        total_nodes: List[main_models.NodeSnapshot] = None,
        unschedulable_nodes: List[main_models.UnschedulableNodeDetail] = None,
    ):
        self.available_node_names = available_node_names
        self.schedulable_num = schedulable_num
        self.task_num = task_num
        self.total_nodes = total_nodes
        self.unschedulable_nodes = unschedulable_nodes

    def validate(self):
        if self.total_nodes:
            for v1 in self.total_nodes:
                 if v1:
                    v1.validate()
        if self.unschedulable_nodes:
            for v1 in self.unschedulable_nodes:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.available_node_names is not None:
            result['AvailableNodeNames'] = self.available_node_names

        if self.schedulable_num is not None:
            result['SchedulableNum'] = self.schedulable_num

        if self.task_num is not None:
            result['TaskNum'] = self.task_num

        result['TotalNodes'] = []
        if self.total_nodes is not None:
            for k1 in self.total_nodes:
                result['TotalNodes'].append(k1.to_map() if k1 else None)

        result['UnschedulableNodes'] = []
        if self.unschedulable_nodes is not None:
            for k1 in self.unschedulable_nodes:
                result['UnschedulableNodes'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AvailableNodeNames') is not None:
            self.available_node_names = m.get('AvailableNodeNames')

        if m.get('SchedulableNum') is not None:
            self.schedulable_num = m.get('SchedulableNum')

        if m.get('TaskNum') is not None:
            self.task_num = m.get('TaskNum')

        self.total_nodes = []
        if m.get('TotalNodes') is not None:
            for k1 in m.get('TotalNodes'):
                temp_model = main_models.NodeSnapshot()
                self.total_nodes.append(temp_model.from_map(k1))

        self.unschedulable_nodes = []
        if m.get('UnschedulableNodes') is not None:
            for k1 in m.get('UnschedulableNodes'):
                temp_model = main_models.UnschedulableNodeDetail()
                self.unschedulable_nodes.append(temp_model.from_map(k1))

        return self

class GetQuotaWorkloadDiagnosisResponseBodyDiagnosisResourceDiagnosis(DaraModel):
    def __init__(
        self,
        ancestor_quota_limit: main_models.ResourceDiagnosisDetail = None,
        queue_strategy_limit: main_models.ResourceDiagnosisDetail = None,
        self_quota_limit: main_models.ResourceDiagnosisDetail = None,
        user_limit: main_models.ResourceDiagnosisDetail = None,
    ):
        self.ancestor_quota_limit = ancestor_quota_limit
        self.queue_strategy_limit = queue_strategy_limit
        self.self_quota_limit = self_quota_limit
        self.user_limit = user_limit

    def validate(self):
        if self.ancestor_quota_limit:
            self.ancestor_quota_limit.validate()
        if self.queue_strategy_limit:
            self.queue_strategy_limit.validate()
        if self.self_quota_limit:
            self.self_quota_limit.validate()
        if self.user_limit:
            self.user_limit.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.ancestor_quota_limit is not None:
            result['AncestorQuotaLimit'] = self.ancestor_quota_limit.to_map()

        if self.queue_strategy_limit is not None:
            result['QueueStrategyLimit'] = self.queue_strategy_limit.to_map()

        if self.self_quota_limit is not None:
            result['SelfQuotaLimit'] = self.self_quota_limit.to_map()

        if self.user_limit is not None:
            result['UserLimit'] = self.user_limit.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AncestorQuotaLimit') is not None:
            temp_model = main_models.ResourceDiagnosisDetail()
            self.ancestor_quota_limit = temp_model.from_map(m.get('AncestorQuotaLimit'))

        if m.get('QueueStrategyLimit') is not None:
            temp_model = main_models.ResourceDiagnosisDetail()
            self.queue_strategy_limit = temp_model.from_map(m.get('QueueStrategyLimit'))

        if m.get('SelfQuotaLimit') is not None:
            temp_model = main_models.ResourceDiagnosisDetail()
            self.self_quota_limit = temp_model.from_map(m.get('SelfQuotaLimit'))

        if m.get('UserLimit') is not None:
            temp_model = main_models.ResourceDiagnosisDetail()
            self.user_limit = temp_model.from_map(m.get('UserLimit'))

        return self

