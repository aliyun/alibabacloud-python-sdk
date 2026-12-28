# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UnapplyAlertRuleTemplateRequest(DaraModel):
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
        # Specifies whether to execute the operation asynchronously. If you set this parameter to `true`, the initial result is returned immediately and the cancellation is executed in the background. If you set this parameter to `false`, the system waits for the processing to complete and returns the result.
        self.async_ = async_
        # The call source identifier. For the health service, pass `health`.
        self.biz_type = biz_type
        # The parameters for canceling the application of a Runbook, passed as a JSON object string. runbookSetName is a required key that indicates the Runbook set name. You can use runbookDomain, runbookTemplateName, and runbookRuleName to limit the scope. When specifying multiple rules, omit runbookRuleName and pass a string array of rule names through runbookRuleNameList.
        self.body = body
        # The request language identifier. `zh` indicates Chinese, and `en` indicates English.
        self.lang = lang
        # The source type of the alert rule template. When canceling the application by Runbook, pass `Runbook` and leave uuid empty.
        self.source_type = source_type
        # The historical identifier of the alert rule template. The method of directly canceling the application by identifier is deprecated. The field example is only used to identify the format of the historical identifier. For current requests, omit uuid, set sourceType to `Runbook`, and specify the scope of the cancellation through body.
        self.uuid = uuid
        # The name of the CloudMonitor workspace where the alert rules to be deleted are located.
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

