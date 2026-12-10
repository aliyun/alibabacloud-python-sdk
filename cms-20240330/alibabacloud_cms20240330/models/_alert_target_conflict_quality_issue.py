# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class AlertTargetConflictQualityIssue(DaraModel):
    def __init__(
        self,
        candidate_ref: str = None,
        field_ref: str = None,
        identifier: str = None,
        issue_code: str = None,
        issue_key: str = None,
        message: str = None,
        name: str = None,
        object_key: str = None,
        object_type: str = None,
        observed_at: str = None,
        origin_kind: str = None,
        source: str = None,
    ):
        # The security candidate reference where the configuration quality issue occurs.
        self.candidate_ref = candidate_ref
        # The secure opaque reference to the associated field, which can be empty.
        self.field_ref = field_ref
        # The business identifier saved and returned as-is by the new detection without masking.
        self.identifier = identifier
        # The security configuration quality rule code, which does not include the original configuration or parsing exceptions.
        self.issue_code = issue_code
        # The opaque quality prompt key bound to the current version.
        self.issue_key = issue_key
        # The general security description, which does not include URLs, dynamic sensitive keys, credentials, or original configurations.
        self.message = message
        # The object name saved and returned as-is by the new detection without masking and displayed in plain text.
        self.name = name
        # The opaque key associated with the target identity, which does not prove that this object simultaneously has content conflicts.
        self.object_key = object_key
        # The object type. Valid values: CONTACT, CONTACT_GROUP, ALERT_ROBOT, and WEBHOOK.
        self.object_type = object_type
        # The complete observation time when this prompt is generated, in ISO 8601 format including the time zone.
        self.observed_at = observed_at
        # The security origin type that distinguishes independent objects from contact derivatives.
        self.origin_kind = origin_kind
        # The CMS or ARMS source read in the current round or its derivatives, which does not drive OBS-only quality scans.
        self.source = source

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.candidate_ref is not None:
            result['candidateRef'] = self.candidate_ref

        if self.field_ref is not None:
            result['fieldRef'] = self.field_ref

        if self.identifier is not None:
            result['identifier'] = self.identifier

        if self.issue_code is not None:
            result['issueCode'] = self.issue_code

        if self.issue_key is not None:
            result['issueKey'] = self.issue_key

        if self.message is not None:
            result['message'] = self.message

        if self.name is not None:
            result['name'] = self.name

        if self.object_key is not None:
            result['objectKey'] = self.object_key

        if self.object_type is not None:
            result['objectType'] = self.object_type

        if self.observed_at is not None:
            result['observedAt'] = self.observed_at

        if self.origin_kind is not None:
            result['originKind'] = self.origin_kind

        if self.source is not None:
            result['source'] = self.source

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('candidateRef') is not None:
            self.candidate_ref = m.get('candidateRef')

        if m.get('fieldRef') is not None:
            self.field_ref = m.get('fieldRef')

        if m.get('identifier') is not None:
            self.identifier = m.get('identifier')

        if m.get('issueCode') is not None:
            self.issue_code = m.get('issueCode')

        if m.get('issueKey') is not None:
            self.issue_key = m.get('issueKey')

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('objectKey') is not None:
            self.object_key = m.get('objectKey')

        if m.get('objectType') is not None:
            self.object_type = m.get('objectType')

        if m.get('observedAt') is not None:
            self.observed_at = m.get('observedAt')

        if m.get('originKind') is not None:
            self.origin_kind = m.get('originKind')

        if m.get('source') is not None:
            self.source = m.get('source')

        return self

