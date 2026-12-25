# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ImageTranslationPlusAsyncRequest(DaraModel):
    def __init__(
        self,
        biz_id: str = None,
        domain_hint: str = None,
        glossary: str = None,
        image_url: str = None,
        including_product_area: bool = None,
        source_language: str = None,
        target_language: str = None,
        translating_brand_in_the_product: bool = None,
        use_image_editor: bool = None,
    ):
        # The business order ID of the caller. This ID is recorded when the task is accepted and returned as is when you query the asynchronous task results.
        self.biz_id = biz_id
        # The custom translation style prompt, which includes the translation domain, tone, expression style, and terminology preferences. This parameter is optional. The prompt must be in English and contain no more than 200 words.
        self.domain_hint = domain_hint
        # The ID of the intervention glossary. You must create the glossary in the console and provide its ID. If this parameter is left empty, the translation results are not modified.
        self.glossary = glossary
        # • Image URL: The URL must be publicly accessible.   
        # • Format: PNG, JPEG, JPG, BMP, or WebP.   
        # • Pixels: The aspect ratio must be less than or equal to 10, and the length of a single side must be between 15 pixels and 8,000 pixels.   
        # • File size: The original file size must be less than or equal to 10 MB.
        # 
        # This parameter is required.
        self.image_url = image_url
        # Specifies whether to translate the text on the subject of the image. Default value: false. If you set this parameter to false, subject information such as the product name is protected from being translated.
        self.including_product_area = including_product_area
        # The source language code. Automatic detection is supported when this parameter is set to auto. For supported language pairs, see the sections below.
        # 
        # This parameter is required.
        self.source_language = source_language
        # The target language code. For supported language pairs, see the section below.
        # 
        # This parameter is required.
        self.target_language = target_language
        # Specifies whether to translate the brand names in the image. Default value: false, which indicates that brand names are not translated.
        self.translating_brand_in_the_product = translating_brand_in_the_product
        # Specifies whether to return layout information such as the position, font, and color of the text. If you set this parameter to true, layer information is returned, and you can connect to an image editor for secondary editing. Default value: false. If you set this parameter to true, the response additionally returns the editor protocol Data.GenFiles, which includes the source image SrcImage, editor details EditInfo, and translation results ResultList. For complete fields, refer to the image translation editor protocol.
        self.use_image_editor = use_image_editor

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.biz_id is not None:
            result['BizId'] = self.biz_id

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

        if self.use_image_editor is not None:
            result['UseImageEditor'] = self.use_image_editor

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BizId') is not None:
            self.biz_id = m.get('BizId')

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

        if m.get('UseImageEditor') is not None:
            self.use_image_editor = m.get('UseImageEditor')

        return self

