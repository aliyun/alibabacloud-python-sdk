# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict, Any, List

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class UpdateMissionRequest(DaraModel):
    def __init__(
        self,
        blueprint: main_models.UpdateMissionRequestBlueprint = None,
        configuration: main_models.UpdateMissionRequestConfiguration = None,
        description: str = None,
        digital_employee_name: str = None,
        display_name: str = None,
        enabled: bool = None,
        notification: main_models.UpdateMissionRequestNotification = None,
        notification_policy: main_models.UpdateMissionRequestNotificationPolicy = None,
        variables: Dict[str, Any] = None,
    ):
        self.blueprint = blueprint
        self.configuration = configuration
        self.description = description
        # This parameter is required.
        self.digital_employee_name = digital_employee_name
        self.display_name = display_name
        self.enabled = enabled
        self.notification = notification
        self.notification_policy = notification_policy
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
            temp_model = main_models.UpdateMissionRequestBlueprint()
            self.blueprint = temp_model.from_map(m.get('blueprint'))

        if m.get('configuration') is not None:
            temp_model = main_models.UpdateMissionRequestConfiguration()
            self.configuration = temp_model.from_map(m.get('configuration'))

        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('digitalEmployeeName') is not None:
            self.digital_employee_name = m.get('digitalEmployeeName')

        if m.get('displayName') is not None:
            self.display_name = m.get('displayName')

        if m.get('enabled') is not None:
            self.enabled = m.get('enabled')

        if m.get('notification') is not None:
            temp_model = main_models.UpdateMissionRequestNotification()
            self.notification = temp_model.from_map(m.get('notification'))

        if m.get('notificationPolicy') is not None:
            temp_model = main_models.UpdateMissionRequestNotificationPolicy()
            self.notification_policy = temp_model.from_map(m.get('notificationPolicy'))

        if m.get('variables') is not None:
            self.variables = m.get('variables')

        return self

class UpdateMissionRequestNotificationPolicy(DaraModel):
    def __init__(
        self,
        hil_channels: Dict[str, List[main_models.MissionConnectorTarget]] = None,
        region: str = None,
        workspace: str = None,
    ):
        # 按小写 provider 分组的 HIL 卡片接收目标；键为 provider（如 dingtalk、slack、wecom、msteams），不是 Connector 名称。未配置时不转发 HIL 卡片。
        self.hil_channels = hil_channels
        self.region = region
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

class UpdateMissionRequestNotification(DaraModel):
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
        self.call = call
        # 按小写 provider 分组的 IM 接收目标；键为 provider（如 dingtalk、slack、wecom、msteams），不是 Connector 名称。配置目标本身不触发任务结束自动群发。
        self.connector = connector
        self.contact_group = contact_group
        self.dingtalk = dingtalk
        self.email = email
        self.feishu = feishu
        self.slack = slack
        self.sms = sms
        self.webhook = webhook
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

class UpdateMissionRequestConfiguration(DaraModel):
    def __init__(
        self,
        credits: int = None,
        custom_config: Dict[str, Any] = None,
        enable_share_token: bool = None,
        model_config: str = None,
        plan: str = None,
    ):
        self.credits = credits
        self.custom_config = custom_config
        self.enable_share_token = enable_share_token
        self.model_config = model_config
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

class UpdateMissionRequestBlueprint(DaraModel):
    def __init__(
        self,
        calendar: List[main_models.UpdateMissionRequestBlueprintCalendar] = None,
        cron: List[main_models.UpdateMissionRequestBlueprintCron] = None,
        event: List[main_models.UpdateMissionRequestBlueprintEvent] = None,
    ):
        self.calendar = calendar
        self.cron = cron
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
                temp_model = main_models.UpdateMissionRequestBlueprintCalendar()
                self.calendar.append(temp_model.from_map(k1))

        self.cron = []
        if m.get('cron') is not None:
            for k1 in m.get('cron'):
                temp_model = main_models.UpdateMissionRequestBlueprintCron()
                self.cron.append(temp_model.from_map(k1))

        self.event = []
        if m.get('event') is not None:
            for k1 in m.get('event'):
                temp_model = main_models.UpdateMissionRequestBlueprintEvent()
                self.event.append(temp_model.from_map(k1))

        return self

class UpdateMissionRequestBlueprintEvent(DaraModel):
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
        self.concurrency_policy = concurrency_policy
        self.debounce_seconds = debounce_seconds
        self.description = description
        self.display_name = display_name
        self.id = id
        self.logstore = logstore
        self.max_concurrency = max_concurrency
        self.priority = priority
        self.project = project
        self.prompt = prompt
        self.spl = spl
        self.timeout_seconds = timeout_seconds
        self.variables = variables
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

class UpdateMissionRequestBlueprintCron(DaraModel):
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
        self.concurrency_policy = concurrency_policy
        self.cron_expression = cron_expression
        self.delay = delay
        self.description = description
        self.display_name = display_name
        self.id = id
        self.priority = priority
        self.prompt = prompt
        self.run_immediately = run_immediately
        self.time_zone = time_zone
        self.timeout_seconds = timeout_seconds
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

class UpdateMissionRequestBlueprintCalendar(DaraModel):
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
        self.concurrency_policy = concurrency_policy
        self.delay = delay
        self.description = description
        self.display_name = display_name
        self.id = id
        self.priority = priority
        self.prompt = prompt
        self.rrule = rrule
        self.run_immediately = run_immediately
        self.time_zone = time_zone
        self.timeout_seconds = timeout_seconds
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

