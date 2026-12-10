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
        # The expected action. Valid values: CREATE_OBS, UPDATE_OBS, KEEP_OBS, and REQUIRES_REVIEW. The value is null when the action cannot be determined. An approved branch with an unmodifiable type is KEEP_OBS, accompanied by a TYPE_IMMUTABLE_KEEP_OBS warning.
        self.action = action
        # The desired policy candidate references. This is an array of actual strings that completely retains the equivalent candidate references of the desired configuration, bound to the same object in the current version. The value can be null when it cannot be determined. It is not stringified or replaced with actual retained references.
        self.desired_candidate_refs = desired_candidate_refs
        # The desired configuration source that can be determined, such as CMS, ARMS, or OBS. This is used to distinguish from the actual result where content equivalence prevents writing or type constraints retain OBS. The value is null when it is not determined.
        self.desired_source = desired_source
        # The fallback policy. The value is KEEP_LATEST when the fallback is used. The value is null when no fallback is used. Default values are not added to mask pending states.
        self.fallback_policy = fallback_policy
        # Specifies whether the fallback for a missing preferred source is used. This is a Boolean value. The value is true only when the complete input confirms that the preferred source is missing. If the preferred source exists but is contradictory, fails to parse, or is unwritable, it is not treated as a missing fallback.
        self.fallback_used = fallback_used
        # The opaque target identity key in the current result, which is associated with the object from the original List or Get operation. It is not a bare identifier, physical row ID, or authorization credential.
        self.object_key = object_key
        # The object type, such as CONTACT, CONTACT_GROUP, ALERT_ROBOT, or WEBHOOK. Schedules are not included. The same identifier with different types or custom types are treated as independent identities.
        self.object_type = object_type
        # The observation time in ISO 8601 format, including the time zone. This is the last complete evaluation time for this identity. Switching policies does not update this time.
        self.observed_at = observed_at
        # The preferred policy source, which corresponds to CMS, ARMS, or OBS. The value is null when KEEP_LATEST has no single preference or cannot be determined. The CMS source enumeration is not changed to CMS1.0.
        self.preferred_source = preferred_source
        # The configuration quality warning. This is the security warning code, such as CONFIG_QUALITY or TYPE_IMMUTABLE_KEEP_OBS. The value is null when there is no warning. A determinable retention policy does not imply that quality issues are resolved.
        self.quality_warning = quality_warning
        # The preview reason. This is the security decision code saved by the backend, such as PREFERRED_SOURCE_PRESENT, PREFERRED_SOURCE_ABSENT, CONTENT_EQUAL, DIRECT_ROBOT_PREFERRED, SAME_SOURCE_DIFFERENCE, SAME_SOURCE_TIME_AMBIGUOUS, or RESULT_REDETECTION_REQUIRED. The replication policy algorithm is not executed on the page.
        self.reason = reason
        # The expected retained candidate references. This is an array of actual strings that retains all equivalent origins. The references must belong to the same object candidate set in the current result. The value can be null when it cannot be determined. An empty array does not indicate successful deletion and is not converted to a JSON string.
        self.retained_candidate_refs = retained_candidate_refs
        # The expected actual retained configuration source, such as CMS, ARMS, or OBS. KEEP_OBS points to the OBS that is actually kept without being written. This indicates the configuration source rather than the physical authoritative table. The value is null when it cannot be determined.
        self.retained_source = retained_source
        # The preview state. Valid values: AVAILABLE: The decision can be accurately expressed. UNAVAILABLE: The basis is missing or the candidate is pending, and the first one is not arbitrarily selected. NOT_ENABLED: The capability is not enabled. AVAILABLE does not imply that the entire account is migrated or that VERIFY has passed.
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

