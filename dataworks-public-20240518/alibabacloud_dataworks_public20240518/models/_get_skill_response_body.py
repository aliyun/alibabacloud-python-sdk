# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dataworks_public20240518 import models as main_models
from darabonba.model import DaraModel

class GetSkillResponseBody(DaraModel):
    def __init__(
        self,
        request_id: str = None,
        skill: main_models.GetSkillResponseBodySkill = None,
    ):
        # The request ID.
        self.request_id = request_id
        # The skill.
        self.skill = skill

    def validate(self):
        if self.skill:
            self.skill.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.skill is not None:
            result['Skill'] = self.skill.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Skill') is not None:
            temp_model = main_models.GetSkillResponseBodySkill()
            self.skill = temp_model.from_map(m.get('Skill'))

        return self

class GetSkillResponseBodySkill(DaraModel):
    def __init__(
        self,
        body: str = None,
        bundle_url: str = None,
        creator_id: str = None,
        description: str = None,
        gmt_create_time: str = None,
        gmt_modified_time: str = None,
        modifier_id: str = None,
        name: str = None,
        published_version: int = None,
        skill_id: str = None,
        skill_version: int = None,
        status: str = None,
        visibility: str = None,
        visibility_scope: main_models.GetSkillResponseBodySkillVisibilityScope = None,
    ):
        # **The SKILL.md body.**
        self.body = body
        # The download URL for bundle.zip. This is a temporary URL that does not require authentication and expires after a certain period.
        self.bundle_url = bundle_url
        # The creator ID.
        self.creator_id = creator_id
        # **The skill description.**
        self.description = description
        # The creation time. The value is a 13-digit millisecond UNIX timestamp returned as a string.
        # 
        # Use the UTC time format: yyyy-MM-ddTHH:mmZ
        self.gmt_create_time = gmt_create_time
        # The last modification time. The value is a 13-digit millisecond UNIX timestamp returned as a string.
        # 
        # Use the UTC time format: yyyy-MM-ddTHH:mmZ
        self.gmt_modified_time = gmt_modified_time
        # The last modifier ID.
        self.modifier_id = modifier_id
        # **The skill name.**
        self.name = name
        # The version number of the currently published skill. This field is empty if the skill has not been published. When you query a historical version, this field contains the version number only if that version is currently published. An empty field can also occur for a version that was published in the past.
        self.published_version = published_version
        # The stable resource identifier of the skill.
        self.skill_id = skill_id
        # The integer definition version retrieved in this request. If no historical version is specified, this value is used as the ExpectedVersion for the next UpdateSkill call.
        self.skill_version = skill_version
        # The status of the retrieved skill. To determine whether the current draft is consistent with the published version, check both SkillVersion and PublishedVersion.
        self.status = status
        # **The visibility level.**
        self.visibility = visibility
        # **The visibility scope.**
        self.visibility_scope = visibility_scope

    def validate(self):
        if self.visibility_scope:
            self.visibility_scope.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.body is not None:
            result['Body'] = self.body

        if self.bundle_url is not None:
            result['BundleUrl'] = self.bundle_url

        if self.creator_id is not None:
            result['CreatorId'] = self.creator_id

        if self.description is not None:
            result['Description'] = self.description

        if self.gmt_create_time is not None:
            result['GmtCreateTime'] = self.gmt_create_time

        if self.gmt_modified_time is not None:
            result['GmtModifiedTime'] = self.gmt_modified_time

        if self.modifier_id is not None:
            result['ModifierId'] = self.modifier_id

        if self.name is not None:
            result['Name'] = self.name

        if self.published_version is not None:
            result['PublishedVersion'] = self.published_version

        if self.skill_id is not None:
            result['SkillId'] = self.skill_id

        if self.skill_version is not None:
            result['SkillVersion'] = self.skill_version

        if self.status is not None:
            result['Status'] = self.status

        if self.visibility is not None:
            result['Visibility'] = self.visibility

        if self.visibility_scope is not None:
            result['VisibilityScope'] = self.visibility_scope.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Body') is not None:
            self.body = m.get('Body')

        if m.get('BundleUrl') is not None:
            self.bundle_url = m.get('BundleUrl')

        if m.get('CreatorId') is not None:
            self.creator_id = m.get('CreatorId')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('GmtCreateTime') is not None:
            self.gmt_create_time = m.get('GmtCreateTime')

        if m.get('GmtModifiedTime') is not None:
            self.gmt_modified_time = m.get('GmtModifiedTime')

        if m.get('ModifierId') is not None:
            self.modifier_id = m.get('ModifierId')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('PublishedVersion') is not None:
            self.published_version = m.get('PublishedVersion')

        if m.get('SkillId') is not None:
            self.skill_id = m.get('SkillId')

        if m.get('SkillVersion') is not None:
            self.skill_version = m.get('SkillVersion')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('Visibility') is not None:
            self.visibility = m.get('Visibility')

        if m.get('VisibilityScope') is not None:
            temp_model = main_models.GetSkillResponseBodySkillVisibilityScope()
            self.visibility_scope = temp_model.from_map(m.get('VisibilityScope'))

        return self

class GetSkillResponseBodySkillVisibilityScope(DaraModel):
    def __init__(
        self,
        project_ids: List[str] = None,
        user_ids: List[str] = None,
    ):
        # **The list of visible project IDs.**
        self.project_ids = project_ids
        # The list of visible user IDs.
        self.user_ids = user_ids

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.project_ids is not None:
            result['ProjectIds'] = self.project_ids

        if self.user_ids is not None:
            result['UserIds'] = self.user_ids

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ProjectIds') is not None:
            self.project_ids = m.get('ProjectIds')

        if m.get('UserIds') is not None:
            self.user_ids = m.get('UserIds')

        return self

