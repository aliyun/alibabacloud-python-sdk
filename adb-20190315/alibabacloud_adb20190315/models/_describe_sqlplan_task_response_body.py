# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_adb20190315 import models as main_models
from darabonba.model import DaraModel

class DescribeSQLPlanTaskResponseBody(DaraModel):
    def __init__(
        self,
        request_id: str = None,
        task_list: List[main_models.DescribeSQLPlanTaskResponseBodyTaskList] = None,
    ):
        # The ID of the request.
        self.request_id = request_id
        # The list of tasks.
        self.task_list = task_list

    def validate(self):
        if self.task_list:
            for v1 in self.task_list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.request_id is not None:
            result['RequestId'] = self.request_id

        result['TaskList'] = []
        if self.task_list is not None:
            for k1 in self.task_list:
                result['TaskList'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        self.task_list = []
        if m.get('TaskList') is not None:
            for k1 in m.get('TaskList'):
                temp_model = main_models.DescribeSQLPlanTaskResponseBodyTaskList()
                self.task_list.append(temp_model.from_map(k1))

        return self

class DescribeSQLPlanTaskResponseBodyTaskList(DaraModel):
    def __init__(
        self,
        elapsed_time: int = None,
        input_rows: int = None,
        input_size: int = None,
        operator_cost: int = None,
        output_rows: int = None,
        output_size: int = None,
        peak_memory: int = None,
        scan_cost: int = None,
        scan_rows: int = None,
        scan_size: int = None,
        state: str = None,
        task_id: int = None,
    ):
        # The time elapsed from the creation to the completion of the task. Unit: milliseconds.
        self.elapsed_time = elapsed_time
        # The number of input data rows for the task.
        self.input_rows = input_rows
        # The amount of input data for the task. Unit: bytes.
        self.input_size = input_size
        # The total time consumed by operators of the task on a specific node. This is an accumulated value across multiple threads and can be used to determine whether long-tail computing exists. Unit: milliseconds.
        self.operator_cost = operator_cost
        # The number of output data rows for the task.
        self.output_rows = output_rows
        # The amount of output data for the task. Unit: bytes.
        self.output_size = output_size
        # The peak memory usage of the task on a specific node. Unit: bytes.
        self.peak_memory = peak_memory
        # The time consumed to scan data for tasks with data sources. Unit: milliseconds.
        self.scan_cost = scan_cost
        # The number of scanned data rows for tasks with data sources.
        self.scan_rows = scan_rows
        # The amount of scanned data for tasks with data sources. Unit: bytes.
        self.scan_size = scan_size
        # The final execution state of the task. Valid values:
        # - FINISHED: The task is completed.
        # - CANCELED: The task is canceled.
        # - ABORTED: The task is aborted.
        # - FAILED: The task failed.
        self.state = state
        # The ID of the task.
        self.task_id = task_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.elapsed_time is not None:
            result['ElapsedTime'] = self.elapsed_time

        if self.input_rows is not None:
            result['InputRows'] = self.input_rows

        if self.input_size is not None:
            result['InputSize'] = self.input_size

        if self.operator_cost is not None:
            result['OperatorCost'] = self.operator_cost

        if self.output_rows is not None:
            result['OutputRows'] = self.output_rows

        if self.output_size is not None:
            result['OutputSize'] = self.output_size

        if self.peak_memory is not None:
            result['PeakMemory'] = self.peak_memory

        if self.scan_cost is not None:
            result['ScanCost'] = self.scan_cost

        if self.scan_rows is not None:
            result['ScanRows'] = self.scan_rows

        if self.scan_size is not None:
            result['ScanSize'] = self.scan_size

        if self.state is not None:
            result['State'] = self.state

        if self.task_id is not None:
            result['TaskId'] = self.task_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ElapsedTime') is not None:
            self.elapsed_time = m.get('ElapsedTime')

        if m.get('InputRows') is not None:
            self.input_rows = m.get('InputRows')

        if m.get('InputSize') is not None:
            self.input_size = m.get('InputSize')

        if m.get('OperatorCost') is not None:
            self.operator_cost = m.get('OperatorCost')

        if m.get('OutputRows') is not None:
            self.output_rows = m.get('OutputRows')

        if m.get('OutputSize') is not None:
            self.output_size = m.get('OutputSize')

        if m.get('PeakMemory') is not None:
            self.peak_memory = m.get('PeakMemory')

        if m.get('ScanCost') is not None:
            self.scan_cost = m.get('ScanCost')

        if m.get('ScanRows') is not None:
            self.scan_rows = m.get('ScanRows')

        if m.get('ScanSize') is not None:
            self.scan_size = m.get('ScanSize')

        if m.get('State') is not None:
            self.state = m.get('State')

        if m.get('TaskId') is not None:
            self.task_id = m.get('TaskId')

        return self

