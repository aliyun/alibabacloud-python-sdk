# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeRecoveryPlanResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        content: str = None,
        direction: str = None,
        message: str = None,
        name: str = None,
        recovery_plan_id: str = None,
        request_id: str = None,
        status: str = None,
        success: bool = None,
    ):
        # The return code.
        self.code = code
        # The details of the recovery plan.
        self.content = content
        # The direction of the recovery plan. Valid value: **forward**.
        self.direction = direction
        # The returned message.
        self.message = message
        # The name of the recovery plan.
        self.name = name
        # The ID of the recovery plan.
        self.recovery_plan_id = recovery_plan_id
        # The ID of the request.
        self.request_id = request_id
        # The status of the recovery plan. Valid values:
        # 
        # - **creating**: Creating.
        # - **updating**: Updating.
        # - **deleting**: Deleting.
        # - **failed**: Failed.
        # - **init**: Initialized.
        # - **running**: Running.
        self.status = status
        # Indicates whether the request is successful.
        self.success = success

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        if self.content is not None:
            result['Content'] = self.content

        if self.direction is not None:
            result['Direction'] = self.direction

        if self.message is not None:
            result['Message'] = self.message

        if self.name is not None:
            result['Name'] = self.name

        if self.recovery_plan_id is not None:
            result['RecoveryPlanId'] = self.recovery_plan_id

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.status is not None:
            result['Status'] = self.status

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Content') is not None:
            self.content = m.get('Content')

        if m.get('Direction') is not None:
            self.direction = m.get('Direction')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('RecoveryPlanId') is not None:
            self.recovery_plan_id = m.get('RecoveryPlanId')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

