# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_sas20181203 import models as main_models
from darabonba.model import DaraModel

class CreateCheckConfigRequest(DaraModel):
    def __init__(
        self,
        added_check: List[main_models.CreateCheckConfigRequestAddedCheck] = None,
        config_requirement_ids: main_models.CreateCheckConfigRequestConfigRequirementIds = None,
        config_standard_ids: main_models.CreateCheckConfigRequestConfigStandardIds = None,
        cycle_days: List[int] = None,
        days_of_month: List[int] = None,
        enable_add_check: bool = None,
        enable_auto_check: bool = None,
        end_time: int = None,
        end_time_seconds: int = None,
        frequency: str = None,
        removed_check: List[main_models.CreateCheckConfigRequestRemovedCheck] = None,
        resource_directory_account_id: int = None,
        start_time: int = None,
        start_time_seconds: int = None,
        strategy_name: str = None,
        system_config: bool = None,
        type: str = None,
        vendors: List[str] = None,
    ):
        # The list of check items added to the policy.
        self.added_check = added_check
        # Configures the check policy by using the specified regulation IDs.
        # 
        # > You can call the [ListCheckResult](~~ListCheckResult~~) operation to obtain the regulation IDs. If the ConfigStandardIds parameter is configured, this parameter does not take effect.
        self.config_requirement_ids = config_requirement_ids
        # Configures the check policy by using the specified standard IDs.
        # 
        # > You can call the [ListCheckResult](~~ListCheckResult~~) operation to obtain the standard IDs.
        self.config_standard_ids = config_standard_ids
        # The execution time in a cycle. The value indicates the day of the week.
        self.cycle_days = cycle_days
        # The specific days of the month for reminders. Valid values: 1 to 31.
        self.days_of_month = days_of_month
        # Specifies whether to check new check items by default when new check items are added to the selected regulations. Valid values:
        # 
        # - **true**: Enabled.
        # - **false**: Disabled.
        self.enable_add_check = enable_add_check
        # Specifies whether to enable automatic periodic detection. Valid values:
        # 
        # - **true**: Enabled.
        # - **false**: Disabled.
        self.enable_auto_check = enable_auto_check
        # The timestamp of the end time. Unit: milliseconds.
        # 
        # > The interval between the start timestamp and the end timestamp cannot exceed **7** days.
        self.end_time = end_time
        # The end time of the policy execution.
        self.end_time_seconds = end_time_seconds
        # The frequency type. Valid values:
        # - DAILY: Daily.
        # - WEEKLY: Weekly.
        # - MONTHLY: Monthly.
        # - 6HOURLY: Every 6 hours.
        self.frequency = frequency
        # The list of check items removed from the policy.
        self.removed_check = removed_check
        # The ID of the member account in the resource directory (Alibaba Cloud account).
        # > You can call the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The timestamp of the start time. Unit: milliseconds.
        # 
        # > The interval between the start timestamp and the end timestamp cannot exceed **7** days.
        self.start_time = start_time
        # The start time of the policy execution.
        self.start_time_seconds = start_time_seconds
        # The policy name.
        self.strategy_name = strategy_name
        # Specifies whether to use the automatically generated system configuration. Valid values:
        # - **true**: Yes.
        # - **false**: No.
        self.system_config = system_config
        # This parameter is not required.
        self.type = type
        # The list of cloud service providers.
        self.vendors = vendors

    def validate(self):
        if self.added_check:
            for v1 in self.added_check:
                 if v1:
                    v1.validate()
        if self.config_requirement_ids:
            self.config_requirement_ids.validate()
        if self.config_standard_ids:
            self.config_standard_ids.validate()
        if self.removed_check:
            for v1 in self.removed_check:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['AddedCheck'] = []
        if self.added_check is not None:
            for k1 in self.added_check:
                result['AddedCheck'].append(k1.to_map() if k1 else None)

        if self.config_requirement_ids is not None:
            result['ConfigRequirementIds'] = self.config_requirement_ids.to_map()

        if self.config_standard_ids is not None:
            result['ConfigStandardIds'] = self.config_standard_ids.to_map()

        if self.cycle_days is not None:
            result['CycleDays'] = self.cycle_days

        if self.days_of_month is not None:
            result['DaysOfMonth'] = self.days_of_month

        if self.enable_add_check is not None:
            result['EnableAddCheck'] = self.enable_add_check

        if self.enable_auto_check is not None:
            result['EnableAutoCheck'] = self.enable_auto_check

        if self.end_time is not None:
            result['EndTime'] = self.end_time

        if self.end_time_seconds is not None:
            result['EndTimeSeconds'] = self.end_time_seconds

        if self.frequency is not None:
            result['Frequency'] = self.frequency

        result['RemovedCheck'] = []
        if self.removed_check is not None:
            for k1 in self.removed_check:
                result['RemovedCheck'].append(k1.to_map() if k1 else None)

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.start_time is not None:
            result['StartTime'] = self.start_time

        if self.start_time_seconds is not None:
            result['StartTimeSeconds'] = self.start_time_seconds

        if self.strategy_name is not None:
            result['StrategyName'] = self.strategy_name

        if self.system_config is not None:
            result['SystemConfig'] = self.system_config

        if self.type is not None:
            result['Type'] = self.type

        if self.vendors is not None:
            result['Vendors'] = self.vendors

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.added_check = []
        if m.get('AddedCheck') is not None:
            for k1 in m.get('AddedCheck'):
                temp_model = main_models.CreateCheckConfigRequestAddedCheck()
                self.added_check.append(temp_model.from_map(k1))

        if m.get('ConfigRequirementIds') is not None:
            temp_model = main_models.CreateCheckConfigRequestConfigRequirementIds()
            self.config_requirement_ids = temp_model.from_map(m.get('ConfigRequirementIds'))

        if m.get('ConfigStandardIds') is not None:
            temp_model = main_models.CreateCheckConfigRequestConfigStandardIds()
            self.config_standard_ids = temp_model.from_map(m.get('ConfigStandardIds'))

        if m.get('CycleDays') is not None:
            self.cycle_days = m.get('CycleDays')

        if m.get('DaysOfMonth') is not None:
            self.days_of_month = m.get('DaysOfMonth')

        if m.get('EnableAddCheck') is not None:
            self.enable_add_check = m.get('EnableAddCheck')

        if m.get('EnableAutoCheck') is not None:
            self.enable_auto_check = m.get('EnableAutoCheck')

        if m.get('EndTime') is not None:
            self.end_time = m.get('EndTime')

        if m.get('EndTimeSeconds') is not None:
            self.end_time_seconds = m.get('EndTimeSeconds')

        if m.get('Frequency') is not None:
            self.frequency = m.get('Frequency')

        self.removed_check = []
        if m.get('RemovedCheck') is not None:
            for k1 in m.get('RemovedCheck'):
                temp_model = main_models.CreateCheckConfigRequestRemovedCheck()
                self.removed_check.append(temp_model.from_map(k1))

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        if m.get('StartTimeSeconds') is not None:
            self.start_time_seconds = m.get('StartTimeSeconds')

        if m.get('StrategyName') is not None:
            self.strategy_name = m.get('StrategyName')

        if m.get('SystemConfig') is not None:
            self.system_config = m.get('SystemConfig')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        if m.get('Vendors') is not None:
            self.vendors = m.get('Vendors')

        return self

class CreateCheckConfigRequestRemovedCheck(DaraModel):
    def __init__(
        self,
        check_id: int = None,
        section_id: int = None,
    ):
        # The ID of the check item.
        # 
        # > You can call the [ListCheckResult](~~ListCheckResult~~) operation to obtain the check item ID.
        self.check_id = check_id
        # The section ID of the check item.
        self.section_id = section_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.check_id is not None:
            result['CheckId'] = self.check_id

        if self.section_id is not None:
            result['SectionId'] = self.section_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CheckId') is not None:
            self.check_id = m.get('CheckId')

        if m.get('SectionId') is not None:
            self.section_id = m.get('SectionId')

        return self

class CreateCheckConfigRequestConfigStandardIds(DaraModel):
    def __init__(
        self,
        add_ids: List[int] = None,
        remove_ids: List[int] = None,
    ):
        # The standard IDs to be added to the policy.
        self.add_ids = add_ids
        # The standard IDs to be removed from the policy.
        self.remove_ids = remove_ids

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.add_ids is not None:
            result['AddIds'] = self.add_ids

        if self.remove_ids is not None:
            result['RemoveIds'] = self.remove_ids

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AddIds') is not None:
            self.add_ids = m.get('AddIds')

        if m.get('RemoveIds') is not None:
            self.remove_ids = m.get('RemoveIds')

        return self

class CreateCheckConfigRequestConfigRequirementIds(DaraModel):
    def __init__(
        self,
        add_ids: List[int] = None,
        remove_ids: List[int] = None,
    ):
        # The regulation IDs to be added to the policy.
        self.add_ids = add_ids
        # The regulation IDs to be removed from the policy.
        self.remove_ids = remove_ids

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.add_ids is not None:
            result['AddIds'] = self.add_ids

        if self.remove_ids is not None:
            result['RemoveIds'] = self.remove_ids

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AddIds') is not None:
            self.add_ids = m.get('AddIds')

        if m.get('RemoveIds') is not None:
            self.remove_ids = m.get('RemoveIds')

        return self

class CreateCheckConfigRequestAddedCheck(DaraModel):
    def __init__(
        self,
        check_id: int = None,
        section_id: int = None,
    ):
        # The ID of the check item.
        # 
        # > You can call the [ListCheckResult](~~ListCheckResult~~) operation to obtain the check item ID.
        self.check_id = check_id
        # The section ID of the check item.
        self.section_id = section_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.check_id is not None:
            result['CheckId'] = self.check_id

        if self.section_id is not None:
            result['SectionId'] = self.section_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CheckId') is not None:
            self.check_id = m.get('CheckId')

        if m.get('SectionId') is not None:
            self.section_id = m.get('SectionId')

        return self

