# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ImportAlertRulesRequest(DaraModel):
    def __init__(
        self,
        body: str = None,
        format: str = None,
        import_mode: str = None,
        rule_config: str = None,
        workspace: str = None,
    ):
        # The text of the alert rules to be imported. When format is set to json, pass the JSON array text of rules in the CloudMonitor 2.0 export format. When format is set to prometheusYaml, pass the PrometheusRule YAML text to import the alert rules within it.
        self.body = body
        # The format of the import rules text. json indicates a CloudMonitor 2.0 rule JSON array, and prometheusYaml indicates PrometheusRule YAML. Default value: json.
        self.format = format
        # The processing method for alert rules with the same name in the destination workspace. The default value append creates new rules and allows duplicate names. When sync is used, a new rule is created if no rule with the same name exists. If only one rule with the same name exists, it is overwritten and the original notification configuration is retained. If multiple rules with the same name exist, the import is skipped and a prompt is returned.
        self.import_mode = import_mode
        # The common configuration JSON text used only when format is set to prometheusYaml. All imported rules share this configuration. datasource specifies the Prometheus data source, where type is PROMETHEUS_DS and instanceId is the instance ID. bizSource specifies the business source of the rules.
        self.rule_config = rule_config
        # The identifier of the destination workspace. If omitted, the default workspace of the current account in the requested region is used.
        self.workspace = workspace

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.body is not None:
            result['body'] = self.body

        if self.format is not None:
            result['format'] = self.format

        if self.import_mode is not None:
            result['importMode'] = self.import_mode

        if self.rule_config is not None:
            result['ruleConfig'] = self.rule_config

        if self.workspace is not None:
            result['workspace'] = self.workspace

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('body') is not None:
            self.body = m.get('body')

        if m.get('format') is not None:
            self.format = m.get('format')

        if m.get('importMode') is not None:
            self.import_mode = m.get('importMode')

        if m.get('ruleConfig') is not None:
            self.rule_config = m.get('ruleConfig')

        if m.get('workspace') is not None:
            self.workspace = m.get('workspace')

        return self

