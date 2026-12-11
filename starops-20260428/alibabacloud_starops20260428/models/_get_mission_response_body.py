# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict, Any, List

from alibabacloud_starops20260428 import models as main_models
from darabonba.model import DaraModel

class GetMissionResponseBody(DaraModel):
    def __init__(
        self,
        blueprint: main_models.GetMissionResponseBodyBlueprint = None,
        configuration: main_models.GetMissionResponseBodyConfiguration = None,
        create_time: str = None,
        description: str = None,
        digital_employee_name: str = None,
        display_name: str = None,
        enabled: bool = None,
        name: str = None,
        notification: main_models.GetMissionResponseBodyNotification = None,
        notification_policy: main_models.GetMissionResponseBodyNotificationPolicy = None,
        request_id: str = None,
        update_time: str = None,
        variables: Dict[str, Any] = None,
    ):
        # The blueprint scheduling configuration of the mission. Currently, cron (scheduled) and event (event-triggered) types are supported. The calendar type is not supported. The total number of blueprints under a single mission cannot exceed 10.
        self.blueprint = blueprint
        # The runtime configuration of the mission.
        self.configuration = configuration
        # The creation time of the mission in ISO 8601 UTC format (YYYY-MM-DDTHH:mm:ssZ).
        # 
        # Use the UTC time format: yyyy-MM-ddTHH:mmZ
        self.create_time = create_time
        # The description of the mission.
        self.description = description
        # The name of the associated digital employee.
        self.digital_employee_name = digital_employee_name
        # The display name of the mission.
        self.display_name = display_name
        # Indicates whether the mission is enabled.
        self.enabled = enabled
        # The name of the mission. The name can contain lowercase letters, digits, hyphens (-), and underscores (_). It must start with a lowercase letter or a digit and cannot exceed 64 characters in length.
        self.name = name
        # The task notification configuration of the mission, including the list of CloudMonitor notification recipient IDs (the total number of recipients excluding connectors cannot exceed 10) and the IM connector receiving targets.
        self.notification = notification
        # The notification policy configuration for the mission, including the event routing region, workspace, and human-in-the-loop (HIL) notification channels.
        self.notification_policy = notification_policy
        # The request ID.
        self.request_id = request_id
        # The last update time of the mission in ISO 8601 UTC format (YYYY-MM-DDTHH:mm:ssZ).
        # 
        # Use the UTC time format: yyyy-MM-ddTHH:mmZ
        self.update_time = update_time
        # The custom variable key-value pairs at the mission level. This is a JSON object where the values are strings.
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

        if self.create_time is not None:
            result['createTime'] = self.create_time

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

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.update_time is not None:
            result['updateTime'] = self.update_time

        if self.variables is not None:
            result['variables'] = self.variables

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('blueprint') is not None:
            temp_model = main_models.GetMissionResponseBodyBlueprint()
            self.blueprint = temp_model.from_map(m.get('blueprint'))

        if m.get('configuration') is not None:
            temp_model = main_models.GetMissionResponseBodyConfiguration()
            self.configuration = temp_model.from_map(m.get('configuration'))

        if m.get('createTime') is not None:
            self.create_time = m.get('createTime')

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
            temp_model = main_models.GetMissionResponseBodyNotification()
            self.notification = temp_model.from_map(m.get('notification'))

        if m.get('notificationPolicy') is not None:
            temp_model = main_models.GetMissionResponseBodyNotificationPolicy()
            self.notification_policy = temp_model.from_map(m.get('notificationPolicy'))

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('updateTime') is not None:
            self.update_time = m.get('updateTime')

        if m.get('variables') is not None:
            self.variables = m.get('variables')

        return self

class GetMissionResponseBodyNotificationPolicy(DaraModel):
    def __init__(
        self,
        hil_channels: Dict[str, List[main_models.MissionConnectorTarget]] = None,
        region: str = None,
        workspace: str = None,
    ):
        # The mapping of human-in-the-loop (HIL) interactive card recipients grouped by IM platform identifier. The identifiers are in lowercase and support dingtalk, feishu, lark, wecom, slack, and msteams.
        self.hil_channels = hil_channels
        # The ID of the region associated with the notification policy. You must specify this parameter together with workspace.
        self.region = region
        # The name of the observability workspace associated with the notification policy. You must specify this parameter together with region.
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

class GetMissionResponseBodyNotification(DaraModel):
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
        # Reserved field. This field is not currently supported. The voice call notification channel is disabled. Do not use this field.
        self.call = call
        # The notification receiving target mapping grouped by IM platform identifier. The identifier is in lowercase and supports dingtalk, feishu, lark, wecom, slack, and msteams.
        self.connector = connector
        # Reserved field. This field is not currently supported. The contact group notification channel is not active. Do not use this field.
        self.contact_group = contact_group
        # The list of CloudMonitor DingTalk chatbot IDs.
        self.dingtalk = dingtalk
        # The list of CloudMonitor contact IDs. Each contact must have an email address configured.
        self.email = email
        # The list of CloudMonitor Lark chatbot IDs.
        self.feishu = feishu
        # The list of CloudMonitor Slack chatbot IDs.
        self.slack = slack
        # The list of CloudMonitor contact IDs. Each contact must have a phone number configured.
        self.sms = sms
        # The list of CloudMonitor custom alert webhook IDs.
        self.webhook = webhook
        # The list of CloudMonitor WeCom chatbot IDs.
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

class GetMissionResponseBodyConfiguration(DaraModel):
    def __init__(
        self,
        credits: int = None,
        custom_config: Dict[str, Any] = None,
        enable_share_token: bool = None,
        model_config: str = None,
        plan: str = None,
    ):
        # Reserved field. Not currently supported. The maximum credit quota for the mission. Currently, this value is only saved and echoed back, and does not trigger quota interception. Do not rely on this field.
        self.credits = credits
        # The user-defined extended configuration key-value pairs. The value is a JSON object where values only support strings. The platform only persistently saves and echoes back the configuration without parsing the specific content.
        self.custom_config = custom_config
        # Specifies whether to enable login-free share links for task report artifacts.
        self.enable_share_token = enable_share_token
        # The JSON string for model configuration. It supports specifying provider and modelId (which must be provided in pairs), as well as inference parameters such as temperature, maxTokens, contextWindow, enableThinking, thinkingBudget, preserveThinking, and reasoningEffort.
        self.model_config = model_config
        # The execution plan description of the mission in Markdown text. This parameter is optional and is used to guide task execution after configuration. If it is not empty, the length must be 256 to 40,960 bytes.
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

class GetMissionResponseBodyBlueprint(DaraModel):
    def __init__(
        self,
        calendar: List[main_models.GetMissionResponseBodyBlueprintCalendar] = None,
        cron: List[main_models.GetMissionResponseBodyBlueprintCron] = None,
        event: List[main_models.GetMissionResponseBodyBlueprintEvent] = None,
    ):
        # Reserved field. Not currently supported. The list of calendar-based scheduled blueprints. Do not use this field.
        self.calendar = calendar
        # The list of cron timed scheduling blueprints.
        self.cron = cron
        # The list of event-triggered blueprints based on log or workspace events.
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
                temp_model = main_models.GetMissionResponseBodyBlueprintCalendar()
                self.calendar.append(temp_model.from_map(k1))

        self.cron = []
        if m.get('cron') is not None:
            for k1 in m.get('cron'):
                temp_model = main_models.GetMissionResponseBodyBlueprintCron()
                self.cron.append(temp_model.from_map(k1))

        self.event = []
        if m.get('event') is not None:
            for k1 in m.get('event'):
                temp_model = main_models.GetMissionResponseBodyBlueprintEvent()
                self.event.append(temp_model.from_map(k1))

        return self

class GetMissionResponseBodyBlueprintEvent(DaraModel):
    def __init__(
        self,
        concurrency_policy: str = None,
        debounce_seconds: int = None,
        description: str = None,
        display_name: str = None,
        enabled: bool = None,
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
        # The concurrent execution control policy for event triggers. Settings:
        # - skip: skips the current trigger if the number of nodes in concurrent execution reaches maxConcurrency.
        # - queue: does not queue the node currently and will execute as a direct trigger.
        # Default value: skip.
        self.concurrency_policy = concurrency_policy
        # The event aggregation debounce time window in seconds. Valid values: 60 to 3600. Default value: 300.
        self.debounce_seconds = debounce_seconds
        # The description of the blueprint. The length cannot exceed 512 characters.
        self.description = description
        # The display name of the blueprint. The length cannot exceed 255 characters.
        self.display_name = display_name
        # Specifies whether the blueprint is enabled.
        self.enabled = enabled
        # The unique identifier of the blueprint. It must be unique within the current mission and be 1 to 64 characters in length.
        self.id = id
        # The name of the Simple Log Service (SLS) Logstore to which the event source belongs. This parameter must be specified together with project.
        self.logstore = logstore
        # The maximum number of concurrent event-triggered tasks. Valid values: 1 to 100. Default value: 1.
        self.max_concurrency = max_concurrency
        # The task scheduling priority. Valid values: 1 to 10. A larger value indicates a higher priority. Default value: 1.
        self.priority = priority
        # The name of the Simple Log Service (SLS) project to which the event source belongs. This parameter must be specified together with logstore.
        self.project = project
        # The execution instruction (prompt) passed to the digital employee when the task is triggered. The length cannot exceed 65,536 characters.
        self.prompt = prompt
        # The SPL statement for event filtering. It must start with an asterisk (*) and use pipe filtering (for example, * | where level = \"ERROR\"). If this parameter is left empty, all events are forwarded.
        self.spl = spl
        # The task timeout period in seconds. Valid values: 60 to 7200. Default value: 3600. Automatic event triggers do not currently enforce timeout cancellation based on this value. It is only used to check the time window for incomplete tasks when manually triggered through RunMissionTask.
        self.timeout_seconds = timeout_seconds
        # The custom variable key-value pairs passed to the blueprint task. The value is a JSON object where values are strings.
        self.variables = variables
        # The name of the observable workspace to which the listened events belong. You can specify this parameter alone or in combination with project or logstore.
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

        if self.enabled is not None:
            result['enabled'] = self.enabled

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

        if m.get('enabled') is not None:
            self.enabled = m.get('enabled')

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

class GetMissionResponseBodyBlueprintCron(DaraModel):
    def __init__(
        self,
        concurrency_policy: str = None,
        cron_expression: str = None,
        delay: int = None,
        description: str = None,
        display_name: str = None,
        enabled: bool = None,
        id: str = None,
        priority: int = None,
        prompt: str = None,
        run_immediately: bool = None,
        time_zone: str = None,
        timeout_seconds: int = None,
        variables: Dict[str, Any] = None,
    ):
        # The concurrent execution policy. Valid values:
        # - skip: Skips the current trigger if the previous task is not completed.
        # - queue: Queues the task for execution.
        # Default value: skip.
        self.concurrency_policy = concurrency_policy
        # The standard cron expression. The minimum trigger interval is 5 minutes, and the length cannot exceed 256 characters.
        self.cron_expression = cron_expression
        # The trigger delay time in seconds. Valid values: 0 to 86400. Default value: 0.
        self.delay = delay
        # The description of the blueprint. The length cannot exceed 512 characters.
        self.description = description
        # The display name of the blueprint. The length cannot exceed 255 characters.
        self.display_name = display_name
        # Specifies whether the blueprint is enabled.
        self.enabled = enabled
        # The unique identifier of the blueprint. It must be unique within the current mission and be 1 to 64 characters in length.
        self.id = id
        # The task scheduling priority. Valid values: 1 to 10. A larger value indicates a higher priority. Default value: 1.
        self.priority = priority
        # The execution instruction (prompt) passed to the digital employee when the task is triggered. The length cannot exceed 65,536 characters.
        self.prompt = prompt
        # Reserved field. Not currently supported. Specifies whether to trigger execution immediately after creation or enabling. Do not use this field.
        self.run_immediately = run_immediately
        # The scheduling time zone in the ±HHMM format. Default value: +0800.
        self.time_zone = time_zone
        # The timeout period for a single task execution in seconds. Valid values: 60 to 7200. Default value: 3600.
        self.timeout_seconds = timeout_seconds
        # The custom variable key-value pairs passed to the blueprint task. The value is a JSON object where values are strings.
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

        if self.enabled is not None:
            result['enabled'] = self.enabled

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

        if m.get('enabled') is not None:
            self.enabled = m.get('enabled')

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

class GetMissionResponseBodyBlueprintCalendar(DaraModel):
    def __init__(
        self,
        concurrency_policy: str = None,
        delay: int = None,
        description: str = None,
        display_name: str = None,
        enabled: bool = None,
        id: str = None,
        priority: int = None,
        prompt: str = None,
        rrule: str = None,
        run_immediately: bool = None,
        time_zone: str = None,
        timeout_seconds: int = None,
        variables: Dict[str, Any] = None,
    ):
        # (Reserved field. Not currently supported.) The concurrent execution policy. Valid values:
        # - skip: Skips the current trigger if the previous task is not completed.
        # - queue: Queues the task for execution.
        # Default value: skip.
        self.concurrency_policy = concurrency_policy
        # (Reserved field. Not currently supported.) The trigger delay time in seconds. Valid values: 0 to 86400. Default value: 0.
        self.delay = delay
        # (Reserved field. Not currently supported.) The description of the blueprint. The length cannot exceed 512 characters.
        self.description = description
        # (Reserved field. Not currently supported.) The display name of the blueprint. The length cannot exceed 255 characters.
        self.display_name = display_name
        # (Reserved field. Not currently supported.) Specifies whether the blueprint is enabled.
        self.enabled = enabled
        # (Reserved field. Not currently supported.) The unique identifier of the blueprint. It must be unique within the current mission and be 1 to 64 characters in length.
        self.id = id
        # (Reserved field. Not currently supported.) The task scheduling priority. Valid values: 1 to 10. A larger value indicates a higher priority. Default value: 1.
        self.priority = priority
        # (Reserved field. Not currently supported.) The execution instruction (prompt) passed to the digital employee when the task is triggered. The length cannot exceed 65,536 characters.
        self.prompt = prompt
        # (Reserved field. Not currently supported.) The iCalendar RRULE recurrence rule expression that complies with RFC 5545. The length cannot exceed 1,024 characters.
        self.rrule = rrule
        # (Reserved field. Not currently supported.) Specifies whether to trigger execution immediately after creation or enabling. Do not use this field.
        self.run_immediately = run_immediately
        # (Reserved field. Not currently supported.) The scheduling time zone in the ±HHMM format. Default value: +0800.
        self.time_zone = time_zone
        # (Reserved field. Not currently supported.) The timeout period for a single task execution in seconds. Valid values: 60 to 7200. Default value: 3600.
        self.timeout_seconds = timeout_seconds
        # (Reserved field. Not currently supported.) The custom variable key-value pairs passed to the blueprint task. The value is a JSON object where values are strings.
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

        if self.enabled is not None:
            result['enabled'] = self.enabled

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

        if m.get('enabled') is not None:
            self.enabled = m.get('enabled')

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

