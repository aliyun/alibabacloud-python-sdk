# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetAddonAlertTemplatesRequest(DaraModel):
    def __init__(
        self,
        addon_version: str = None,
        aliyun_lang: str = None,
        environment_type: str = None,
    ):
        # The version of the add-on.
        self.addon_version = addon_version
        # The language. Default value: zh. Valid values: zh, en.
        self.aliyun_lang = aliyun_lang
        # The environment.
        self.environment_type = environment_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.addon_version is not None:
            result['addonVersion'] = self.addon_version

        if self.aliyun_lang is not None:
            result['aliyunLang'] = self.aliyun_lang

        if self.environment_type is not None:
            result['environmentType'] = self.environment_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('addonVersion') is not None:
            self.addon_version = m.get('addonVersion')

        if m.get('aliyunLang') is not None:
            self.aliyun_lang = m.get('aliyunLang')

        if m.get('environmentType') is not None:
            self.environment_type = m.get('environmentType')

        return self

