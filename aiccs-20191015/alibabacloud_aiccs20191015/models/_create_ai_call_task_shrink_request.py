# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateAiCallTaskShrinkRequest(DaraModel):
    def __init__(
        self,
        agent_id: str = None,
        application_code: str = None,
        call_day_shrink: str = None,
        call_expire_date: str = None,
        call_expire_minutes: int = None,
        call_expire_type: int = None,
        call_retry_interval: int = None,
        call_retry_reason_shrink: str = None,
        call_retry_times: int = None,
        call_time_shrink: str = None,
        callable_time_shrink: str = None,
        line_encoding: str = None,
        line_phone_num: str = None,
        miss_call_retry: bool = None,
        owner_id: int = None,
        phone_type: int = None,
        resource_owner_account: str = None,
        resource_owner_id: int = None,
        source: int = None,
        start_type: str = None,
        task_cps: int = None,
        task_name: str = None,
        task_start_time: int = None,
        virtual_number: str = None,
    ):
        # The code of the online agent.
        self.agent_id = agent_id
        # The application code. This parameter is used when the creation source is engine.
        self.application_code = application_code
        # The list of callable days.
        # 
        # This parameter is required.
        self.call_day_shrink = call_day_shrink
        # The expiration date for outbound call details, which is the specific cutoff time. Format: YYYY-MM-DD HH:mm:ss.
        self.call_expire_date = call_expire_date
        # The expiration duration for outbound call details. Unit: minutes.
        self.call_expire_minutes = call_expire_minutes
        # The validity period type for outbound calls. Valid values:
        # 
        # 0: Long-term valid.
        # 1: Valid for a period of time after import.
        # 2: Valid until a specified time.
        self.call_expire_type = call_expire_type
        # The retry interval. Unit: minutes. The maximum value is 720.
        self.call_retry_interval = call_retry_interval
        # The list of reasons for retrying failed calls.
        self.call_retry_reason_shrink = call_retry_reason_shrink
        # The number of retries. The maximum value is 3.
        self.call_retry_times = call_retry_times
        # The list of callable time periods.
        # 
        # This parameter is required.
        self.call_time_shrink = call_time_shrink
        # The list of callable time periods. Each element is represented as a JSON string that contains startTime and endTime.
        self.callable_time_shrink = callable_time_shrink
        # The line encoding.
        self.line_encoding = line_encoding
        # The customer-provided line number.
        self.line_phone_num = line_phone_num
        # Specifies whether to enable retry. Valid values:
        # 
        # - true: Yes.
        # 
        # - false: No. Default value.
        self.miss_call_retry = miss_call_retry
        self.owner_id = owner_id
        # The number type. This parameter is used when the creation source is engine. Valid values:
        # 
        # - 0: Alibaba Cloud number.
        # 
        # - 1: Customer-provided line.
        self.phone_type = phone_type
        self.resource_owner_account = resource_owner_account
        self.resource_owner_id = resource_owner_id
        # The creation source. Valid values:
        # 
        # - 0: Created by an agent.
        # 
        # - 1: Created by an engine.
        self.source = source
        # The start mode. Valid values:
        # 
        # - IMMEDIATE: Starts immediately.
        # 
        # - SCHEDULE: Starts at a scheduled time.
        # 
        # This parameter is required.
        self.start_type = start_type
        # The task concurrency. The maximum value is 500.
        self.task_cps = task_cps
        # The name of the task. The name must be unique within the same account.
        # 
        # This parameter is required.
        self.task_name = task_name
        # The preset start time of the task. The value is a timestamp in milliseconds. This parameter is valid and required only when the StartType parameter is set to SCHEDULE. The task automatically starts at the specified time.
        self.task_start_time = task_start_time
        # The service instance used for outbound calls.
        self.virtual_number = virtual_number

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.agent_id is not None:
            result['AgentId'] = self.agent_id

        if self.application_code is not None:
            result['ApplicationCode'] = self.application_code

        if self.call_day_shrink is not None:
            result['CallDay'] = self.call_day_shrink

        if self.call_expire_date is not None:
            result['CallExpireDate'] = self.call_expire_date

        if self.call_expire_minutes is not None:
            result['CallExpireMinutes'] = self.call_expire_minutes

        if self.call_expire_type is not None:
            result['CallExpireType'] = self.call_expire_type

        if self.call_retry_interval is not None:
            result['CallRetryInterval'] = self.call_retry_interval

        if self.call_retry_reason_shrink is not None:
            result['CallRetryReason'] = self.call_retry_reason_shrink

        if self.call_retry_times is not None:
            result['CallRetryTimes'] = self.call_retry_times

        if self.call_time_shrink is not None:
            result['CallTime'] = self.call_time_shrink

        if self.callable_time_shrink is not None:
            result['CallableTime'] = self.callable_time_shrink

        if self.line_encoding is not None:
            result['LineEncoding'] = self.line_encoding

        if self.line_phone_num is not None:
            result['LinePhoneNum'] = self.line_phone_num

        if self.miss_call_retry is not None:
            result['MissCallRetry'] = self.miss_call_retry

        if self.owner_id is not None:
            result['OwnerId'] = self.owner_id

        if self.phone_type is not None:
            result['PhoneType'] = self.phone_type

        if self.resource_owner_account is not None:
            result['ResourceOwnerAccount'] = self.resource_owner_account

        if self.resource_owner_id is not None:
            result['ResourceOwnerId'] = self.resource_owner_id

        if self.source is not None:
            result['Source'] = self.source

        if self.start_type is not None:
            result['StartType'] = self.start_type

        if self.task_cps is not None:
            result['TaskCps'] = self.task_cps

        if self.task_name is not None:
            result['TaskName'] = self.task_name

        if self.task_start_time is not None:
            result['TaskStartTime'] = self.task_start_time

        if self.virtual_number is not None:
            result['VirtualNumber'] = self.virtual_number

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AgentId') is not None:
            self.agent_id = m.get('AgentId')

        if m.get('ApplicationCode') is not None:
            self.application_code = m.get('ApplicationCode')

        if m.get('CallDay') is not None:
            self.call_day_shrink = m.get('CallDay')

        if m.get('CallExpireDate') is not None:
            self.call_expire_date = m.get('CallExpireDate')

        if m.get('CallExpireMinutes') is not None:
            self.call_expire_minutes = m.get('CallExpireMinutes')

        if m.get('CallExpireType') is not None:
            self.call_expire_type = m.get('CallExpireType')

        if m.get('CallRetryInterval') is not None:
            self.call_retry_interval = m.get('CallRetryInterval')

        if m.get('CallRetryReason') is not None:
            self.call_retry_reason_shrink = m.get('CallRetryReason')

        if m.get('CallRetryTimes') is not None:
            self.call_retry_times = m.get('CallRetryTimes')

        if m.get('CallTime') is not None:
            self.call_time_shrink = m.get('CallTime')

        if m.get('CallableTime') is not None:
            self.callable_time_shrink = m.get('CallableTime')

        if m.get('LineEncoding') is not None:
            self.line_encoding = m.get('LineEncoding')

        if m.get('LinePhoneNum') is not None:
            self.line_phone_num = m.get('LinePhoneNum')

        if m.get('MissCallRetry') is not None:
            self.miss_call_retry = m.get('MissCallRetry')

        if m.get('OwnerId') is not None:
            self.owner_id = m.get('OwnerId')

        if m.get('PhoneType') is not None:
            self.phone_type = m.get('PhoneType')

        if m.get('ResourceOwnerAccount') is not None:
            self.resource_owner_account = m.get('ResourceOwnerAccount')

        if m.get('ResourceOwnerId') is not None:
            self.resource_owner_id = m.get('ResourceOwnerId')

        if m.get('Source') is not None:
            self.source = m.get('Source')

        if m.get('StartType') is not None:
            self.start_type = m.get('StartType')

        if m.get('TaskCps') is not None:
            self.task_cps = m.get('TaskCps')

        if m.get('TaskName') is not None:
            self.task_name = m.get('TaskName')

        if m.get('TaskStartTime') is not None:
            self.task_start_time = m.get('TaskStartTime')

        if m.get('VirtualNumber') is not None:
            self.virtual_number = m.get('VirtualNumber')

        return self

