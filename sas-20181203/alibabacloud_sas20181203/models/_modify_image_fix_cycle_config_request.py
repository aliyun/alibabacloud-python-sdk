# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ModifyImageFixCycleConfigRequest(DaraModel):
    def __init__(
        self,
        image_fix_cycle: int = None,
        image_fix_switch: str = None,
        image_fix_target: str = None,
        image_time_range: int = None,
        resource_directory_account_id: int = None,
    ):
        # The scheduled fix cycle. Unit: days.
        self.image_fix_cycle = image_fix_cycle
        # The scheduled image fix switch.
        # 
        # - **on**: Enabled.
        # - **off**: Disabled.
        self.image_fix_switch = image_fix_switch
        # The scope of scheduled image fixes. This parameter is in JSON format and includes the following fields:
        # 
        # - **type**: The target type. Fixed value: repo.
        # - **target**: The target content. Format: namespace/image repository.
        # 
        # This parameter is required when ImageFixSwitch is set to on. If this parameter is not provided, the service returns HTTP 400, error code -101, and the error message "illegal parameter, param is fixTarget".
        self.image_fix_target = image_fix_target
        # The time range during which the image was modified. Unit: days.
        self.image_time_range = image_time_range
        # The ID of the resource folder member account (Alibaba Cloud account).
        # > You can call the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.image_fix_cycle is not None:
            result['ImageFixCycle'] = self.image_fix_cycle

        if self.image_fix_switch is not None:
            result['ImageFixSwitch'] = self.image_fix_switch

        if self.image_fix_target is not None:
            result['ImageFixTarget'] = self.image_fix_target

        if self.image_time_range is not None:
            result['ImageTimeRange'] = self.image_time_range

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ImageFixCycle') is not None:
            self.image_fix_cycle = m.get('ImageFixCycle')

        if m.get('ImageFixSwitch') is not None:
            self.image_fix_switch = m.get('ImageFixSwitch')

        if m.get('ImageFixTarget') is not None:
            self.image_fix_target = m.get('ImageFixTarget')

        if m.get('ImageTimeRange') is not None:
            self.image_time_range = m.get('ImageTimeRange')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        return self

