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
        # 当前成功结果按目标身份去重的冲突数；零不等于没有质量提示。
        self.conflict_count = conflict_count
        # 四类对象分别统计的去重冲突数，不叠加比较对和冲突标签。
        self.counts_by_type = counts_by_type
        # CURRENT_UNIFIED_DB_AT_DETECTION：检测执行时读取的统一库，不是历史 dry-run 或每次查询的当前配置。
        self.data_basis = data_basis
        # ISO 8601 格式，包含时区；本结果原子发布的时间。
        self.published_at = published_at
        # 独立于内容冲突的配置质量提示总数，可通过 CONFIG_QUALITY 列表分页读取。
        self.quality_issue_count = quality_issue_count
        # ISO 8601 格式，包含时区；本轮读取区间的结束，不承诺整户单瞬间快照。
        self.read_completed_at = read_completed_at
        # ISO 8601 格式，包含时区；本轮读取区间的开始。
        self.read_started_at = read_started_at
        # 最新成功发布的不透明版本，只能匹配当前结果，不能用于历史浏览。
        self.result_version = result_version
        # 生成本次成功结果的固定比较规则版本。
        self.rule_version = rule_version
        # 本期固定范围为 CMS/ARMS 对照 OBS；sourceSystems、objectTypes 是字符串数组，两个范围标记为布尔值，不包含排班。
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

