# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict, Any

from darabonba.model import DaraModel

class GymAction(DaraModel):
    def __init__(
        self,
        action: str = None,
        failure_reason: str = None,
        params: Dict[str, Any] = None,
        result: Dict[str, Any] = None,
        status: str = None,
        trigger_id: str = None,
        update_time: str = None,
    ):
        # The action type name, such as smoke.
        self.action = action
        # The reason for the action failure. This field is omitted when the action is not in a failed state.
        self.failure_reason = failure_reason
        # The input parameters for the action. Sensitive information is filtered out. This field is optional and is omitted in ListGyms responses or when no parameters are provided.
        self.params = params
        # The extended results related to the action, such as verifiedAt and traceVerified for smoke. This field is omitted in ListGyms responses or when no results are available.
        self.result = result
        # The action status. For example, for smoke, valid values are unverified, running, passed, or failed.
        self.status = status
        # The trigger ID of the latest action. This field is omitted during automatic runtime promotion.
        self.trigger_id = trigger_id
        # The last update time of the action status in ISO 8601 format. This field is omitted if the action has not been executed or has no timestamp.
        self.update_time = update_time

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.action is not None:
            result['action'] = self.action

        if self.failure_reason is not None:
            result['failureReason'] = self.failure_reason

        if self.params is not None:
            result['params'] = self.params

        if self.result is not None:
            result['result'] = self.result

        if self.status is not None:
            result['status'] = self.status

        if self.trigger_id is not None:
            result['triggerId'] = self.trigger_id

        if self.update_time is not None:
            result['updateTime'] = self.update_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('action') is not None:
            self.action = m.get('action')

        if m.get('failureReason') is not None:
            self.failure_reason = m.get('failureReason')

        if m.get('params') is not None:
            self.params = m.get('params')

        if m.get('result') is not None:
            self.result = m.get('result')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('triggerId') is not None:
            self.trigger_id = m.get('triggerId')

        if m.get('updateTime') is not None:
            self.update_time = m.get('updateTime')

        return self

