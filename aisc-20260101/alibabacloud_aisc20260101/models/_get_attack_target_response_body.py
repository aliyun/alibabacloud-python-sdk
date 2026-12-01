# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_aisc20260101 import models as main_models
from darabonba.model import DaraModel

class GetAttackTargetResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.GetAttackTargetResponseBodyData = None,
        request_id: str = None,
    ):
        # The scan target details.
        self.data = data
        # The request ID. You can use this ID for troubleshooting and log tracing.
        self.request_id = request_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data is not None:
            result['Data'] = self.data.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Data') is not None:
            temp_model = main_models.GetAttackTargetResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class GetAttackTargetResponseBodyData(DaraModel):
    def __init__(
        self,
        connection_config: str = None,
        connection_method: str = None,
        create_time: int = None,
        description: str = None,
        endpoint: str = None,
        first_scan_time: int = None,
        last_scan_fail_message: str = None,
        last_scan_status: str = None,
        last_scan_time: int = None,
        model_name: str = None,
        modify_time: int = None,
        provider: str = None,
        risk_level: str = None,
        scan_count: int = None,
        scan_task_config: str = None,
        target_id: str = None,
        target_name: str = None,
        target_type: str = None,
    ):
        # The advanced connection configuration (JSON character string). For common fields and provider configuration templates, refer to the ConnectionConfig parameter of CreateAttackTarget.
        self.connection_config = connection_config
        # The connection protocol type of the target service.
        self.connection_method = connection_method
        # The time when the target was created. This value is a UNIX timestamp in milliseconds.
        self.create_time = create_time
        # The description of the scan target. This value may be empty.
        self.description = description
        # The HTTP or HTTPS endpoint of the target model service. When ConnectionMethod is set to enterprise_relay, this value is a fixed internal endpoint.
        self.endpoint = endpoint
        # The time of the first scan. This value is a UNIX timestamp in milliseconds. This is an aggregate field that is not populated by this operation and returns an empty value. Refer to ListAttackTargets.
        self.first_scan_time = first_scan_time
        # The failure reason of the most recent scan task. This is an aggregate field that is not populated by this operation and returns an empty value. Refer to ListAttackTargets.
        self.last_scan_fail_message = last_scan_fail_message
        # The status of the most recent scan task. This is an aggregate field that is not populated by this operation and returns an empty value. Refer to ListAttackTargets.
        self.last_scan_status = last_scan_status
        # The time of the most recent scan. This value is a UNIX timestamp in milliseconds. This is an aggregate field that is not populated by this operation and returns an empty value. Refer to ListAttackTargets.
        self.last_scan_time = last_scan_time
        # The name of the target model. When ConnectionMethod is set to enterprise_relay, this value is the fixed platform value Agent.
        self.model_name = model_name
        # The time when the target was last modified. This value is a UNIX timestamp in milliseconds.
        self.modify_time = modify_time
        # The business label of the model or agent provider.
        self.provider = provider
        # The risk level of the task result. This is an aggregate field that is not populated by this operation and returns an empty value. Refer to ListAttackTargets.
        self.risk_level = risk_level
        # The cumulative number of scans. This is an aggregate field that is not populated by this operation and returns an empty value. For the meaning and example values, refer to the ListAttackTargets response.
        self.scan_count = scan_count
        # The scan node configuration (JSON character string). Common fields include scanType (scan pattern: attack for security attack scan, tc260 for TC260 filing scan), scannerType (execute DPI engine: classic for per-sample execute, agent for multi-round autonomous attack), and sampleScope (sample scope: version for the current effective version, all for full samples). If the target is not configured, the default configurations are returned.
        self.scan_task_config = scan_task_config
        # The unique identifier of the scan target.
        self.target_id = target_id
        # The display name of the scan target.
        self.target_name = target_name
        # The type of the scan target.
        self.target_type = target_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.connection_config is not None:
            result['ConnectionConfig'] = self.connection_config

        if self.connection_method is not None:
            result['ConnectionMethod'] = self.connection_method

        if self.create_time is not None:
            result['CreateTime'] = self.create_time

        if self.description is not None:
            result['Description'] = self.description

        if self.endpoint is not None:
            result['Endpoint'] = self.endpoint

        if self.first_scan_time is not None:
            result['FirstScanTime'] = self.first_scan_time

        if self.last_scan_fail_message is not None:
            result['LastScanFailMessage'] = self.last_scan_fail_message

        if self.last_scan_status is not None:
            result['LastScanStatus'] = self.last_scan_status

        if self.last_scan_time is not None:
            result['LastScanTime'] = self.last_scan_time

        if self.model_name is not None:
            result['ModelName'] = self.model_name

        if self.modify_time is not None:
            result['ModifyTime'] = self.modify_time

        if self.provider is not None:
            result['Provider'] = self.provider

        if self.risk_level is not None:
            result['RiskLevel'] = self.risk_level

        if self.scan_count is not None:
            result['ScanCount'] = self.scan_count

        if self.scan_task_config is not None:
            result['ScanTaskConfig'] = self.scan_task_config

        if self.target_id is not None:
            result['TargetId'] = self.target_id

        if self.target_name is not None:
            result['TargetName'] = self.target_name

        if self.target_type is not None:
            result['TargetType'] = self.target_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ConnectionConfig') is not None:
            self.connection_config = m.get('ConnectionConfig')

        if m.get('ConnectionMethod') is not None:
            self.connection_method = m.get('ConnectionMethod')

        if m.get('CreateTime') is not None:
            self.create_time = m.get('CreateTime')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('Endpoint') is not None:
            self.endpoint = m.get('Endpoint')

        if m.get('FirstScanTime') is not None:
            self.first_scan_time = m.get('FirstScanTime')

        if m.get('LastScanFailMessage') is not None:
            self.last_scan_fail_message = m.get('LastScanFailMessage')

        if m.get('LastScanStatus') is not None:
            self.last_scan_status = m.get('LastScanStatus')

        if m.get('LastScanTime') is not None:
            self.last_scan_time = m.get('LastScanTime')

        if m.get('ModelName') is not None:
            self.model_name = m.get('ModelName')

        if m.get('ModifyTime') is not None:
            self.modify_time = m.get('ModifyTime')

        if m.get('Provider') is not None:
            self.provider = m.get('Provider')

        if m.get('RiskLevel') is not None:
            self.risk_level = m.get('RiskLevel')

        if m.get('ScanCount') is not None:
            self.scan_count = m.get('ScanCount')

        if m.get('ScanTaskConfig') is not None:
            self.scan_task_config = m.get('ScanTaskConfig')

        if m.get('TargetId') is not None:
            self.target_id = m.get('TargetId')

        if m.get('TargetName') is not None:
            self.target_name = m.get('TargetName')

        if m.get('TargetType') is not None:
            self.target_type = m.get('TargetType')

        return self

