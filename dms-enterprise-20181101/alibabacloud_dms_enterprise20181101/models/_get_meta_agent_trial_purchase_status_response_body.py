# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_dms_enterprise20181101 import models as main_models
from darabonba.model import DaraModel

class GetMetaAgentTrialPurchaseStatusResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.GetMetaAgentTrialPurchaseStatusResponseBodyData = None,
        error_code: str = None,
        error_message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The historical purchase status of the trial package for the current Alibaba Cloud account, including expired and discontinued records. This does not indicate that the current entitlements are valid.
        self.data = data
        # The error code.
        self.error_code = error_code
        # The error message.
        self.error_message = error_message
        # Id of the request
        self.request_id = request_id
        # Indicates whether the request is successful. Valid values:
        # - **true**: The request is successful.
        # - **false**: The request fails.
        self.success = success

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

        if self.error_code is not None:
            result['ErrorCode'] = self.error_code

        if self.error_message is not None:
            result['ErrorMessage'] = self.error_message

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Data') is not None:
            temp_model = main_models.GetMetaAgentTrialPurchaseStatusResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('ErrorCode') is not None:
            self.error_code = m.get('ErrorCode')

        if m.get('ErrorMessage') is not None:
            self.error_message = m.get('ErrorMessage')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class GetMetaAgentTrialPurchaseStatusResponseBodyData(DaraModel):
    def __init__(
        self,
        has_purchased_trial_package: bool = None,
        should_show_inventory_reminder: bool = None,
    ):
        # Indicates whether a trial package has been purchased, including expired and discontinued records.
        self.has_purchased_trial_package = has_purchased_trial_package
        # Indicates whether to remind associated instances to perform asset inventory. The value is true if a trial package has been purchased and the current tenant has no instances with a successful inventory.
        self.should_show_inventory_reminder = should_show_inventory_reminder

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.has_purchased_trial_package is not None:
            result['HasPurchasedTrialPackage'] = self.has_purchased_trial_package

        if self.should_show_inventory_reminder is not None:
            result['ShouldShowInventoryReminder'] = self.should_show_inventory_reminder

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('HasPurchasedTrialPackage') is not None:
            self.has_purchased_trial_package = m.get('HasPurchasedTrialPackage')

        if m.get('ShouldShowInventoryReminder') is not None:
            self.should_show_inventory_reminder = m.get('ShouldShowInventoryReminder')

        return self

