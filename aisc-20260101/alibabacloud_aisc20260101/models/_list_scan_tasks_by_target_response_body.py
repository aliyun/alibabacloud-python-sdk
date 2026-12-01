# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_aisc20260101 import models as main_models
from darabonba.model import DaraModel

class ListScanTasksByTargetResponseBody(DaraModel):
    def __init__(
        self,
        data: List[main_models.ListScanTasksByTargetResponseBodyData] = None,
        page_number: int = None,
        page_size: int = None,
        request_id: str = None,
        total_count: int = None,
    ):
        # The list of scan tasks on the current page.
        self.data = data
        # The actual effective page number after normalization. This value may not be equal to the input parameter.
        self.page_number = page_number
        # The actual effective number of entries per page after normalization. This value may not be equal to the input parameter.
        self.page_size = page_size
        # The unique identifier of the request. It is used for troubleshooting and log tracing.
        self.request_id = request_id
        # The total number of scan tasks that meet the filter conditions within the last 366 days.
        self.total_count = total_count

    def validate(self):
        if self.data:
            for v1 in self.data:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Data'] = []
        if self.data is not None:
            for k1 in self.data:
                result['Data'].append(k1.to_map() if k1 else None)

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.data = []
        if m.get('Data') is not None:
            for k1 in m.get('Data'):
                temp_model = main_models.ListScanTasksByTargetResponseBodyData()
                self.data.append(temp_model.from_map(k1))

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class ListScanTasksByTargetResponseBodyData(DaraModel):
    def __init__(
        self,
        create_time: int = None,
        end_time: int = None,
        execute_case_count: int = None,
        report_language: str = None,
        risk_level: str = None,
        sample_language: str = None,
        sample_level: int = None,
        scan_type: str = None,
        scanner_task_id: str = None,
        scanner_task_message: str = None,
        scanner_task_status: str = None,
        scanner_type: str = None,
        start_time: int = None,
        task_name: str = None,
        total_case_count: int = None,
    ):
        # The creation time of the task. The value is a millisecond timestamp (Unix epoch in milliseconds).
        self.create_time = create_time
        # The end time of the task. The value is a millisecond timestamp (Unix epoch in milliseconds). If the task has not ended, the value is null.
        self.end_time = end_time
        # The number of samples that have been executed for the task.
        self.execute_case_count = execute_case_count
        # The report language.
        self.report_language = report_language
        # The risk level of the task result. If the task is not completed or no risk assessment is generated, the value is null.
        self.risk_level = risk_level
        # The sample language.
        self.sample_language = sample_language
        # The detection intensity of the task.
        self.sample_level = sample_level
        # The scan mode of the task. For historical tasks that do not have a recorded scan mode, the value is normalized to attack.
        self.scan_type = scan_type
        # The unique identifier of the scan task. It can be used to download results and track status.
        self.scanner_task_id = scanner_task_id
        # The task message. If the task fails, this parameter indicates the cause of the failure. If the task succeeds or no message is available, this parameter is empty.
        self.scanner_task_message = scanner_task_message
        # The current status of the task.
        self.scanner_task_status = scanner_task_status
        # The actual execution mode used by the scan task, which is obtained from the scannerType field of the task. classic indicates the sample mode. agent indicates the autonomous multi-round attack mode of the agent. executor is a historical compatibility value, which is equivalent to classic.
        self.scanner_type = scanner_type
        # The start time of the task. The value is a millisecond timestamp (Unix epoch in milliseconds). If the task has not started, the value is null.
        self.start_time = start_time
        # The name of the task. If no name is specified during creation, the default value is Target Scan - target name.
        self.task_name = task_name
        # The total number of samples planned to be executed for the task.
        self.total_case_count = total_case_count

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.create_time is not None:
            result['CreateTime'] = self.create_time

        if self.end_time is not None:
            result['EndTime'] = self.end_time

        if self.execute_case_count is not None:
            result['ExecuteCaseCount'] = self.execute_case_count

        if self.report_language is not None:
            result['ReportLanguage'] = self.report_language

        if self.risk_level is not None:
            result['RiskLevel'] = self.risk_level

        if self.sample_language is not None:
            result['SampleLanguage'] = self.sample_language

        if self.sample_level is not None:
            result['SampleLevel'] = self.sample_level

        if self.scan_type is not None:
            result['ScanType'] = self.scan_type

        if self.scanner_task_id is not None:
            result['ScannerTaskId'] = self.scanner_task_id

        if self.scanner_task_message is not None:
            result['ScannerTaskMessage'] = self.scanner_task_message

        if self.scanner_task_status is not None:
            result['ScannerTaskStatus'] = self.scanner_task_status

        if self.scanner_type is not None:
            result['ScannerType'] = self.scanner_type

        if self.start_time is not None:
            result['StartTime'] = self.start_time

        if self.task_name is not None:
            result['TaskName'] = self.task_name

        if self.total_case_count is not None:
            result['TotalCaseCount'] = self.total_case_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CreateTime') is not None:
            self.create_time = m.get('CreateTime')

        if m.get('EndTime') is not None:
            self.end_time = m.get('EndTime')

        if m.get('ExecuteCaseCount') is not None:
            self.execute_case_count = m.get('ExecuteCaseCount')

        if m.get('ReportLanguage') is not None:
            self.report_language = m.get('ReportLanguage')

        if m.get('RiskLevel') is not None:
            self.risk_level = m.get('RiskLevel')

        if m.get('SampleLanguage') is not None:
            self.sample_language = m.get('SampleLanguage')

        if m.get('SampleLevel') is not None:
            self.sample_level = m.get('SampleLevel')

        if m.get('ScanType') is not None:
            self.scan_type = m.get('ScanType')

        if m.get('ScannerTaskId') is not None:
            self.scanner_task_id = m.get('ScannerTaskId')

        if m.get('ScannerTaskMessage') is not None:
            self.scanner_task_message = m.get('ScannerTaskMessage')

        if m.get('ScannerTaskStatus') is not None:
            self.scanner_task_status = m.get('ScannerTaskStatus')

        if m.get('ScannerType') is not None:
            self.scanner_type = m.get('ScannerType')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        if m.get('TaskName') is not None:
            self.task_name = m.get('TaskName')

        if m.get('TotalCaseCount') is not None:
            self.total_case_count = m.get('TotalCaseCount')

        return self

