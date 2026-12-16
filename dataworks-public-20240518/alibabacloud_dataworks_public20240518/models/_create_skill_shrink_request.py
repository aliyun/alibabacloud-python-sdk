# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateSkillShrinkRequest(DaraModel):
    def __init__(
        self,
        bundle_url: str = None,
        description: str = None,
        extra_shrink: str = None,
        name: str = None,
        publish_immediately: bool = None,
        skill_md_override: str = None,
        version_note: str = None,
        visibility: str = None,
        visibility_scope_shrink: str = None,
    ):
        # The **download URL of bundle.zip** (HTTP or HTTPS). This parameter and SkillMdOverride are mutually exclusive.
        self.bundle_url = bundle_url
        # The **skill description**.
        self.description = description
        # The extended metadata in key-value pairs.
        self.extra_shrink = extra_shrink
        # The **skill name**, which must be unique within the current account.
        # 
        # This parameter is required.
        self.name = name
        # Specifies whether to publish the current skill version immediately after saving. If this parameter is omitted, set to null, or set to false, only a draft is saved. If this parameter is set to true, the existing publish validation is reused to publish the exact saved version. If the publication fails, the saved draft is retained and the original error is returned. Call GetSkill to read the data back before retrying.
        self.publish_immediately = publish_immediately
        # The body of SKILL.md. This parameter and BundleUrl are mutually exclusive. If you do not provide a bundle, use this field to create a lightweight skill that contains only SKILL.md.
        self.skill_md_override = skill_md_override
        # The **version note**.
        self.version_note = version_note
        # The **visibility level**. TENANT: visible to the tenant. PROJECT: visible to specified projects. USER: visible to specified users.
        self.visibility = visibility
        # The visibility scope. The corresponding field is used based on the value of Visibility.
        self.visibility_scope_shrink = visibility_scope_shrink

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.bundle_url is not None:
            result['BundleUrl'] = self.bundle_url

        if self.description is not None:
            result['Description'] = self.description

        if self.extra_shrink is not None:
            result['Extra'] = self.extra_shrink

        if self.name is not None:
            result['Name'] = self.name

        if self.publish_immediately is not None:
            result['PublishImmediately'] = self.publish_immediately

        if self.skill_md_override is not None:
            result['SkillMdOverride'] = self.skill_md_override

        if self.version_note is not None:
            result['VersionNote'] = self.version_note

        if self.visibility is not None:
            result['Visibility'] = self.visibility

        if self.visibility_scope_shrink is not None:
            result['VisibilityScope'] = self.visibility_scope_shrink

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BundleUrl') is not None:
            self.bundle_url = m.get('BundleUrl')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('Extra') is not None:
            self.extra_shrink = m.get('Extra')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('PublishImmediately') is not None:
            self.publish_immediately = m.get('PublishImmediately')

        if m.get('SkillMdOverride') is not None:
            self.skill_md_override = m.get('SkillMdOverride')

        if m.get('VersionNote') is not None:
            self.version_note = m.get('VersionNote')

        if m.get('Visibility') is not None:
            self.visibility = m.get('Visibility')

        if m.get('VisibilityScope') is not None:
            self.visibility_scope_shrink = m.get('VisibilityScope')

        return self

