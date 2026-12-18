# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_websitebuild20250429 import models as main_models
from darabonba.model import DaraModel

class BrandKnowledgeProfileAnalysis(DaraModel):
    def __init__(
        self,
        advantages: str = None,
        base_version: int = None,
        description: str = None,
        evidence: List[main_models.BrandKnowledgeProfileEvidence] = None,
        excluded_materials: List[str] = None,
        faqs: List[main_models.BrandKnowledgeProfileFaq] = None,
        impression: main_models.BrandKnowledgeProfile = None,
        keywords: List[str] = None,
        name: str = None,
        positioning: str = None,
        products: str = None,
        questions: List[main_models.BrandKnowledgeQuestion] = None,
        read_page_ids: List[str] = None,
        source_document_ids: List[str] = None,
        target_audience: str = None,
        task_id: str = None,
        unread_page_ids: List[str] = None,
        writing_tone: str = None,
    ):
        # The differentiating advantages of the brand.
        self.advantages = advantages
        # The knowledge base version at the start of the analysis.
        self.base_version = base_version
        # The profile of the brand or collected object.
        self.description = description
        # The list of source evidence used to support the analysis results.
        self.evidence = evidence
        # The materials not read during this analysis and the corresponding reasons.
        self.excluded_materials = excluded_materials
        # The list of brand FAQs with answers.
        self.faqs = faqs
        # The independent brand impression, saved after a successful analysis.
        self.impression = impression
        # The list of core brand keywords.
        self.keywords = keywords
        # The brand name.
        self.name = name
        # The one-sentence positioning statement of the brand.
        self.positioning = positioning
        # The main products and services of the brand.
        self.products = products
        # The list of suggested questions for GEO monitoring.
        self.questions = questions
        # The list of web page IDs successfully read during the analysis.
        self.read_page_ids = read_page_ids
        # The list of source document IDs used for the analysis.
        self.source_document_ids = source_document_ids
        # The target audience of the brand.
        self.target_audience = target_audience
        # The brand analysis batch ID.
        self.task_id = task_id
        # The list of web page IDs from which the main content was not read during the analysis.
        self.unread_page_ids = unread_page_ids
        # The writing tone used for content creation.
        self.writing_tone = writing_tone

    def validate(self):
        if self.evidence:
            for v1 in self.evidence:
                 if v1:
                    v1.validate()
        if self.faqs:
            for v1 in self.faqs:
                 if v1:
                    v1.validate()
        if self.impression:
            self.impression.validate()
        if self.questions:
            for v1 in self.questions:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.advantages is not None:
            result['Advantages'] = self.advantages

        if self.base_version is not None:
            result['BaseVersion'] = self.base_version

        if self.description is not None:
            result['Description'] = self.description

        result['Evidence'] = []
        if self.evidence is not None:
            for k1 in self.evidence:
                result['Evidence'].append(k1.to_map() if k1 else None)

        if self.excluded_materials is not None:
            result['ExcludedMaterials'] = self.excluded_materials

        result['Faqs'] = []
        if self.faqs is not None:
            for k1 in self.faqs:
                result['Faqs'].append(k1.to_map() if k1 else None)

        if self.impression is not None:
            result['Impression'] = self.impression.to_map()

        if self.keywords is not None:
            result['Keywords'] = self.keywords

        if self.name is not None:
            result['Name'] = self.name

        if self.positioning is not None:
            result['Positioning'] = self.positioning

        if self.products is not None:
            result['Products'] = self.products

        result['Questions'] = []
        if self.questions is not None:
            for k1 in self.questions:
                result['Questions'].append(k1.to_map() if k1 else None)

        if self.read_page_ids is not None:
            result['ReadPageIds'] = self.read_page_ids

        if self.source_document_ids is not None:
            result['SourceDocumentIds'] = self.source_document_ids

        if self.target_audience is not None:
            result['TargetAudience'] = self.target_audience

        if self.task_id is not None:
            result['TaskId'] = self.task_id

        if self.unread_page_ids is not None:
            result['UnreadPageIds'] = self.unread_page_ids

        if self.writing_tone is not None:
            result['WritingTone'] = self.writing_tone

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Advantages') is not None:
            self.advantages = m.get('Advantages')

        if m.get('BaseVersion') is not None:
            self.base_version = m.get('BaseVersion')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        self.evidence = []
        if m.get('Evidence') is not None:
            for k1 in m.get('Evidence'):
                temp_model = main_models.BrandKnowledgeProfileEvidence()
                self.evidence.append(temp_model.from_map(k1))

        if m.get('ExcludedMaterials') is not None:
            self.excluded_materials = m.get('ExcludedMaterials')

        self.faqs = []
        if m.get('Faqs') is not None:
            for k1 in m.get('Faqs'):
                temp_model = main_models.BrandKnowledgeProfileFaq()
                self.faqs.append(temp_model.from_map(k1))

        if m.get('Impression') is not None:
            temp_model = main_models.BrandKnowledgeProfile()
            self.impression = temp_model.from_map(m.get('Impression'))

        if m.get('Keywords') is not None:
            self.keywords = m.get('Keywords')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Positioning') is not None:
            self.positioning = m.get('Positioning')

        if m.get('Products') is not None:
            self.products = m.get('Products')

        self.questions = []
        if m.get('Questions') is not None:
            for k1 in m.get('Questions'):
                temp_model = main_models.BrandKnowledgeQuestion()
                self.questions.append(temp_model.from_map(k1))

        if m.get('ReadPageIds') is not None:
            self.read_page_ids = m.get('ReadPageIds')

        if m.get('SourceDocumentIds') is not None:
            self.source_document_ids = m.get('SourceDocumentIds')

        if m.get('TargetAudience') is not None:
            self.target_audience = m.get('TargetAudience')

        if m.get('TaskId') is not None:
            self.task_id = m.get('TaskId')

        if m.get('UnreadPageIds') is not None:
            self.unread_page_ids = m.get('UnreadPageIds')

        if m.get('WritingTone') is not None:
            self.writing_tone = m.get('WritingTone')

        return self

