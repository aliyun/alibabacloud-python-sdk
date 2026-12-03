# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateChatappTemplateShrinkRequest(DaraModel):
    def __init__(
        self,
        allow_category_change: bool = None,
        category: str = None,
        category_change_paused: bool = None,
        components_shrink: str = None,
        cust_space_id: str = None,
        cust_waba_id: str = None,
        example_shrink: str = None,
        isv_code: str = None,
        language: str = None,
        message_send_ttl_seconds: int = None,
        name: str = None,
        product_set_id: str = None,
        template_type: str = None,
    ):
        # Specifies whether to allow Facebook to automatically change the category of the template to improve the approval rate. This parameter is valid only when TemplateType is set to WHATSAPP.
        self.allow_category_change = allow_category_change
        # The template category.
        # <details>
        # <summary>Valid values for WHATSAPP</summary>
        #  
        # - AUTHENTICATION
        # 
        # > The body must contain a verificationCode variable.
        # - UTILITY
        # - MARKETING
        # 
        # </details>
        # <details>
        # <summary>Valid values for VIBER</summary>
        #  
        # - AUTHENTICATION
        # 
        # > The body must contain a pin variable.
        # - UTILITY
        # - MARKETING
        # 
        # </details>
        # 
        # This parameter is required.
        self.category = category
        # Specifies whether to pause sending the template when a utility template is changed to a marketing template.
        self.category_change_paused = category_change_paused
        # The template content.
        # 
        # This parameter is required.
        self.components_shrink = components_shrink
        # The SpaceId of the ISV sub-customer or the instance ID of the direct customer.
        self.cust_space_id = cust_space_id
        # The WabaId of the ISV customer. This parameter will be deprecated. Use CustSpaceId instead.
        self.cust_waba_id = cust_waba_id
        # The variables in key-value format.
        self.example_shrink = example_shrink
        # The ISV verification code used to verify whether the RAM user is authorized by the ISV.
        self.isv_code = isv_code
        # The language.
        # 
        # This parameter is required.
        self.language = language
        # The validity period of the template message sent in WhatsApp.
        # > Valid values:
        # > - AUTHENTICATION: 30 to 900
        # > - UTILITY: 30 to 43200
        # > - MARKETING: 43200 to 2592000
        self.message_send_ttl_seconds = message_send_ttl_seconds
        # The template name.
        # 
        # This parameter is required.
        self.name = name
        # productSetId
        self.product_set_id = product_set_id
        # The templatetype.
        # 
        # This parameter is required.
        self.template_type = template_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.allow_category_change is not None:
            result['AllowCategoryChange'] = self.allow_category_change

        if self.category is not None:
            result['Category'] = self.category

        if self.category_change_paused is not None:
            result['CategoryChangePaused'] = self.category_change_paused

        if self.components_shrink is not None:
            result['Components'] = self.components_shrink

        if self.cust_space_id is not None:
            result['CustSpaceId'] = self.cust_space_id

        if self.cust_waba_id is not None:
            result['CustWabaId'] = self.cust_waba_id

        if self.example_shrink is not None:
            result['Example'] = self.example_shrink

        if self.isv_code is not None:
            result['IsvCode'] = self.isv_code

        if self.language is not None:
            result['Language'] = self.language

        if self.message_send_ttl_seconds is not None:
            result['MessageSendTtlSeconds'] = self.message_send_ttl_seconds

        if self.name is not None:
            result['Name'] = self.name

        if self.product_set_id is not None:
            result['ProductSetId'] = self.product_set_id

        if self.template_type is not None:
            result['TemplateType'] = self.template_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AllowCategoryChange') is not None:
            self.allow_category_change = m.get('AllowCategoryChange')

        if m.get('Category') is not None:
            self.category = m.get('Category')

        if m.get('CategoryChangePaused') is not None:
            self.category_change_paused = m.get('CategoryChangePaused')

        if m.get('Components') is not None:
            self.components_shrink = m.get('Components')

        if m.get('CustSpaceId') is not None:
            self.cust_space_id = m.get('CustSpaceId')

        if m.get('CustWabaId') is not None:
            self.cust_waba_id = m.get('CustWabaId')

        if m.get('Example') is not None:
            self.example_shrink = m.get('Example')

        if m.get('IsvCode') is not None:
            self.isv_code = m.get('IsvCode')

        if m.get('Language') is not None:
            self.language = m.get('Language')

        if m.get('MessageSendTtlSeconds') is not None:
            self.message_send_ttl_seconds = m.get('MessageSendTtlSeconds')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('ProductSetId') is not None:
            self.product_set_id = m.get('ProductSetId')

        if m.get('TemplateType') is not None:
            self.template_type = m.get('TemplateType')

        return self

