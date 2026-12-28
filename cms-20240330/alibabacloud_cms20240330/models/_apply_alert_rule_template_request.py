# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ApplyAlertRuleTemplateRequest(DaraModel):
    def __init__(
        self,
        async_: str = None,
        biz_type: str = None,
        body: str = None,
        lang: str = None,
        source_type: str = None,
        uuid: str = None,
        workspace: str = None,
    ):
        # Specifies whether to execute the task in the background. A value of `true` indicates that the task is submitted for background execution and the initial processing result is returned immediately. A value of `false` indicates synchronous execution and returns the current processing result. Default value: `false`.
        self.async_ = async_
        # The call source for delivering the alert rule. For example, `health` indicates the health business.
        self.biz_type = biz_type
        # The location and filtering conditions for the Runbook template, provided as a JSON string. `runbookSetName` is the required rule set name, and `runbookDomain` is the domain of the rule set. You can use `runbookTemplateName` and `runbookRuleName` to filter templates or rules. To specify multiple rules, use `runbookRuleNameList`. A single rule name takes precedence over the list.
        self.body = body
        # The language used for the display name, summary, and description of the alert rule. Valid values: `zh` for Chinese and `en` for English. Default value: `zh`.
        self.lang = lang
        # The source type of the alert rule template. Set this parameter to `Runbook` when applying a Runbook template.
        self.source_type = source_type
        # The UUID of the alert rule template. Omit this parameter when applying a template through Runbook.
        self.uuid = uuid
        # The target workspace to which the alert rule template is applied.
        self.workspace = workspace

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.async_ is not None:
            result['async'] = self.async_

        if self.biz_type is not None:
            result['bizType'] = self.biz_type

        if self.body is not None:
            result['body'] = self.body

        if self.lang is not None:
            result['lang'] = self.lang

        if self.source_type is not None:
            result['sourceType'] = self.source_type

        if self.uuid is not None:
            result['uuid'] = self.uuid

        if self.workspace is not None:
            result['workspace'] = self.workspace

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('async') is not None:
            self.async_ = m.get('async')

        if m.get('bizType') is not None:
            self.biz_type = m.get('bizType')

        if m.get('body') is not None:
            self.body = m.get('body')

        if m.get('lang') is not None:
            self.lang = m.get('lang')

        if m.get('sourceType') is not None:
            self.source_type = m.get('sourceType')

        if m.get('uuid') is not None:
            self.uuid = m.get('uuid')

        if m.get('workspace') is not None:
            self.workspace = m.get('workspace')

        return self

