# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class AlertTargetConflictCurrentResult(DaraModel):
    def __init__(
        self,
        conflict_count: int = None,
        counts_by_type: main_models.AlertTargetConflictCountsByType = None,
        data_basis: str = None,
        published_at: str = None,
        quality_issue_count: int = None,
        read_completed_at: str = None,
        read_started_at: str = None,
        result_version: str = None,
        rule_version: str = None,
        scope: main_models.AlertTargetConflictScope = None,
    ):
        # The number of deduplicated conflicts by target identity in the current successful result. A value of zero does not indicate the absence of quality prompts.
        self.conflict_count = conflict_count
        # The number of deduplicated conflicts calculated separately for the four object types, without aggregating comparison pairs and conflict tags.
        self.counts_by_type = counts_by_type
        # The data basis. CURRENT_UNIFIED_DB_AT_DETECTION indicates the unified database read during detection execution, rather than a historical dry run or the current configuration for each query.
        self.data_basis = data_basis
        # The time when this result was atomically published in ISO 8601 format, including the time zone.
        self.published_at = published_at
        # The total number of configuration quality prompts independent of content conflicts. You can retrieve these prompts by paginating through the CONFIG_QUALITY list.
        self.quality_issue_count = quality_issue_count
        # The end time of the read interval for the current round in ISO 8601 format, including the time zone. A single instantaneous snapshot for the entire account is not guaranteed.
        self.read_completed_at = read_completed_at
        # The start time of the read interval for the current round in ISO 8601 format, including the time zone.
        self.read_started_at = read_started_at
        # The opaque version of the latest successfully published result. It can only match the current result and cannot be used for historical browsing.
        self.result_version = result_version
        # The fixed comparison rule version that generated this successful result.
        self.rule_version = rule_version
        # The detection scope. The fixed scope for the current phase is CMS/ARMS compared against OBS. sourceSystems and objectTypes are string arrays, and the two scope markers are Boolean values, excluding scheduling.
        self.scope = scope

    def validate(self):
        if self.counts_by_type:
            self.counts_by_type.validate()
        if self.scope:
            self.scope.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.conflict_count is not None:
            result['conflictCount'] = self.conflict_count

        if self.counts_by_type is not None:
            result['countsByType'] = self.counts_by_type.to_map()

        if self.data_basis is not None:
            result['dataBasis'] = self.data_basis

        if self.published_at is not None:
            result['publishedAt'] = self.published_at

        if self.quality_issue_count is not None:
            result['qualityIssueCount'] = self.quality_issue_count

        if self.read_completed_at is not None:
            result['readCompletedAt'] = self.read_completed_at

        if self.read_started_at is not None:
            result['readStartedAt'] = self.read_started_at

        if self.result_version is not None:
            result['resultVersion'] = self.result_version

        if self.rule_version is not None:
            result['ruleVersion'] = self.rule_version

        if self.scope is not None:
            result['scope'] = self.scope.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('conflictCount') is not None:
            self.conflict_count = m.get('conflictCount')

        if m.get('countsByType') is not None:
            temp_model = main_models.AlertTargetConflictCountsByType()
            self.counts_by_type = temp_model.from_map(m.get('countsByType'))

        if m.get('dataBasis') is not None:
            self.data_basis = m.get('dataBasis')

        if m.get('publishedAt') is not None:
            self.published_at = m.get('publishedAt')

        if m.get('qualityIssueCount') is not None:
            self.quality_issue_count = m.get('qualityIssueCount')

        if m.get('readCompletedAt') is not None:
            self.read_completed_at = m.get('readCompletedAt')

        if m.get('readStartedAt') is not None:
            self.read_started_at = m.get('readStartedAt')

        if m.get('resultVersion') is not None:
            self.result_version = m.get('resultVersion')

        if m.get('ruleVersion') is not None:
            self.rule_version = m.get('ruleVersion')

        if m.get('scope') is not None:
            temp_model = main_models.AlertTargetConflictScope()
            self.scope = temp_model.from_map(m.get('scope'))

        return self

