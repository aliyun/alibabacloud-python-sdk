# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict, Any, List

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class CreateMissionRequest(DaraModel):
    def __init__(
        self,
        blueprint: main_models.CreateMissionRequestBlueprint = None,
        configuration: main_models.CreateMissionRequestConfiguration = None,
        description: str = None,
        digital_employee_name: str = None,
        display_name: str = None,
        enabled: bool = None,
        name: str = None,
        notification: main_models.CreateMissionRequestNotification = None,
        notification_policy: main_models.CreateMissionRequestNotificationPolicy = None,
        variables: Dict[str, Any] = None,
    ):
        # The execution blueprint of the long-term mission. You can configure Cron schedules or event triggers. Omit the calendar schedule configuration or pass an empty list.
        self.blueprint = blueprint
        # The runtime configuration of the long-term mission, including the execution plan, model parameters, and custom configurations.
        self.configuration = configuration
        # The description of the long-term mission.
        self.description = description
        # The name of the digital employee responsible for executing the long-term mission. The system verifies that the digital employee is in an available state during creation.
        # 
        # This parameter is required.
        self.digital_employee_name = digital_employee_name
        # The display name of the long-term mission in the user interface.
        self.display_name = display_name
        # The enabled status of the long-term task. When using an event-triggered blueprint, the task in the creation request must be enabled.
        self.enabled = enabled
        # The name of the long-term mission, used to identify the mission. It must start with a lowercase letter or a digit, and can contain lowercase letters, digits, hyphens, and underscores. Maximum length: 64 characters.
        # 
        # This parameter is required.
        self.name = name
        # The notification target configuration for a long-term task, including target identifiers for each channel and IM Connector receiving targets.
        self.notification = notification
        # The notification policy for the long-term task. You can associate it with the region of a workspace and set the recipients for human-in-the-loop notifications.
        self.notification_policy = notification_policy
        # The custom key-value pairs at the long-term task level. Use a JSON object with string values. You can configure workspace or project to specify the observability context.
        self.variables = variables

    def validate(self):
        if self.blueprint:
            self.blueprint.validate()
        if self.configuration:
            self.configuration.validate()
        if self.notification:
            self.notification.validate()
        if self.notification_policy:
            self.notification_policy.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.blueprint is not None:
            result['blueprint'] = self.blueprint.to_map()

        if self.configuration is not None:
            result['configuration'] = self.configuration.to_map()

        if self.description is not None:
            result['description'] = self.description

        if self.digital_employee_name is not None:
            result['digitalEmployeeName'] = self.digital_employee_name

        if self.display_name is not None:
            result['displayName'] = self.display_name

        if self.enabled is not None:
            result['enabled'] = self.enabled

        if self.name is not None:
            result['name'] = self.name

        if self.notification is not None:
            result['notification'] = self.notification.to_map()

        if self.notification_policy is not None:
            result['notificationPolicy'] = self.notification_policy.to_map()

        if self.variables is not None:
            result['variables'] = self.variables

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('blueprint') is not None:
            temp_model = main_models.CreateMissionRequestBlueprint()
            self.blueprint = temp_model.from_map(m.get('blueprint'))

        if m.get('configuration') is not None:
            temp_model = main_models.CreateMissionRequestConfiguration()
            self.configuration = temp_model.from_map(m.get('configuration'))

        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('digitalEmployeeName') is not None:
            self.digital_employee_name = m.get('digitalEmployeeName')

        if m.get('displayName') is not None:
            self.display_name = m.get('displayName')

        if m.get('enabled') is not None:
            self.enabled = m.get('enabled')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('notification') is not None:
            temp_model = main_models.CreateMissionRequestNotification()
            self.notification = temp_model.from_map(m.get('notification'))

        if m.get('notificationPolicy') is not None:
            temp_model = main_models.CreateMissionRequestNotificationPolicy()
            self.notification_policy = temp_model.from_map(m.get('notificationPolicy'))

        if m.get('variables') is not None:
            self.variables = m.get('variables')

        return self

class CreateMissionRequestNotificationPolicy(DaraModel):
    def __init__(
        self,
        hil_channels: Dict[str, List[main_models.MissionConnectorTarget]] = None,
        region: str = None,
        workspace: str = None,
    ):
        # The HIL IM notification channels.
        self.hil_channels = hil_channels
        # The region ID associated with the notification policy. This must be specified when configuring a workspace.
        self.region = region
        # The name of the observability workspace associated with the notification policy. This must be specified when configuring a region.
        self.workspace = workspace

    def validate(self):
        if self.hil_channels:
            for v1 in self.hil_channels.values():
                for v2 in v1:
                     if v2:
                        v2.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['hilChannels'] = {}
        if self.hil_channels is not None:
            for k1, v1 in self.hil_channels.items():
                l1 = []
                for k2 in v1:
                    l1.append(k2.to_map() if k2 else None)
                result['hilChannels'][k1] = l1

        if self.region is not None:
            result['region'] = self.region

        if self.workspace is not None:
            result['workspace'] = self.workspace

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.hil_channels = {}
        if m.get('hilChannels') is not None:
            for k1, v1 in m.get('hilChannels').items():
                l1 = []
                for k2 in v1:
                    temp_model = main_models.MissionConnectorTarget()
                    l1.append(temp_model.from_map(k2))
                self.hil_channels[k1] = l1

        if m.get('region') is not None:
            self.region = m.get('region')

        if m.get('workspace') is not None:
            self.workspace = m.get('workspace')

        return self

class CreateMissionRequestNotification(DaraModel):
    def __init__(
        self,
        call: List[str] = None,
        connector: Dict[str, List[main_models.MissionConnectorTarget]] = None,
        contact_group: List[str] = None,
        dingtalk: List[str] = None,
        email: List[str] = None,
        feishu: List[str] = None,
        slack: List[str] = None,
        sms: List[str] = None,
        webhook: List[str] = None,
        wechat: List[str] = None,
    ):
        # The list of voice notification targets. Omit this configuration when creating a task.
        self.call = call
        # The IM Connector notification targets.
        self.connector = connector
        # The list of contact group notification targets. Omit this configuration when creating a task.
        self.contact_group = contact_group
        # The list of notification targets for the DingTalk channel.
        self.dingtalk = dingtalk
        # The list of notification targets for the email channel.
        self.email = email
        # The list of notification targets for the Lark channel.
        self.feishu = feishu
        # The list of notification targets for the Slack channel.
        self.slack = slack
        # The list of notification targets for the text message channel.
        self.sms = sms
        # The list of notification targets for the webhook channel.
        self.webhook = webhook
        # The list of notification targets for the WeCom channel.
        self.wechat = wechat

    def validate(self):
        if self.connector:
            for v1 in self.connector.values():
                for v2 in v1:
                     if v2:
                        v2.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.call is not None:
            result['call'] = self.call

        result['connector'] = {}
        if self.connector is not None:
            for k1, v1 in self.connector.items():
                l1 = []
                for k2 in v1:
                    l1.append(k2.to_map() if k2 else None)
                result['connector'][k1] = l1

        if self.contact_group is not None:
            result['contactGroup'] = self.contact_group

        if self.dingtalk is not None:
            result['dingtalk'] = self.dingtalk

        if self.email is not None:
            result['email'] = self.email

        if self.feishu is not None:
            result['feishu'] = self.feishu

        if self.slack is not None:
            result['slack'] = self.slack

        if self.sms is not None:
            result['sms'] = self.sms

        if self.webhook is not None:
            result['webhook'] = self.webhook

        if self.wechat is not None:
            result['wechat'] = self.wechat

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('call') is not None:
            self.call = m.get('call')

        self.connector = {}
        if m.get('connector') is not None:
            for k1, v1 in m.get('connector').items():
                l1 = []
                for k2 in v1:
                    temp_model = main_models.MissionConnectorTarget()
                    l1.append(temp_model.from_map(k2))
                self.connector[k1] = l1

        if m.get('contactGroup') is not None:
            self.contact_group = m.get('contactGroup')

        if m.get('dingtalk') is not None:
            self.dingtalk = m.get('dingtalk')

        if m.get('email') is not None:
            self.email = m.get('email')

        if m.get('feishu') is not None:
            self.feishu = m.get('feishu')

        if m.get('slack') is not None:
            self.slack = m.get('slack')

        if m.get('sms') is not None:
            self.sms = m.get('sms')

        if m.get('webhook') is not None:
            self.webhook = m.get('webhook')

        if m.get('wechat') is not None:
            self.wechat = m.get('wechat')

        return self

class CreateMissionRequestConfiguration(DaraModel):
    def __init__(
        self,
        credits: int = None,
        custom_config: Dict[str, Any] = None,
        enable_share_token: bool = None,
        model_config: str = None,
        plan: str = None,
    ):
        # The reserved credit quota configuration. The entered integer will be saved.
        self.credits = credits
        # The user-defined runtime configuration. Pass a JSON object with string values. The system saves the configuration content.
        self.custom_config = custom_config
        # Specifies whether to enable a login-free sharing link for task report artifacts.
        self.enable_share_token = enable_share_token
        # The JSON string for model configuration. When specifying a model, provide both provider and modelId. Alternatively, you can provide only inference parameters such as temperature.
        self.model_config = model_config
        # The plan description that guides task execution. Markdown is supported. If not empty, provide 256 to 40,960 bytes.
        self.plan = plan

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.credits is not None:
            result['credits'] = self.credits

        if self.custom_config is not None:
            result['customConfig'] = self.custom_config

        if self.enable_share_token is not None:
            result['enableShareToken'] = self.enable_share_token

        if self.model_config is not None:
            result['modelConfig'] = self.model_config

        if self.plan is not None:
            result['plan'] = self.plan

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('credits') is not None:
            self.credits = m.get('credits')

        if m.get('customConfig') is not None:
            self.custom_config = m.get('customConfig')

        if m.get('enableShareToken') is not None:
            self.enable_share_token = m.get('enableShareToken')

        if m.get('modelConfig') is not None:
            self.model_config = m.get('modelConfig')

        if m.get('plan') is not None:
            self.plan = m.get('plan')

        return self

class CreateMissionRequestBlueprint(DaraModel):
    def __init__(
        self,
        calendar: List[main_models.CreateMissionRequestBlueprintCalendar] = None,
        cron: List[main_models.CreateMissionRequestBlueprintCron] = None,
        event: List[main_models.CreateMissionRequestBlueprintEvent] = None,
    ):
        # The reserved list of calendar schedule blueprints. When creating a mission, omit this field or pass an empty list. Non-empty lists will be rejected. Sub-field examples are provided to demonstrate the format of the reserved model.
        self.calendar = calendar
        # The list of execution blueprints triggered by Cron expressions.
        self.cron = cron
        # The list of execution blueprints triggered by events from an observability workspace or logstore.
        self.event = event

    def validate(self):
        if self.calendar:
            for v1 in self.calendar:
                 if v1:
                    v1.validate()
        if self.cron:
            for v1 in self.cron:
                 if v1:
                    v1.validate()
        if self.event:
            for v1 in self.event:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['calendar'] = []
        if self.calendar is not None:
            for k1 in self.calendar:
                result['calendar'].append(k1.to_map() if k1 else None)

        result['cron'] = []
        if self.cron is not None:
            for k1 in self.cron:
                result['cron'].append(k1.to_map() if k1 else None)

        result['event'] = []
        if self.event is not None:
            for k1 in self.event:
                result['event'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.calendar = []
        if m.get('calendar') is not None:
            for k1 in m.get('calendar'):
                temp_model = main_models.CreateMissionRequestBlueprintCalendar()
                self.calendar.append(temp_model.from_map(k1))

        self.cron = []
        if m.get('cron') is not None:
            for k1 in m.get('cron'):
                temp_model = main_models.CreateMissionRequestBlueprintCron()
                self.cron.append(temp_model.from_map(k1))

        self.event = []
        if m.get('event') is not None:
            for k1 in m.get('event'):
                temp_model = main_models.CreateMissionRequestBlueprintEvent()
                self.event.append(temp_model.from_map(k1))

        return self

class CreateMissionRequestBlueprintEvent(DaraModel):
    def __init__(
        self,
        concurrency_policy: str = None,
        debounce_seconds: int = None,
        description: str = None,
        display_name: str = None,
        id: str = None,
        logstore: str = None,
        max_concurrency: int = None,
        priority: int = None,
        project: str = None,
        prompt: str = None,
        spl: str = None,
        timeout_seconds: int = None,
        variables: Dict[str, Any] = None,
        workspace: str = None,
    ):
        # The concurrency control policy for event triggers. skip indicates skipping the current trigger when maxConcurrency is reached.
        self.concurrency_policy = concurrency_policy
        # The waiting time to aggregate subsequent events after the first event enters the pending state, in seconds.
        self.debounce_seconds = debounce_seconds
        # The description of the event blueprint.
        self.description = description
        # The display name of the event blueprint.
        self.display_name = display_name
        # The unique identifier of the event blueprint in the current mission.
        self.id = id
        # The name of the Simple Log Service Logstore that serves as the event source. Specify this parameter together with project.
        self.logstore = logstore
        # The maximum number of tasks allowed to execute concurrently for the same event blueprint.
        self.max_concurrency = max_concurrency
        # The scheduling priority of the event task.
        self.priority = priority
        # The name of the Simple Log Service project to which the event source logstore belongs. Specify this parameter together with logstore.
        self.project = project
        # The execution instruction passed to the digital employee after the event is triggered.
        self.prompt = prompt
        # The SPL filter expression executed before event forwarding. It must start with an asterisk (*), and you can use pipes to add filter conditions. If left empty, all events are forwarded.
        self.spl = spl
        # The task execution timeout setting, in seconds. Valid values: 60 to 7200. For manual triggers, this value is used to calculate the time window for checking incomplete tasks.
        self.timeout_seconds = timeout_seconds
        # The custom key-value pairs passed to the event blueprint task. Use a JSON object with string values.
        self.variables = variables
        # The name of the observability workspace for the event source. If project and logstore are not specified, provide workspace.
        self.workspace = workspace

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.concurrency_policy is not None:
            result['concurrencyPolicy'] = self.concurrency_policy

        if self.debounce_seconds is not None:
            result['debounceSeconds'] = self.debounce_seconds

        if self.description is not None:
            result['description'] = self.description

        if self.display_name is not None:
            result['displayName'] = self.display_name

        if self.id is not None:
            result['id'] = self.id

        if self.logstore is not None:
            result['logstore'] = self.logstore

        if self.max_concurrency is not None:
            result['maxConcurrency'] = self.max_concurrency

        if self.priority is not None:
            result['priority'] = self.priority

        if self.project is not None:
            result['project'] = self.project

        if self.prompt is not None:
            result['prompt'] = self.prompt

        if self.spl is not None:
            result['spl'] = self.spl

        if self.timeout_seconds is not None:
            result['timeoutSeconds'] = self.timeout_seconds

        if self.variables is not None:
            result['variables'] = self.variables

        if self.workspace is not None:
            result['workspace'] = self.workspace

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('concurrencyPolicy') is not None:
            self.concurrency_policy = m.get('concurrencyPolicy')

        if m.get('debounceSeconds') is not None:
            self.debounce_seconds = m.get('debounceSeconds')

        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('displayName') is not None:
            self.display_name = m.get('displayName')

        if m.get('id') is not None:
            self.id = m.get('id')

        if m.get('logstore') is not None:
            self.logstore = m.get('logstore')

        if m.get('maxConcurrency') is not None:
            self.max_concurrency = m.get('maxConcurrency')

        if m.get('priority') is not None:
            self.priority = m.get('priority')

        if m.get('project') is not None:
            self.project = m.get('project')

        if m.get('prompt') is not None:
            self.prompt = m.get('prompt')

        if m.get('spl') is not None:
            self.spl = m.get('spl')

        if m.get('timeoutSeconds') is not None:
            self.timeout_seconds = m.get('timeoutSeconds')

        if m.get('variables') is not None:
            self.variables = m.get('variables')

        if m.get('workspace') is not None:
            self.workspace = m.get('workspace')

        return self

class CreateMissionRequestBlueprintCron(DaraModel):
    def __init__(
        self,
        concurrency_policy: str = None,
        cron_expression: str = None,
        delay: int = None,
        description: str = None,
        display_name: str = None,
        id: str = None,
        priority: int = None,
        prompt: str = None,
        run_immediately: bool = None,
        time_zone: str = None,
        timeout_seconds: int = None,
        variables: Dict[str, Any] = None,
    ):
        # The processing policy when the previous run is still executing upon a Cron trigger. skip indicates skipping the current run, and queue indicates queuing the current run.
        self.concurrency_policy = concurrency_policy
        # The Cron expression that controls the trigger time.
        self.cron_expression = cron_expression
        # The additional waiting time from the scheduled trigger time, in seconds.
        self.delay = delay
        # The description of the Cron blueprint.
        self.description = description
        # The display name of the Cron blueprint.
        self.display_name = display_name
        # The unique identifier of the Cron blueprint in the current mission.
        self.id = id
        # The scheduling priority of the Cron task.
        self.priority = priority
        # The execution instruction passed to the digital employee after the scheduled trigger.
        self.prompt = prompt
        # Specifies whether the Cron schedule requests an immediate execution.
        self.run_immediately = run_immediately
        # The UTC offset used to interpret the Cron expression, in the format of ±HHMM.
        self.time_zone = time_zone
        # The execution timeout setting for a single Cron task, in seconds. Valid values: 60 to 7200.
        self.timeout_seconds = timeout_seconds
        # The custom key-value pairs passed to the Cron blueprint task. Use a JSON object with string values.
        self.variables = variables

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.concurrency_policy is not None:
            result['concurrencyPolicy'] = self.concurrency_policy

        if self.cron_expression is not None:
            result['cronExpression'] = self.cron_expression

        if self.delay is not None:
            result['delay'] = self.delay

        if self.description is not None:
            result['description'] = self.description

        if self.display_name is not None:
            result['displayName'] = self.display_name

        if self.id is not None:
            result['id'] = self.id

        if self.priority is not None:
            result['priority'] = self.priority

        if self.prompt is not None:
            result['prompt'] = self.prompt

        if self.run_immediately is not None:
            result['runImmediately'] = self.run_immediately

        if self.time_zone is not None:
            result['timeZone'] = self.time_zone

        if self.timeout_seconds is not None:
            result['timeoutSeconds'] = self.timeout_seconds

        if self.variables is not None:
            result['variables'] = self.variables

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('concurrencyPolicy') is not None:
            self.concurrency_policy = m.get('concurrencyPolicy')

        if m.get('cronExpression') is not None:
            self.cron_expression = m.get('cronExpression')

        if m.get('delay') is not None:
            self.delay = m.get('delay')

        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('displayName') is not None:
            self.display_name = m.get('displayName')

        if m.get('id') is not None:
            self.id = m.get('id')

        if m.get('priority') is not None:
            self.priority = m.get('priority')

        if m.get('prompt') is not None:
            self.prompt = m.get('prompt')

        if m.get('runImmediately') is not None:
            self.run_immediately = m.get('runImmediately')

        if m.get('timeZone') is not None:
            self.time_zone = m.get('timeZone')

        if m.get('timeoutSeconds') is not None:
            self.timeout_seconds = m.get('timeoutSeconds')

        if m.get('variables') is not None:
            self.variables = m.get('variables')

        return self

class CreateMissionRequestBlueprintCalendar(DaraModel):
    def __init__(
        self,
        concurrency_policy: str = None,
        delay: int = None,
        description: str = None,
        display_name: str = None,
        id: str = None,
        priority: int = None,
        prompt: str = None,
        rrule: str = None,
        run_immediately: bool = None,
        time_zone: str = None,
        timeout_seconds: int = None,
        variables: Dict[str, Any] = None,
    ):
        # The concurrent execution policy of the calendar blueprint. Reserved field. Omit calendar when creating a task.
        self.concurrency_policy = concurrency_policy
        # The trigger delay for the calendar schedule. Reserved field. Omit calendar when creating a task.
        self.delay = delay
        # The description of the calendar blueprint. Reserved field. Omit calendar when creating a task.
        self.description = description
        # The display name of the calendar blueprint. Reserved field. Omit calendar when creating a task.
        self.display_name = display_name
        # The identifier of the calendar blueprint. Reserved field. Omit calendar when creating a task.
        self.id = id
        # The scheduling priority of the calendar blueprint. Reserved field. Omit calendar when creating a task.
        self.priority = priority
        # The execution instruction intended for the digital employee upon a calendar trigger. Reserved field. Omit calendar when creating a task.
        self.prompt = prompt
        # The recurrence rule expression for the calendar schedule. Reserved field. Omit calendar when creating a task.
        self.rrule = rrule
        # The immediate trigger flag for the calendar schedule. Reserved field. Omit calendar when creating a task.
        self.run_immediately = run_immediately
        # The time zone for the calendar schedule. Reserved field. Omit calendar when creating a task.
        self.time_zone = time_zone
        # The task timeout setting for the calendar blueprint, in seconds. Reserved field. Omit calendar when creating a task.
        self.timeout_seconds = timeout_seconds
        # The task variables for the calendar blueprint. Reserved field. Omit calendar when creating a task.
        self.variables = variables

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.concurrency_policy is not None:
            result['concurrencyPolicy'] = self.concurrency_policy

        if self.delay is not None:
            result['delay'] = self.delay

        if self.description is not None:
            result['description'] = self.description

        if self.display_name is not None:
            result['displayName'] = self.display_name

        if self.id is not None:
            result['id'] = self.id

        if self.priority is not None:
            result['priority'] = self.priority

        if self.prompt is not None:
            result['prompt'] = self.prompt

        if self.rrule is not None:
            result['rrule'] = self.rrule

        if self.run_immediately is not None:
            result['runImmediately'] = self.run_immediately

        if self.time_zone is not None:
            result['timeZone'] = self.time_zone

        if self.timeout_seconds is not None:
            result['timeoutSeconds'] = self.timeout_seconds

        if self.variables is not None:
            result['variables'] = self.variables

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('concurrencyPolicy') is not None:
            self.concurrency_policy = m.get('concurrencyPolicy')

        if m.get('delay') is not None:
            self.delay = m.get('delay')

        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('displayName') is not None:
            self.display_name = m.get('displayName')

        if m.get('id') is not None:
            self.id = m.get('id')

        if m.get('priority') is not None:
            self.priority = m.get('priority')

        if m.get('prompt') is not None:
            self.prompt = m.get('prompt')

        if m.get('rrule') is not None:
            self.rrule = m.get('rrule')

        if m.get('runImmediately') is not None:
            self.run_immediately = m.get('runImmediately')

        if m.get('timeZone') is not None:
            self.time_zone = m.get('timeZone')

        if m.get('timeoutSeconds') is not None:
            self.timeout_seconds = m.get('timeoutSeconds')

        if m.get('variables') is not None:
            self.variables = m.get('variables')

        return self

