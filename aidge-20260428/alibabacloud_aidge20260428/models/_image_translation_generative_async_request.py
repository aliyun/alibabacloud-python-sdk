# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ImageTranslationGenerativeAsyncRequest(DaraModel):
    def __init__(
        self,
        domain_hint: str = None,
        glossary: str = None,
        image_url: str = None,
        including_product_area: bool = None,
        source_language: str = None,
        target_language: str = None,
        translating_brand_in_the_product: bool = None,
    ):
        # The custom translation style prompt, which includes the translation domain, tone, expression style, and terminology preferences. The prompt cannot exceed 200 words.
        self.domain_hint = domain_hint
        # The ID of the intervention glossary. You must create the glossary in the console and provide its ID. If this parameter is left empty, the translation results are not modified.
        self.glossary = glossary
        # * Image URL: The image must be accessible over the Internet.   
        # * Format: PNG, JPEG, JPG, BMP, or WebP.   
        # * Resolution and size: The width and height cannot exceed 5,000 × 5,000 pixels. The size of the original file cannot exceed 10 MB.
        # 
        # This parameter is required.
        self.image_url = image_url
        # Specifies whether to translate the text on the subject of the image. Default value: false. If you set this parameter to false, subject information such as the product name is not translated.
        self.including_product_area = including_product_area
        # The source language code. Set this parameter to auto for automatic detection. For supported language pairs, see the following sections.
        # 
        # This parameter is required.
        self.source_language = source_language
        # The target language code. For supported language pairs, see the following sections.
        # 
        # This parameter is required.
        self.target_language = target_language
        # Specifies whether to translate the brand name in the image. Default value: false, which indicates that the brand name is not translated.
        self.translating_brand_in_the_product = translating_brand_in_the_product

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.domain_hint is not None:
            result['DomainHint'] = self.domain_hint

        if self.glossary is not None:
            result['Glossary'] = self.glossary

        if self.image_url is not None:
            result['ImageUrl'] = self.image_url

        if self.including_product_area is not None:
            result['IncludingProductArea'] = self.including_product_area

        if self.source_language is not None:
            result['SourceLanguage'] = self.source_language

        if self.target_language is not None:
            result['TargetLanguage'] = self.target_language

        if self.translating_brand_in_the_product is not None:
            result['TranslatingBrandInTheProduct'] = self.translating_brand_in_the_product

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DomainHint') is not None:
            self.domain_hint = m.get('DomainHint')

        if m.get('Glossary') is not None:
            self.glossary = m.get('Glossary')

        if m.get('ImageUrl') is not None:
            self.image_url = m.get('ImageUrl')

        if m.get('IncludingProductArea') is not None:
            self.including_product_area = m.get('IncludingProductArea')

        if m.get('SourceLanguage') is not None:
            self.source_language = m.get('SourceLanguage')

        if m.get('TargetLanguage') is not None:
            self.target_language = m.get('TargetLanguage')

        if m.get('TranslatingBrandInTheProduct') is not None:
            self.translating_brand_in_the_product = m.get('TranslatingBrandInTheProduct')

        return self

