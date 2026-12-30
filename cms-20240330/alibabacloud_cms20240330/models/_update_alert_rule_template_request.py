# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class UpdateAlertRuleTemplateRequest(DaraModel):
    def __init__(
        self,
        body: str = None,
        lang: str = None,
        template_body: main_models.AlertRuleTemplateBody = None,
        uuid: str = None,
    ):
        # The flat request body.
        self.body = body
        # The business source (monitoring type). Valid values:
        # - CI: CloudInsight.
        # - CMS_ENT: Hybrid Cloud Monitoring.
        self.lang = lang
        # The structured request body.
        self.template_body = template_body
        # The unique identifier of the custom alert rule template to update. If uuid is also provided in the request body, the value of this query parameter takes precedence.
        self.uuid = uuid

    def validate(self):
        if self.template_body:
            self.template_body.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.body is not None:
            result['body'] = self.body

        if self.lang is not None:
            result['lang'] = self.lang

        if self.template_body is not None:
            result['templateBody'] = self.template_body.to_map()

        if self.uuid is not None:
            result['uuid'] = self.uuid

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('body') is not None:
            self.body = m.get('body')

        if m.get('lang') is not None:
            self.lang = m.get('lang')

        if m.get('templateBody') is not None:
            temp_model = main_models.AlertRuleTemplateBody()
            self.template_body = temp_model.from_map(m.get('templateBody'))

        if m.get('uuid') is not None:
            self.uuid = m.get('uuid')

        return self

