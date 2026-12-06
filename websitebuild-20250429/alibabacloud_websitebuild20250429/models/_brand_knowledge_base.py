# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_websitebuild20250429 import models as main_models
from darabonba.model import DaraModel

class BrandKnowledgeBase(DaraModel):
    def __init__(
        self,
        created_at: int = None,
        description: str = None,
        knowledge_base_id: str = None,
        name: str = None,
        official_site_url: str = None,
        profile: main_models.BrandKnowledgeProfile = None,
        questions: List[main_models.BrandKnowledgeQuestion] = None,
        status: str = None,
        updated_at: int = None,
        version: int = None,
    ):
        # The creation time, represented as a UNIX timestamp in milliseconds.
        self.created_at = created_at
        # The profile of the brand or collection object.
        self.description = description
        # The ID of the brand knowledge base.
        self.knowledge_base_id = knowledge_base_id
        # The brand name.
        self.name = name
        # The URL of the official brand website.
        self.official_site_url = official_site_url
        # The structured brand profile.
        self.profile = profile
        # The list of suggested questions for GEO monitoring.
        self.questions = questions
        # The status of the brand knowledge base.
        self.status = status
        # The last update time, represented as a UNIX timestamp in milliseconds.
        self.updated_at = updated_at
        # The record version number used to detect concurrent modifications.
        self.version = version

    def validate(self):
        if self.profile:
            self.profile.validate()
        if self.questions:
            for v1 in self.questions:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.created_at is not None:
            result['CreatedAt'] = self.created_at

        if self.description is not None:
            result['Description'] = self.description

        if self.knowledge_base_id is not None:
            result['KnowledgeBaseId'] = self.knowledge_base_id

        if self.name is not None:
            result['Name'] = self.name

        if self.official_site_url is not None:
            result['OfficialSiteUrl'] = self.official_site_url

        if self.profile is not None:
            result['Profile'] = self.profile.to_map()

        result['Questions'] = []
        if self.questions is not None:
            for k1 in self.questions:
                result['Questions'].append(k1.to_map() if k1 else None)

        if self.status is not None:
            result['Status'] = self.status

        if self.updated_at is not None:
            result['UpdatedAt'] = self.updated_at

        if self.version is not None:
            result['Version'] = self.version

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CreatedAt') is not None:
            self.created_at = m.get('CreatedAt')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('KnowledgeBaseId') is not None:
            self.knowledge_base_id = m.get('KnowledgeBaseId')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('OfficialSiteUrl') is not None:
            self.official_site_url = m.get('OfficialSiteUrl')

        if m.get('Profile') is not None:
            temp_model = main_models.BrandKnowledgeProfile()
            self.profile = temp_model.from_map(m.get('Profile'))

        self.questions = []
        if m.get('Questions') is not None:
            for k1 in m.get('Questions'):
                temp_model = main_models.BrandKnowledgeQuestion()
                self.questions.append(temp_model.from_map(k1))

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('UpdatedAt') is not None:
            self.updated_at = m.get('UpdatedAt')

        if m.get('Version') is not None:
            self.version = m.get('Version')

        return self

