# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateCloudGtmInstanceConfigAlertShrinkRequest(DaraModel):
    def __init__(
        self,
        accept_language: str = None,
        alert_config_shrink: str = None,
        alert_group_shrink: str = None,
        alert_mode: str = None,
        client_token: str = None,
        config_id: str = None,
        instance_id: str = None,
    ):
        # The language of the response. Valid values:
        # 
        # - zh-CN: Chinese.
        # - en-US: English.
        self.accept_language = accept_language
        # The list of alert configurations.
        self.alert_config_shrink = alert_config_shrink
        # The list of alert notification groups.
        self.alert_group_shrink = alert_group_shrink
        # The alert configuration mode of the instance. Valid values:
        # 
        # - global: Inherits the instance alert configuration. The instance uses the instance alert configuration.
        # 
        # - instance_config: Uses a custom alert configuration.
        self.alert_mode = alert_mode
        # The client token that is used to ensure the idempotence of the request. You can use the client to generate the token. Make sure that the token is unique among different requests. The token can contain a maximum of 64 ASCII characters.
        self.client_token = client_token
        # The ID of the domain name instance configuration. You can configure both A and AAAA records for the same access domain name and GTM instance. In this case, two domain name instance configurations are generated for the GTM instance. The ConfigId uniquely identifies a domain name instance configuration.
        self.config_id = config_id
        # The ID of the Global Traffic Manager (GTM) 3.0 instance.
        self.instance_id = instance_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.accept_language is not None:
            result['AcceptLanguage'] = self.accept_language

        if self.alert_config_shrink is not None:
            result['AlertConfig'] = self.alert_config_shrink

        if self.alert_group_shrink is not None:
            result['AlertGroup'] = self.alert_group_shrink

        if self.alert_mode is not None:
            result['AlertMode'] = self.alert_mode

        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.config_id is not None:
            result['ConfigId'] = self.config_id

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AcceptLanguage') is not None:
            self.accept_language = m.get('AcceptLanguage')

        if m.get('AlertConfig') is not None:
            self.alert_config_shrink = m.get('AlertConfig')

        if m.get('AlertGroup') is not None:
            self.alert_group_shrink = m.get('AlertGroup')

        if m.get('AlertMode') is not None:
            self.alert_mode = m.get('AlertMode')

        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('ConfigId') is not None:
            self.config_id = m.get('ConfigId')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        return self

