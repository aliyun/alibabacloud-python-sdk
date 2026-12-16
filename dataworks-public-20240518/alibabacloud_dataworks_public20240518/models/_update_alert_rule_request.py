# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dataworks_public20240518 import models as main_models
from darabonba.model import DaraModel

class UpdateAlertRuleRequest(DaraModel):
    def __init__(
        self,
        enabled: bool = None,
        id: int = None,
        name: str = None,
        notification: main_models.UpdateAlertRuleRequestNotification = None,
        owner: str = None,
        trigger_condition: main_models.UpdateAlertRuleRequestTriggerCondition = None,
    ):
        # Specifies whether to enable the alert rule. This parameter is required. Valid values:
        # - true: Enabled.
        # - false: Disabled.
        self.enabled = enabled
        # The ID of the alert rule to update. You can obtain the ID from the PagingInfo.AlertRules[].Id parameter returned by the [ListAlertRules](https://api.aliyun.com/document/dataworks-public/2024-05-18/ListAlertRules) operation.
        self.id = id
        # The name of the alert rule. This parameter is required.
        self.name = name
        # The alert notification configuration.
        self.notification = notification
        # The UID of the Alibaba Cloud account of the alert rule owner. This parameter is required.
        self.owner = owner
        # The condition that triggers the alert. This parameter is required.
        self.trigger_condition = trigger_condition

    def validate(self):
        if self.notification:
            self.notification.validate()
        if self.trigger_condition:
            self.trigger_condition.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.enabled is not None:
            result['Enabled'] = self.enabled

        if self.id is not None:
            result['Id'] = self.id

        if self.name is not None:
            result['Name'] = self.name

        if self.notification is not None:
            result['Notification'] = self.notification.to_map()

        if self.owner is not None:
            result['Owner'] = self.owner

        if self.trigger_condition is not None:
            result['TriggerCondition'] = self.trigger_condition.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Enabled') is not None:
            self.enabled = m.get('Enabled')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Notification') is not None:
            temp_model = main_models.UpdateAlertRuleRequestNotification()
            self.notification = temp_model.from_map(m.get('Notification'))

        if m.get('Owner') is not None:
            self.owner = m.get('Owner')

        if m.get('TriggerCondition') is not None:
            temp_model = main_models.UpdateAlertRuleRequestTriggerCondition()
            self.trigger_condition = temp_model.from_map(m.get('TriggerCondition'))

        return self

class UpdateAlertRuleRequestTriggerCondition(DaraModel):
    def __init__(
        self,
        extension: main_models.UpdateAlertRuleRequestTriggerConditionExtension = None,
        target: main_models.UpdateAlertRuleRequestTriggerConditionTarget = None,
        type: str = None,
    ):
        # The extension information. This parameter is required for specific trigger conditions.
        self.extension = extension
        # The monitored object.
        self.target = target
        # The type of the trigger condition. The value is case-sensitive. Valid values:
        # 
        # - Finished: The instance is completed.
        # - UnFinished: The instance is not completed.
        # - Error: An error occurs on the instance.
        # - CycleUnfinished: The instance cycle is not completed.
        # - Timeout: The instance times out.
        # - InstanceTransferComplete: The task is transferred to an instance.
        # - InstanceTransferFluctuate: The number of instances fluctuates.
        # - ExhaustedError: An error still occurs after automatic reruns.
        # - InstanceKeyword: The error instance contains a keyword.
        # - InstanceErrorCount: The number of error instances.
        # - InstanceErrorPercentage: The percentage of error instances.
        self.type = type

    def validate(self):
        if self.extension:
            self.extension.validate()
        if self.target:
            self.target.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.extension is not None:
            result['Extension'] = self.extension.to_map()

        if self.target is not None:
            result['Target'] = self.target.to_map()

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Extension') is not None:
            temp_model = main_models.UpdateAlertRuleRequestTriggerConditionExtension()
            self.extension = temp_model.from_map(m.get('Extension'))

        if m.get('Target') is not None:
            temp_model = main_models.UpdateAlertRuleRequestTriggerConditionTarget()
            self.target = temp_model.from_map(m.get('Target'))

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

class UpdateAlertRuleRequestTriggerConditionTarget(DaraModel):
    def __init__(
        self,
        allow_tasks: List[int] = None,
        ids: List[int] = None,
        type: str = None,
    ):
        # The whitelist of monitored tasks.
        self.allow_tasks = allow_tasks
        # The list of monitored object IDs.
        self.ids = ids
        # The monitored object type. Valid values:
        # 
        # - Task: Node.
        # - Baseline: Baseline.
        # - Project: Workspace.
        # - BizProcess: Business flow.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.allow_tasks is not None:
            result['AllowTasks'] = self.allow_tasks

        if self.ids is not None:
            result['Ids'] = self.ids

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AllowTasks') is not None:
            self.allow_tasks = m.get('AllowTasks')

        if m.get('Ids') is not None:
            self.ids = m.get('Ids')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

class UpdateAlertRuleRequestTriggerConditionExtension(DaraModel):
    def __init__(
        self,
        cycle_unfinished: main_models.UpdateAlertRuleRequestTriggerConditionExtensionCycleUnfinished = None,
        error: main_models.UpdateAlertRuleRequestTriggerConditionExtensionError = None,
        instance_error_count: main_models.UpdateAlertRuleRequestTriggerConditionExtensionInstanceErrorCount = None,
        instance_error_percentage: main_models.UpdateAlertRuleRequestTriggerConditionExtensionInstanceErrorPercentage = None,
        instance_transfer_fluctuate: main_models.UpdateAlertRuleRequestTriggerConditionExtensionInstanceTransferFluctuate = None,
        timeout: main_models.UpdateAlertRuleRequestTriggerConditionExtensionTimeout = None,
        un_finished: main_models.UpdateAlertRuleRequestTriggerConditionExtensionUnFinished = None,
    ):
        # The settings for alerts when a cycle has not finished.
        self.cycle_unfinished = cycle_unfinished
        # The alert configuration for error alerting.
        self.error = error
        # The alert configuration for node instance error count alerting.
        self.instance_error_count = instance_error_count
        # The alert configuration for node instance error percentage alerting.
        self.instance_error_percentage = instance_error_percentage
        # The alert configuration for transferred instance fluctuation alerting.
        self.instance_transfer_fluctuate = instance_transfer_fluctuate
        # The alert configuration for timeout alerting.
        self.timeout = timeout
        # The settings for alerts when an instance has not finished.
        self.un_finished = un_finished

    def validate(self):
        if self.cycle_unfinished:
            self.cycle_unfinished.validate()
        if self.error:
            self.error.validate()
        if self.instance_error_count:
            self.instance_error_count.validate()
        if self.instance_error_percentage:
            self.instance_error_percentage.validate()
        if self.instance_transfer_fluctuate:
            self.instance_transfer_fluctuate.validate()
        if self.timeout:
            self.timeout.validate()
        if self.un_finished:
            self.un_finished.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cycle_unfinished is not None:
            result['CycleUnfinished'] = self.cycle_unfinished.to_map()

        if self.error is not None:
            result['Error'] = self.error.to_map()

        if self.instance_error_count is not None:
            result['InstanceErrorCount'] = self.instance_error_count.to_map()

        if self.instance_error_percentage is not None:
            result['InstanceErrorPercentage'] = self.instance_error_percentage.to_map()

        if self.instance_transfer_fluctuate is not None:
            result['InstanceTransferFluctuate'] = self.instance_transfer_fluctuate.to_map()

        if self.timeout is not None:
            result['Timeout'] = self.timeout.to_map()

        if self.un_finished is not None:
            result['UnFinished'] = self.un_finished.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CycleUnfinished') is not None:
            temp_model = main_models.UpdateAlertRuleRequestTriggerConditionExtensionCycleUnfinished()
            self.cycle_unfinished = temp_model.from_map(m.get('CycleUnfinished'))

        if m.get('Error') is not None:
            temp_model = main_models.UpdateAlertRuleRequestTriggerConditionExtensionError()
            self.error = temp_model.from_map(m.get('Error'))

        if m.get('InstanceErrorCount') is not None:
            temp_model = main_models.UpdateAlertRuleRequestTriggerConditionExtensionInstanceErrorCount()
            self.instance_error_count = temp_model.from_map(m.get('InstanceErrorCount'))

        if m.get('InstanceErrorPercentage') is not None:
            temp_model = main_models.UpdateAlertRuleRequestTriggerConditionExtensionInstanceErrorPercentage()
            self.instance_error_percentage = temp_model.from_map(m.get('InstanceErrorPercentage'))

        if m.get('InstanceTransferFluctuate') is not None:
            temp_model = main_models.UpdateAlertRuleRequestTriggerConditionExtensionInstanceTransferFluctuate()
            self.instance_transfer_fluctuate = temp_model.from_map(m.get('InstanceTransferFluctuate'))

        if m.get('Timeout') is not None:
            temp_model = main_models.UpdateAlertRuleRequestTriggerConditionExtensionTimeout()
            self.timeout = temp_model.from_map(m.get('Timeout'))

        if m.get('UnFinished') is not None:
            temp_model = main_models.UpdateAlertRuleRequestTriggerConditionExtensionUnFinished()
            self.un_finished = temp_model.from_map(m.get('UnFinished'))

        return self

class UpdateAlertRuleRequestTriggerConditionExtensionUnFinished(DaraModel):
    def __init__(
        self,
        un_finished_time: str = None,
    ):
        # The deadline for completion, in `hh:mm` format. Valid values for `hh`: 0 to 47. Valid values for `mm`: 0 to 59.
        self.un_finished_time = un_finished_time

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.un_finished_time is not None:
            result['UnFinishedTime'] = self.un_finished_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('UnFinishedTime') is not None:
            self.un_finished_time = m.get('UnFinishedTime')

        return self

class UpdateAlertRuleRequestTriggerConditionExtensionTimeout(DaraModel):
    def __init__(
        self,
        timeout_in_minutes: int = None,
    ):
        # The timeout period. Unit: minutes.
        self.timeout_in_minutes = timeout_in_minutes

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.timeout_in_minutes is not None:
            result['TimeoutInMinutes'] = self.timeout_in_minutes

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('TimeoutInMinutes') is not None:
            self.timeout_in_minutes = m.get('TimeoutInMinutes')

        return self

class UpdateAlertRuleRequestTriggerConditionExtensionInstanceTransferFluctuate(DaraModel):
    def __init__(
        self,
        percentage: int = None,
        trend: str = None,
    ):
        # The percentage of fluctuation in the number of transferred instances. Valid values: 1 to 100.
        self.percentage = percentage
        # The type of fluctuation in the number of transferred instances. Valid values:
        # 
        # - abs: Absolute value.
        # - increase: Increase.
        # - decrease: Decrease.
        self.trend = trend

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.percentage is not None:
            result['Percentage'] = self.percentage

        if self.trend is not None:
            result['Trend'] = self.trend

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Percentage') is not None:
            self.percentage = m.get('Percentage')

        if m.get('Trend') is not None:
            self.trend = m.get('Trend')

        return self

class UpdateAlertRuleRequestTriggerConditionExtensionInstanceErrorPercentage(DaraModel):
    def __init__(
        self,
        percentage: int = None,
    ):
        # The percentage of instances with errors. Valid values: 1 to 100.
        self.percentage = percentage

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.percentage is not None:
            result['Percentage'] = self.percentage

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Percentage') is not None:
            self.percentage = m.get('Percentage')

        return self

class UpdateAlertRuleRequestTriggerConditionExtensionInstanceErrorCount(DaraModel):
    def __init__(
        self,
        count: int = None,
    ):
        # The number of task instances with errors. Valid values: 1 to 10000.
        self.count = count

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.count is not None:
            result['Count'] = self.count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Count') is not None:
            self.count = m.get('Count')

        return self

class UpdateAlertRuleRequestTriggerConditionExtensionError(DaraModel):
    def __init__(
        self,
        auto_rerun_alert_enabled: bool = None,
        stream_task_ids: List[int] = None,
    ):
        # Specifies whether to generate an alert when an offline task is automatically rerun due to a failure.
        self.auto_rerun_alert_enabled = auto_rerun_alert_enabled
        # The IDs of the real-time computing tasks to monitor.
        self.stream_task_ids = stream_task_ids

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.auto_rerun_alert_enabled is not None:
            result['AutoRerunAlertEnabled'] = self.auto_rerun_alert_enabled

        if self.stream_task_ids is not None:
            result['StreamTaskIds'] = self.stream_task_ids

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AutoRerunAlertEnabled') is not None:
            self.auto_rerun_alert_enabled = m.get('AutoRerunAlertEnabled')

        if m.get('StreamTaskIds') is not None:
            self.stream_task_ids = m.get('StreamTaskIds')

        return self

class UpdateAlertRuleRequestTriggerConditionExtensionCycleUnfinished(DaraModel):
    def __init__(
        self,
        cycle_and_time: List[main_models.UpdateAlertRuleRequestTriggerConditionExtensionCycleUnfinishedCycleAndTime] = None,
    ):
        # The list of cycle and time configurations.
        self.cycle_and_time = cycle_and_time

    def validate(self):
        if self.cycle_and_time:
            for v1 in self.cycle_and_time:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['CycleAndTime'] = []
        if self.cycle_and_time is not None:
            for k1 in self.cycle_and_time:
                result['CycleAndTime'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.cycle_and_time = []
        if m.get('CycleAndTime') is not None:
            for k1 in m.get('CycleAndTime'):
                temp_model = main_models.UpdateAlertRuleRequestTriggerConditionExtensionCycleUnfinishedCycleAndTime()
                self.cycle_and_time.append(temp_model.from_map(k1))

        return self

class UpdateAlertRuleRequestTriggerConditionExtensionCycleUnfinishedCycleAndTime(DaraModel):
    def __init__(
        self,
        cycle_id: int = None,
        time: str = None,
    ):
        # The cycle ID. Valid values: 1 to 288.
        self.cycle_id = cycle_id
        # The deadline for completion, in `hh:mm` format. Valid values for `hh`: 0 to 47. Valid values for `mm`: 0 to 59.
        self.time = time

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cycle_id is not None:
            result['CycleId'] = self.cycle_id

        if self.time is not None:
            result['Time'] = self.time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CycleId') is not None:
            self.cycle_id = m.get('CycleId')

        if m.get('Time') is not None:
            self.time = m.get('Time')

        return self

class UpdateAlertRuleRequestNotification(DaraModel):
    def __init__(
        self,
        channels: List[str] = None,
        interval_in_minutes: int = None,
        maximum: int = None,
        receivers: List[main_models.UpdateAlertRuleRequestNotificationReceivers] = None,
        silence_end_time: str = None,
        silence_start_time: str = None,
    ):
        # The list of alert channels.
        self.channels = channels
        # The alert interval. Unit: minutes. Valid values: 5 to 10000.
        self.interval_in_minutes = interval_in_minutes
        # The maximum number of alerts per calendar day. Valid values: 1 to 10000.
        self.maximum = maximum
        # The alert recipients.
        self.receivers = receivers
        # The end time of the alert silence period. Use the 24-hour clock. Format: `HH:mm`.
        self.silence_end_time = silence_end_time
        # The start time of the alert silence period. Use the 24-hour clock. Format: `HH:mm`.
        self.silence_start_time = silence_start_time

    def validate(self):
        if self.receivers:
            for v1 in self.receivers:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.channels is not None:
            result['Channels'] = self.channels

        if self.interval_in_minutes is not None:
            result['IntervalInMinutes'] = self.interval_in_minutes

        if self.maximum is not None:
            result['Maximum'] = self.maximum

        result['Receivers'] = []
        if self.receivers is not None:
            for k1 in self.receivers:
                result['Receivers'].append(k1.to_map() if k1 else None)

        if self.silence_end_time is not None:
            result['SilenceEndTime'] = self.silence_end_time

        if self.silence_start_time is not None:
            result['SilenceStartTime'] = self.silence_start_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Channels') is not None:
            self.channels = m.get('Channels')

        if m.get('IntervalInMinutes') is not None:
            self.interval_in_minutes = m.get('IntervalInMinutes')

        if m.get('Maximum') is not None:
            self.maximum = m.get('Maximum')

        self.receivers = []
        if m.get('Receivers') is not None:
            for k1 in m.get('Receivers'):
                temp_model = main_models.UpdateAlertRuleRequestNotificationReceivers()
                self.receivers.append(temp_model.from_map(k1))

        if m.get('SilenceEndTime') is not None:
            self.silence_end_time = m.get('SilenceEndTime')

        if m.get('SilenceStartTime') is not None:
            self.silence_start_time = m.get('SilenceStartTime')

        return self

class UpdateAlertRuleRequestNotificationReceivers(DaraModel):
    def __init__(
        self,
        extension: str = None,
        receiver_type: str = None,
        receiver_values: List[str] = None,
    ):
        # The additional configuration required for the alert recipient. If ReceiverType is set to DingdingUrl, you can set this parameter to `{"atAll":true}` to mention all members.
        self.extension = extension
        # The alert recipient type. Valid values:
        # 
        # - AliUid: Alibaba Cloud UID.
        # - ShiftSchedule: Shift schedule.
        # - TaskOwner: Node owner. This value applies to custom alerting and event alerting.
        # - Owner: Owner. This value applies to baseline alerting.
        # - WebhookUrl: Custom webhook URL.
        # - DingdingUrl: DingTalk webhook URL.
        # - FeishuUrl: Lark webhook URL.
        # - WeixinUrl: WeCom webhook URL.
        self.receiver_type = receiver_type
        # The values of the alert recipients.
        self.receiver_values = receiver_values

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.extension is not None:
            result['Extension'] = self.extension

        if self.receiver_type is not None:
            result['ReceiverType'] = self.receiver_type

        if self.receiver_values is not None:
            result['ReceiverValues'] = self.receiver_values

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Extension') is not None:
            self.extension = m.get('Extension')

        if m.get('ReceiverType') is not None:
            self.receiver_type = m.get('ReceiverType')

        if m.get('ReceiverValues') is not None:
            self.receiver_values = m.get('ReceiverValues')

        return self

