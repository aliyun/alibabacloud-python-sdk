# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_pvtz20180101 import models as main_models
from darabonba.model import DaraModel

class UpdatePvtzGlobalAlertRequest(DaraModel):
    def __init__(
        self,
        accept_language: str = None,
        alert_config: List[main_models.UpdatePvtzGlobalAlertRequestAlertConfig] = None,
        alert_group: List[str] = None,
        client_token: str = None,
    ):
        # The supported language. Valid values:
        # - zh-CN: Chinese.
        # - en-US: English.
        # - ja: Japanese.
        self.accept_language = accept_language
        # The list of global alert notification configurations.
        self.alert_config = alert_config
        # The list of contact groups that receive alert notifications.
        self.alert_group = alert_group
        # The client token used for backend request tracking.
        self.client_token = client_token

    def validate(self):
        if self.alert_config:
            for v1 in self.alert_config:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.accept_language is not None:
            result['AcceptLanguage'] = self.accept_language

        result['AlertConfig'] = []
        if self.alert_config is not None:
            for k1 in self.alert_config:
                result['AlertConfig'].append(k1.to_map() if k1 else None)

        if self.alert_group is not None:
            result['AlertGroup'] = self.alert_group

        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AcceptLanguage') is not None:
            self.accept_language = m.get('AcceptLanguage')

        self.alert_config = []
        if m.get('AlertConfig') is not None:
            for k1 in m.get('AlertConfig'):
                temp_model = main_models.UpdatePvtzGlobalAlertRequestAlertConfig()
                self.alert_config.append(temp_model.from_map(k1))

        if m.get('AlertGroup') is not None:
            self.alert_group = m.get('AlertGroup')

        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        return self

class UpdatePvtzGlobalAlertRequestAlertConfig(DaraModel):
    def __init__(
        self,
        dingtalk_notice: bool = None,
        email_notice: bool = None,
        notice_type: str = None,
        qps_threshold: int = None,
        sms_notice: bool = None,
        threshold: int = None,
    ):
        # Specifies whether to enable DingTalk notifications. Valid values:
        # - true: Enabled.
        # - false: Disabled.
        self.dingtalk_notice = dingtalk_notice
        # Specifies whether to enable email notifications. Valid values:
        # - true: Enabled.
        # - false: Disabled.
        self.email_notice = email_notice
        # The alert event type. Valid values:
        # - resolve_success_decrease_ratio: A sudden drop in the DNS resolution success rate.
        # - resolve_qps_increase_ratio: A sudden increase in queries per second (QPS).
        # - resolve_qps_decrease_ratio: A sudden drop in QPS.
        # - resolve_rt_avg: The average DNS resolution latency exceeds the threshold.
        self.notice_type = notice_type
        # The QPS threshold.
        self.qps_threshold = qps_threshold
        # Specifies whether to enable SMS notifications. Valid values:
        # - true: Enabled.
        # - false: Disabled.
        # SMS notifications are disabled for users on the Alibaba Cloud International site.
        self.sms_notice = sms_notice
        # The alert threshold. For a sudden drop in the DNS resolution success rate or a sudden increase or drop in QPS, enter a percentage value. For the average DNS resolution latency, enter a latency value in milliseconds.
        self.threshold = threshold

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.dingtalk_notice is not None:
            result['DingtalkNotice'] = self.dingtalk_notice

        if self.email_notice is not None:
            result['EmailNotice'] = self.email_notice

        if self.notice_type is not None:
            result['NoticeType'] = self.notice_type

        if self.qps_threshold is not None:
            result['QpsThreshold'] = self.qps_threshold

        if self.sms_notice is not None:
            result['SmsNotice'] = self.sms_notice

        if self.threshold is not None:
            result['Threshold'] = self.threshold

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DingtalkNotice') is not None:
            self.dingtalk_notice = m.get('DingtalkNotice')

        if m.get('EmailNotice') is not None:
            self.email_notice = m.get('EmailNotice')

        if m.get('NoticeType') is not None:
            self.notice_type = m.get('NoticeType')

        if m.get('QpsThreshold') is not None:
            self.qps_threshold = m.get('QpsThreshold')

        if m.get('SmsNotice') is not None:
            self.sms_notice = m.get('SmsNotice')

        if m.get('Threshold') is not None:
            self.threshold = m.get('Threshold')

        return self

