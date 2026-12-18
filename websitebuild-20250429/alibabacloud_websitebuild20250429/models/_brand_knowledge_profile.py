# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_websitebuild20250429 import models as main_models
from darabonba.model import DaraModel

class BrandKnowledgeProfile(DaraModel):
    def __init__(
        self,
        advantages: str = None,
        competitors: List[main_models.BrandKnowledgeCompetitor] = None,
        customers: str = None,
        faqs: List[main_models.BrandKnowledgeFaq] = None,
        gaps: main_models.BrandKnowledgeGaps = None,
        identifier_list: List[str] = None,
        identity: str = None,
        keywords: List[str] = None,
        offerings: str = None,
        perception: str = None,
        positioning: str = None,
        products: str = None,
        target_audience: str = None,
        writing_tone: str = None,
    ):
        # The differentiated advantages of the brand.
        self.advantages = advantages
        # The confirmed competitors.
        self.competitors = competitors
        # The target customer description.
        self.customers = customers
        # The list of brand FAQs with answers.
        self.faqs = faqs
        # The profile gaps and obvious conflicts.
        self.gaps = gaps
        # The confirmed brand aliases.
        self.identifier_list = identifier_list
        # The brand identity description.
        self.identity = identity
        # The list of core brand keywords.
        self.keywords = keywords
        # The products and services description.
        self.offerings = offerings
        # The brand perception based on the profile.
        self.perception = perception
        # The one-sentence brand positioning.
        self.positioning = positioning
        # The main brand products and services.
        self.products = products
        # The target audience of the brand.
        self.target_audience = target_audience
        # The writing tone for content creation.
        self.writing_tone = writing_tone

    def validate(self):
        if self.competitors:
            for v1 in self.competitors:
                 if v1:
                    v1.validate()
        if self.faqs:
            for v1 in self.faqs:
                 if v1:
                    v1.validate()
        if self.gaps:
            self.gaps.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.advantages is not None:
            result['Advantages'] = self.advantages

        result['Competitors'] = []
        if self.competitors is not None:
            for k1 in self.competitors:
                result['Competitors'].append(k1.to_map() if k1 else None)

        if self.customers is not None:
            result['Customers'] = self.customers

        result['Faqs'] = []
        if self.faqs is not None:
            for k1 in self.faqs:
                result['Faqs'].append(k1.to_map() if k1 else None)

        if self.gaps is not None:
            result['Gaps'] = self.gaps.to_map()

        if self.identifier_list is not None:
            result['IdentifierList'] = self.identifier_list

        if self.identity is not None:
            result['Identity'] = self.identity

        if self.keywords is not None:
            result['Keywords'] = self.keywords

        if self.offerings is not None:
            result['Offerings'] = self.offerings

        if self.perception is not None:
            result['Perception'] = self.perception

        if self.positioning is not None:
            result['Positioning'] = self.positioning

        if self.products is not None:
            result['Products'] = self.products

        if self.target_audience is not None:
            result['TargetAudience'] = self.target_audience

        if self.writing_tone is not None:
            result['WritingTone'] = self.writing_tone

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Advantages') is not None:
            self.advantages = m.get('Advantages')

        self.competitors = []
        if m.get('Competitors') is not None:
            for k1 in m.get('Competitors'):
                temp_model = main_models.BrandKnowledgeCompetitor()
                self.competitors.append(temp_model.from_map(k1))

        if m.get('Customers') is not None:
            self.customers = m.get('Customers')

        self.faqs = []
        if m.get('Faqs') is not None:
            for k1 in m.get('Faqs'):
                temp_model = main_models.BrandKnowledgeFaq()
                self.faqs.append(temp_model.from_map(k1))

        if m.get('Gaps') is not None:
            temp_model = main_models.BrandKnowledgeGaps()
            self.gaps = temp_model.from_map(m.get('Gaps'))

        if m.get('IdentifierList') is not None:
            self.identifier_list = m.get('IdentifierList')

        if m.get('Identity') is not None:
            self.identity = m.get('Identity')

        if m.get('Keywords') is not None:
            self.keywords = m.get('Keywords')

        if m.get('Offerings') is not None:
            self.offerings = m.get('Offerings')

        if m.get('Perception') is not None:
            self.perception = m.get('Perception')

        if m.get('Positioning') is not None:
            self.positioning = m.get('Positioning')

        if m.get('Products') is not None:
            self.products = m.get('Products')

        if m.get('TargetAudience') is not None:
            self.target_audience = m.get('TargetAudience')

        if m.get('WritingTone') is not None:
            self.writing_tone = m.get('WritingTone')

        return self

