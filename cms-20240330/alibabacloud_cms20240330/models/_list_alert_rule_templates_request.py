# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListAlertRuleTemplatesRequest(DaraModel):
    def __init__(
        self,
        alert_rule_template_id: str = None,
        biz_source: str = None,
        include_details: bool = None,
        max_results: int = None,
        next_token: str = None,
    ):
        # The UUID of the alert rule template.
        self.alert_rule_template_id = alert_rule_template_id
        # The business source (monitoring type). Valid values:
        # - CI: CloudInsight.
        # - CMS_ENT: Hybrid Cloud Monitoring.
        self.biz_source = biz_source
        # Specifies whether to include the detailed information of the templates. If this parameter is set to false, only the alertTemplateId, displayNameCn, displayNameEn, descriptionCn, and descriptionEn fields are returned.
        self.include_details = include_details
        # The maximum number of results to return per request.
        self.max_results = max_results
        # The page number to query. The value starts from 1 and is passed as a string. When you query the next page based on the previous response, pass the page number before the first hyphen in the nextToken value of the response.
        self.next_token = next_token

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.alert_rule_template_id is not None:
            result['alertRuleTemplateId'] = self.alert_rule_template_id

        if self.biz_source is not None:
            result['bizSource'] = self.biz_source

        if self.include_details is not None:
            result['includeDetails'] = self.include_details

        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('alertRuleTemplateId') is not None:
            self.alert_rule_template_id = m.get('alertRuleTemplateId')

        if m.get('bizSource') is not None:
            self.biz_source = m.get('bizSource')

        if m.get('includeDetails') is not None:
            self.include_details = m.get('includeDetails')

        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        return self

