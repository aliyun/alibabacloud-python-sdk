# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class AlertTargetConflictPolicyPreview(DaraModel):
    def __init__(
        self,
        action: str = None,
        desired_candidate_refs: List[str] = None,
        desired_source: str = None,
        fallback_policy: str = None,
        fallback_used: bool = None,
        object_key: str = None,
        object_type: str = None,
        observed_at: str = None,
        preferred_source: str = None,
        quality_warning: str = None,
        reason: str = None,
        retained_candidate_refs: List[str] = None,
        retained_source: str = None,
        state: str = None,
    ):
        # CREATE_OBS、UPDATE_OBS、KEEP_OBS、REQUIRES_REVIEW；未能确定动作时为 null。类型不可修改的已批准分支为 KEEP_OBS，并附 TYPE_IMMUTABLE_KEEP_OBS 警告。
        self.action = action
        # 真实字符串数组，完整保留期望配置的等价候选引用，绑定当前版本同一对象；未能确定时允许 null，不字符串化、不以实际保留引用替代。
        self.desired_candidate_refs = desired_candidate_refs
        # 可确定的期望配置来源 CMS、ARMS、OBS；用于与内容等价不写、类型约束保留 OBS 的实际结果区分，未确定时为 null。
        self.desired_source = desired_source
        # 使用回退时为 KEEP_LATEST；未回退为 null，不补默认值掩盖未决。
        self.fallback_policy = fallback_policy
        # 布尔值，仅完整输入确认首选来源缺失才为 true；首选存在但矛盾、解析失败或不可写不能当作缺失回退。
        self.fallback_used = fallback_used
        # 当前结果中的不透明目标身份键，与原 List/Get 的对象关联；不是裸标识、物理行 ID 或授权凭据。
        self.object_key = object_key
        # CONTACT、CONTACT_GROUP、ALERT_ROBOT、WEBHOOK；不包含排班，同标识不同类型或 custom 为独立身份。
        self.object_type = object_type
        # ISO 8601 格式，包含时区；本身份最后完整评估时间，切换策略不更新该时间。
        self.observed_at = observed_at
        # 首选策略对应 CMS、ARMS 或 OBS；KEEP_LATEST 无单一首选或无法确定时为 null，不把 CMS 源枚举改为 CMS1.0。
        self.preferred_source = preferred_source
        # 安全警告码，例如 CONFIG_QUALITY、TYPE_IMMUTABLE_KEEP_OBS；无警告为 null。策略可确定保留不代表质量已解决。
        self.quality_warning = quality_warning
        # 后端保存的安全决策码，例如 PREFERRED_SOURCE_PRESENT、PREFERRED_SOURCE_ABSENT、CONTENT_EQUAL、DIRECT_ROBOT_PREFERRED、SAME_SOURCE_DIFFERENCE、SAME_SOURCE_TIME_AMBIGUOUS、RESULT_REDETECTION_REQUIRED。不在页面复制策略算法。
        self.reason = reason
        # 真实字符串数组，保留所有等价原点，引用必须属于当前结果同一对象候选集。无法确定时允许 null；空数组不表示删除成功，不转为 JSON 字符串。
        self.retained_candidate_refs = retained_candidate_refs
        # CMS、ARMS、OBS；KEEP_OBS 指向实际保持不写的 OBS。表示配置来源而非物理权威表，无法确定时为 null。
        self.retained_source = retained_source
        # AVAILABLE：该条决策可准确表达；UNAVAILABLE：依据缺失或候选未决，不任选第一条；NOT_ENABLED：能力未启用。AVAILABLE 不代表整户迁移或 VERIFY 通过。
        self.state = state

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.action is not None:
            result['action'] = self.action

        if self.desired_candidate_refs is not None:
            result['desiredCandidateRefs'] = self.desired_candidate_refs

        if self.desired_source is not None:
            result['desiredSource'] = self.desired_source

        if self.fallback_policy is not None:
            result['fallbackPolicy'] = self.fallback_policy

        if self.fallback_used is not None:
            result['fallbackUsed'] = self.fallback_used

        if self.object_key is not None:
            result['objectKey'] = self.object_key

        if self.object_type is not None:
            result['objectType'] = self.object_type

        if self.observed_at is not None:
            result['observedAt'] = self.observed_at

        if self.preferred_source is not None:
            result['preferredSource'] = self.preferred_source

        if self.quality_warning is not None:
            result['qualityWarning'] = self.quality_warning

        if self.reason is not None:
            result['reason'] = self.reason

        if self.retained_candidate_refs is not None:
            result['retainedCandidateRefs'] = self.retained_candidate_refs

        if self.retained_source is not None:
            result['retainedSource'] = self.retained_source

        if self.state is not None:
            result['state'] = self.state

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('action') is not None:
            self.action = m.get('action')

        if m.get('desiredCandidateRefs') is not None:
            self.desired_candidate_refs = m.get('desiredCandidateRefs')

        if m.get('desiredSource') is not None:
            self.desired_source = m.get('desiredSource')

        if m.get('fallbackPolicy') is not None:
            self.fallback_policy = m.get('fallbackPolicy')

        if m.get('fallbackUsed') is not None:
            self.fallback_used = m.get('fallbackUsed')

        if m.get('objectKey') is not None:
            self.object_key = m.get('objectKey')

        if m.get('objectType') is not None:
            self.object_type = m.get('objectType')

        if m.get('observedAt') is not None:
            self.observed_at = m.get('observedAt')

        if m.get('preferredSource') is not None:
            self.preferred_source = m.get('preferredSource')

        if m.get('qualityWarning') is not None:
            self.quality_warning = m.get('qualityWarning')

        if m.get('reason') is not None:
            self.reason = m.get('reason')

        if m.get('retainedCandidateRefs') is not None:
            self.retained_candidate_refs = m.get('retainedCandidateRefs')

        if m.get('retainedSource') is not None:
            self.retained_source = m.get('retainedSource')

        if m.get('state') is not None:
            self.state = m.get('state')

        return self

