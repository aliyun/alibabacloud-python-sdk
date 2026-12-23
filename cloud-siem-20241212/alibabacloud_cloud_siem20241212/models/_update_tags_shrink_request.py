# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateTagsShrinkRequest(DaraModel):
    def __init__(
        self,
        lang: str = None,
        region_id: str = None,
        remark: str = None,
        role_for: int = None,
        role_type: int = None,
        tags_shrink: str = None,
        target_relation: str = None,
        target_type: str = None,
        target_uuid: str = None,
    ):
        # The language of the returned message. Set the value to zh for Chinese or en for English. Explicitly specify this parameter.
        self.lang = lang
        # The region where the data management center of Cloud Threat Detection and Response (CTDR) is located. Use cn-hangzhou for the Chinese mainland and ap-southeast-1 for regions outside China.
        self.region_id = region_id
        # The remark for this tag update.
        self.remark = remark
        # The UID of the member accounts specified when the administrator switches to the member accounts perspective.
        self.role_for = role_for
        # The operation perspective. A value of 0 indicates the current account, and a value of 1 indicates all accounts in the enterprise.
        self.role_type = role_type
        # The list of custom tags to be retained after the update. The service removes leading and trailing spaces, empty tags, and duplicates. Passing an empty list clears the custom tags of the target.
        self.tags_shrink = tags_shrink
        # The association information of the target. When updating entity tags, pass a JSON object string containing incident_uuid to specify the incident to which the entity belongs. If the associated incident is missing, the entity tags are not updated.
        self.target_relation = target_relation
        # The object type associated with the label. alert indicates alerting, incident indicates an event, and entity indicates an entity.
        self.target_type = target_type
        # The UUID of the object whose tags are to be updated. Specify the UUID of the alert, incident, or entity based on TargetType.
        self.target_uuid = target_uuid

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.lang is not None:
            result['Lang'] = self.lang

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.remark is not None:
            result['Remark'] = self.remark

        if self.role_for is not None:
            result['RoleFor'] = self.role_for

        if self.role_type is not None:
            result['RoleType'] = self.role_type

        if self.tags_shrink is not None:
            result['Tags'] = self.tags_shrink

        if self.target_relation is not None:
            result['TargetRelation'] = self.target_relation

        if self.target_type is not None:
            result['TargetType'] = self.target_type

        if self.target_uuid is not None:
            result['TargetUuid'] = self.target_uuid

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('Remark') is not None:
            self.remark = m.get('Remark')

        if m.get('RoleFor') is not None:
            self.role_for = m.get('RoleFor')

        if m.get('RoleType') is not None:
            self.role_type = m.get('RoleType')

        if m.get('Tags') is not None:
            self.tags_shrink = m.get('Tags')

        if m.get('TargetRelation') is not None:
            self.target_relation = m.get('TargetRelation')

        if m.get('TargetType') is not None:
            self.target_type = m.get('TargetType')

        if m.get('TargetUuid') is not None:
            self.target_uuid = m.get('TargetUuid')

        return self

