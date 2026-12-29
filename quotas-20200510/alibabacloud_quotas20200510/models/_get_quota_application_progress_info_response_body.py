# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_quotas20200510 import models as main_models
from darabonba.model import DaraModel

class GetQuotaApplicationProgressInfoResponseBody(DaraModel):
    def __init__(
        self,
        dynamic_code: str = None,
        dynamic_message: str = None,
        error_code: str = None,
        error_msg: str = None,
        http_status_code: int = None,
        module: main_models.GetQuotaApplicationProgressInfoResponseBodyModule = None,
        request_id: str = None,
        success: bool = None,
    ):
        self.dynamic_code = dynamic_code
        self.dynamic_message = dynamic_message
        self.error_code = error_code
        self.error_msg = error_msg
        self.http_status_code = http_status_code
        self.module = module
        self.request_id = request_id
        self.success = success

    def validate(self):
        if self.module:
            self.module.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.dynamic_code is not None:
            result['DynamicCode'] = self.dynamic_code

        if self.dynamic_message is not None:
            result['DynamicMessage'] = self.dynamic_message

        if self.error_code is not None:
            result['ErrorCode'] = self.error_code

        if self.error_msg is not None:
            result['ErrorMsg'] = self.error_msg

        if self.http_status_code is not None:
            result['HttpStatusCode'] = self.http_status_code

        if self.module is not None:
            result['Module'] = self.module.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DynamicCode') is not None:
            self.dynamic_code = m.get('DynamicCode')

        if m.get('DynamicMessage') is not None:
            self.dynamic_message = m.get('DynamicMessage')

        if m.get('ErrorCode') is not None:
            self.error_code = m.get('ErrorCode')

        if m.get('ErrorMsg') is not None:
            self.error_msg = m.get('ErrorMsg')

        if m.get('HttpStatusCode') is not None:
            self.http_status_code = m.get('HttpStatusCode')

        if m.get('Module') is not None:
            temp_model = main_models.GetQuotaApplicationProgressInfoResponseBodyModule()
            self.module = temp_model.from_map(m.get('Module'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class GetQuotaApplicationProgressInfoResponseBodyModule(DaraModel):
    def __init__(
        self,
        application_id: str = None,
        estimated_approval_duration: main_models.GetQuotaApplicationProgressInfoResponseBodyModuleEstimatedApprovalDuration = None,
        percent: int = None,
        reminder_info: main_models.GetQuotaApplicationProgressInfoResponseBodyModuleReminderInfo = None,
        status: str = None,
    ):
        self.application_id = application_id
        self.estimated_approval_duration = estimated_approval_duration
        self.percent = percent
        self.reminder_info = reminder_info
        self.status = status

    def validate(self):
        if self.estimated_approval_duration:
            self.estimated_approval_duration.validate()
        if self.reminder_info:
            self.reminder_info.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.application_id is not None:
            result['ApplicationId'] = self.application_id

        if self.estimated_approval_duration is not None:
            result['EstimatedApprovalDuration'] = self.estimated_approval_duration.to_map()

        if self.percent is not None:
            result['Percent'] = self.percent

        if self.reminder_info is not None:
            result['ReminderInfo'] = self.reminder_info.to_map()

        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ApplicationId') is not None:
            self.application_id = m.get('ApplicationId')

        if m.get('EstimatedApprovalDuration') is not None:
            temp_model = main_models.GetQuotaApplicationProgressInfoResponseBodyModuleEstimatedApprovalDuration()
            self.estimated_approval_duration = temp_model.from_map(m.get('EstimatedApprovalDuration'))

        if m.get('Percent') is not None:
            self.percent = m.get('Percent')

        if m.get('ReminderInfo') is not None:
            temp_model = main_models.GetQuotaApplicationProgressInfoResponseBodyModuleReminderInfo()
            self.reminder_info = temp_model.from_map(m.get('ReminderInfo'))

        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

class GetQuotaApplicationProgressInfoResponseBodyModuleReminderInfo(DaraModel):
    def __init__(
        self,
        can_remind: bool = None,
        next_remind_time: str = None,
        reason: str = None,
    ):
        self.can_remind = can_remind
        self.next_remind_time = next_remind_time
        self.reason = reason

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.can_remind is not None:
            result['CanRemind'] = self.can_remind

        if self.next_remind_time is not None:
            result['NextRemindTime'] = self.next_remind_time

        if self.reason is not None:
            result['Reason'] = self.reason

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CanRemind') is not None:
            self.can_remind = m.get('CanRemind')

        if m.get('NextRemindTime') is not None:
            self.next_remind_time = m.get('NextRemindTime')

        if m.get('Reason') is not None:
            self.reason = m.get('Reason')

        return self

class GetQuotaApplicationProgressInfoResponseBodyModuleEstimatedApprovalDuration(DaraModel):
    def __init__(
        self,
        duration: int = None,
        unit: str = None,
    ):
        self.duration = duration
        self.unit = unit

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.duration is not None:
            result['Duration'] = self.duration

        if self.unit is not None:
            result['Unit'] = self.unit

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Duration') is not None:
            self.duration = m.get('Duration')

        if m.get('Unit') is not None:
            self.unit = m.get('Unit')

        return self

