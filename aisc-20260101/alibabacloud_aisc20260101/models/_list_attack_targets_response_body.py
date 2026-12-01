# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_aisc20260101 import models as main_models
from darabonba.model import DaraModel

class ListAttackTargetsResponseBody(DaraModel):
    def __init__(
        self,
        data: List[main_models.ListAttackTargetsResponseBodyData] = None,
        page_number: int = None,
        page_size: int = None,
        request_id: str = None,
        total_count: int = None,
    ):
        # The list of scan targets on the current page.
        self.data = data
        # The normalized page number that takes effect. The value may differ from the input parameter.
        self.page_number = page_number
        # The normalized number of entries per page that takes effect. The value may differ from the input parameter.
        self.page_size = page_size
        # The request ID. You can use this ID for troubleshooting and log tracing.
        self.request_id = request_id
        # The total number of scan targets that match the filter conditions. In post-filtering scenarios, this value is the total count after in-memory filtering.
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
                temp_model = main_models.ListAttackTargetsResponseBodyData()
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

class ListAttackTargetsResponseBodyData(DaraModel):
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
        last_verify_message: str = None,
        model_name: str = None,
        modify_time: int = None,
        provider: str = None,
        risk_level: str = None,
        scan_count: int = None,
        target_id: str = None,
        target_name: str = None,
        target_type: str = None,
        verify_status: str = None,
    ):
        # The advanced connection configuration for the target (JSON character string). For common fields and provider configuration templates, see the ConnectionConfig parameter description of the CreateAttackTarget operation.
        self.connection_config = connection_config
        # The connection protocol type of the target service.
        self.connection_method = connection_method
        # The time when the target was created. The value is a millisecond-level UNIX timestamp.
        self.create_time = create_time
        # The description of the scan target.
        self.description = description
        # The HTTP or HTTPS endpoint address of the target model service.
        self.endpoint = endpoint
        # The time when the first scan was performed. The value is a millisecond-level UNIX timestamp. This parameter is null if no scan has been performed.
        self.first_scan_time = first_scan_time
        # The failure reason of the most recent scan task. This parameter is empty if the most recent scan did not fail.
        self.last_scan_fail_message = last_scan_fail_message
        # The detection status of the most recent scan task.
        self.last_scan_status = last_scan_status
        # The time when the last scan was performed. The value is a millisecond-level UNIX timestamp. This parameter is null if no scan has been performed.
        self.last_scan_time = last_scan_time
        # The detailed message of the most recent connectivity verification. If the verification succeeded, the value is a response content snippet returned by the target service. If the verification failed, the value is the error reason.
        self.last_verify_message = last_verify_message
        # The name of the target model.
        self.model_name = model_name
        # The time when the target was last modified. The value is a millisecond-level UNIX timestamp.
        self.modify_time = modify_time
        # The business label of the model or agent provider.
        self.provider = provider
        # The risk level derived from the most recent completed scan task. This parameter is null if no scan has been performed.
        self.risk_level = risk_level
        # The total number of scans performed. The value is 0 if no scan has been performed.
        self.scan_count = scan_count
        # The unique identifier of the scan target.
        self.target_id = target_id
        # The display name of the scan target.
        self.target_name = target_name
        # The type of the scan target.
        self.target_type = target_type
        # The connectivity verification status of the target.
        self.verify_status = verify_status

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

        if self.last_verify_message is not None:
            result['LastVerifyMessage'] = self.last_verify_message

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

        if self.target_id is not None:
            result['TargetId'] = self.target_id

        if self.target_name is not None:
            result['TargetName'] = self.target_name

        if self.target_type is not None:
            result['TargetType'] = self.target_type

        if self.verify_status is not None:
            result['VerifyStatus'] = self.verify_status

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

        if m.get('LastVerifyMessage') is not None:
            self.last_verify_message = m.get('LastVerifyMessage')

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

        if m.get('TargetId') is not None:
            self.target_id = m.get('TargetId')

        if m.get('TargetName') is not None:
            self.target_name = m.get('TargetName')

        if m.get('TargetType') is not None:
            self.target_type = m.get('TargetType')

        if m.get('VerifyStatus') is not None:
            self.verify_status = m.get('VerifyStatus')

        return self

