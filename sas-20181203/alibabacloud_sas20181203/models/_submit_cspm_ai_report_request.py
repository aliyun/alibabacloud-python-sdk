# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class SubmitCspmAiReportRequest(DaraModel):
    def __init__(
        self,
        check_scope: str = None,
        end_time: int = None,
        idempotent_key: str = None,
        lang: str = None,
        mode: str = None,
        report_name: str = None,
        start_time: int = None,
        task_id: str = None,
        vendors: List[str] = None,
    ):
        # The scope of check items. The value is a JSON array string. Each element contains the following fields: type (the level-1 category of the check item standard, which is the Type value returned by ListCheckStandard, such as AISPM, IDENTITY_PERMISSION, RISK, and COMPLIANCE) and standardIds (an array of level-2 category standard IDs, which are the Id values returned by ListCheckStandard). This parameter is required and must be a non-empty JSON array. Otherwise, the system returns InvalidParam.
        self.check_scope = check_scope
        # The end time of the statistical scope for the report data. The value is a UNIX timestamp in milliseconds. This parameter is required and must be later than the value of StartTime. Otherwise, the system returns InvalidParam.
        self.end_time = end_time
        # The reserved parameter. The server in the current version does not consume this parameter. Specifying this parameter does not take effect.
        self.idempotent_key = idempotent_key
        # The rendering language of the report. The value is stored in the filter snapshot and passed to the rendering service during the PDF rendering phase. Default value: **zh**. Valid values:
        # - **zh**: Chinese
        # - **en**: English
        self.lang = lang
        # The report generation mode. Currently, only **HISTORY_DATA** (generates a report based on historical check data) is supported. If you specify other values, the system returns InvalidParam. This parameter is required.
        # 
        # This parameter is required.
        self.mode = mode
        # The name of the report. This parameter is optional. If you do not specify this parameter or leave it empty, the server automatically generates a name in the cspm_report_<13-digit millisecond timestamp> format.
        self.report_name = report_name
        # The start time of the statistical scope for the report data. The value is a UNIX timestamp in milliseconds. This parameter is required and must be earlier than the value of EndTime. Otherwise, the system returns InvalidParam. This parameter is used to filter historical check data within the specified time range.
        self.start_time = start_time
        # The reserved parameter. The server in the current version does not consume this parameter. Specifying this parameter does not take effect.
        self.task_id = task_id
        # The list of cloud vendors covered by the report. This parameter is required and cannot be an empty list. Otherwise, the system returns InvalidParam. Representative valid values:
        # - **ALIYUN**: Alibaba Cloud
        # - **TENCENT**: Tencent Cloud
        # - **HUAWEICLOUD**: Huawei Cloud
        # - **MICROSOFT**: Azure
        # - **AWS**: Amazon Web Services (AWS)
        # The backend does not perform closed enumeration validation on the values. Other vendor identifiers are subject to the actual support of the server.
        self.vendors = vendors

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.check_scope is not None:
            result['CheckScope'] = self.check_scope

        if self.end_time is not None:
            result['EndTime'] = self.end_time

        if self.idempotent_key is not None:
            result['IdempotentKey'] = self.idempotent_key

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.mode is not None:
            result['Mode'] = self.mode

        if self.report_name is not None:
            result['ReportName'] = self.report_name

        if self.start_time is not None:
            result['StartTime'] = self.start_time

        if self.task_id is not None:
            result['TaskId'] = self.task_id

        if self.vendors is not None:
            result['Vendors'] = self.vendors

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CheckScope') is not None:
            self.check_scope = m.get('CheckScope')

        if m.get('EndTime') is not None:
            self.end_time = m.get('EndTime')

        if m.get('IdempotentKey') is not None:
            self.idempotent_key = m.get('IdempotentKey')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('Mode') is not None:
            self.mode = m.get('Mode')

        if m.get('ReportName') is not None:
            self.report_name = m.get('ReportName')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        if m.get('TaskId') is not None:
            self.task_id = m.get('TaskId')

        if m.get('Vendors') is not None:
            self.vendors = m.get('Vendors')

        return self

