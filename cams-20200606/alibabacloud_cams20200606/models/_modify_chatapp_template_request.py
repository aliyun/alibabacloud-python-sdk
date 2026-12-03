# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict

from alibabacloud_cams20200606 import models as main_models
from darabonba.model import DaraModel

class ModifyChatappTemplateRequest(DaraModel):
    def __init__(
        self,
        category: str = None,
        category_change_paused: bool = None,
        components: List[main_models.ModifyChatappTemplateRequestComponents] = None,
        cust_space_id: str = None,
        cust_waba_id: str = None,
        example: Dict[str, str] = None,
        isv_code: str = None,
        language: str = None,
        message_send_ttl_seconds: int = None,
        product_set_id: str = None,
        template_code: str = None,
        template_name: str = None,
        template_type: str = None,
    ):
        # The category of the template when you modify a Viber template. This parameter is invalid when you modify a WhatsApp template.
        self.category = category
        # Specifies whether to pause sending the template when a utility template is changed to a marketing template.
        self.category_change_paused = category_change_paused
        # The list of message template components.
        # 
        # > When Category is set to AUTHENTICATION, Components cannot contain nodes with Type set to HEADER. If Type is set to BODY or FOOTER, the Text content is left empty and automatically generated.
        # 
        # This parameter is required.
        self.components = components
        # The SpaceId of the ISV sub-customer or the instanceId of the direct customer.
        self.cust_space_id = cust_space_id
        # The WabaId of the ISV customer. This parameter is deprecated. Use CustSpaceId instead.
        self.cust_waba_id = cust_waba_id
        # The variables in a key-value structure.
        self.example = example
        # The ISV verification code used to verify whether the RAM user is authorized by the ISV.
        self.isv_code = isv_code
        # The language.
        # 
        # This parameter is required.
        self.language = language
        # The time-to-live (TTL) for sending template messages in WhatsApp. Valid values:
        # - AUTHENTICATION: 30 to 900.
        # - UTILITY: 30 to 43200.
        # - MARKETING: 43200 to 2592000.
        self.message_send_ttl_seconds = message_send_ttl_seconds
        # productSetId
        self.product_set_id = product_set_id
        # The code of the message template.
        self.template_code = template_code
        # The name of the template.
        self.template_name = template_name
        # The templatetype to be modified. Valid values:
        # - WHATSAPP
        # - VIBER
        # Default value: WHATSAPP.
        self.template_type = template_type

    def validate(self):
        if self.components:
            for v1 in self.components:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.category is not None:
            result['Category'] = self.category

        if self.category_change_paused is not None:
            result['CategoryChangePaused'] = self.category_change_paused

        result['Components'] = []
        if self.components is not None:
            for k1 in self.components:
                result['Components'].append(k1.to_map() if k1 else None)

        if self.cust_space_id is not None:
            result['CustSpaceId'] = self.cust_space_id

        if self.cust_waba_id is not None:
            result['CustWabaId'] = self.cust_waba_id

        if self.example is not None:
            result['Example'] = self.example

        if self.isv_code is not None:
            result['IsvCode'] = self.isv_code

        if self.language is not None:
            result['Language'] = self.language

        if self.message_send_ttl_seconds is not None:
            result['MessageSendTtlSeconds'] = self.message_send_ttl_seconds

        if self.product_set_id is not None:
            result['ProductSetId'] = self.product_set_id

        if self.template_code is not None:
            result['TemplateCode'] = self.template_code

        if self.template_name is not None:
            result['TemplateName'] = self.template_name

        if self.template_type is not None:
            result['TemplateType'] = self.template_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Category') is not None:
            self.category = m.get('Category')

        if m.get('CategoryChangePaused') is not None:
            self.category_change_paused = m.get('CategoryChangePaused')

        self.components = []
        if m.get('Components') is not None:
            for k1 in m.get('Components'):
                temp_model = main_models.ModifyChatappTemplateRequestComponents()
                self.components.append(temp_model.from_map(k1))

        if m.get('CustSpaceId') is not None:
            self.cust_space_id = m.get('CustSpaceId')

        if m.get('CustWabaId') is not None:
            self.cust_waba_id = m.get('CustWabaId')

        if m.get('Example') is not None:
            self.example = m.get('Example')

        if m.get('IsvCode') is not None:
            self.isv_code = m.get('IsvCode')

        if m.get('Language') is not None:
            self.language = m.get('Language')

        if m.get('MessageSendTtlSeconds') is not None:
            self.message_send_ttl_seconds = m.get('MessageSendTtlSeconds')

        if m.get('ProductSetId') is not None:
            self.product_set_id = m.get('ProductSetId')

        if m.get('TemplateCode') is not None:
            self.template_code = m.get('TemplateCode')

        if m.get('TemplateName') is not None:
            self.template_name = m.get('TemplateName')

        if m.get('TemplateType') is not None:
            self.template_type = m.get('TemplateType')

        return self

class ModifyChatappTemplateRequestComponents(DaraModel):
    def __init__(
        self,
        add_secret_recommendation: bool = None,
        buttons: List[main_models.ModifyChatappTemplateRequestComponentsButtons] = None,
        caption: str = None,
        cards: List[main_models.ModifyChatappTemplateRequestComponentsCards] = None,
        code_expiration_minutes: int = None,
        duration: int = None,
        file_name: str = None,
        file_type: str = None,
        format: str = None,
        has_expiration: bool = None,
        text: str = None,
        thumb_url: str = None,
        type: str = None,
        url: str = None,
    ):
        # Specifies whether to display a prompt message above the body to remind users not to share the verification code with others. This parameter is valid only for WhatsApp templates where Category is set to Authentication and the component type is Body.
        self.add_secret_recommendation = add_secret_recommendation
        # The list of buttons. This parameter applies only to **BUTTONS** components.
        # 
        # > WhatsApp button limits
        # > - For WhatsApp templates of the MARKETING or UTILITY type, a maximum of 10 buttons are allowed.
        # > - Only one PHONE_NUMBER button is allowed.
        # > - A maximum of two URL buttons are allowed.
        # > - QUICK_REPLY buttons must not be mixed with PHONE_NUMBER or URL buttons.
        self.buttons = buttons
        # The caption. You can add a caption when Type is set to Header and Format is set to IMAGE, DOCUMENT, or VIDEO.
        self.caption = caption
        # The list of carousel template cards.
        self.cards = cards
        # The validity period of the verification code in minutes for WhatsApp authentication templates. This parameter is valid only for WhatsApp messages where Category is set to Authentication and Component Type is set to Footer. This information is displayed in the footer.
        self.code_expiration_minutes = code_expiration_minutes
        # The duration of the Viber video message. Valid values: 0 to 600.
        self.duration = duration
        # The file name. You can specify a file name when Type is set to Header and Format is set to DOCUMENT.
        self.file_name = file_name
        # The file type of the Viber file message.
        self.file_type = file_type
        # The format. Valid values:
        # - TEXT: Text.
        # - IMGAGE: Image.
        # - DOCUMENT: Document.
        # - VIDEO: Video.
        self.format = format
        # Specifies whether the LTO template has an expiration time.
        self.has_expiration = has_expiration
        # The text of the message to be sent.
        self.text = text
        # The thumbnail URL for a Viber video message.
        self.thumb_url = thumb_url
        # The component type. Valid values: BODY, HEADER, FOOTER, and BUTTONS.
        # 
        # This parameter is required.
        self.type = type
        # The media URL.
        self.url = url

    def validate(self):
        if self.buttons:
            for v1 in self.buttons:
                 if v1:
                    v1.validate()
        if self.cards:
            for v1 in self.cards:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.add_secret_recommendation is not None:
            result['AddSecretRecommendation'] = self.add_secret_recommendation

        result['Buttons'] = []
        if self.buttons is not None:
            for k1 in self.buttons:
                result['Buttons'].append(k1.to_map() if k1 else None)

        if self.caption is not None:
            result['Caption'] = self.caption

        result['Cards'] = []
        if self.cards is not None:
            for k1 in self.cards:
                result['Cards'].append(k1.to_map() if k1 else None)

        if self.code_expiration_minutes is not None:
            result['CodeExpirationMinutes'] = self.code_expiration_minutes

        if self.duration is not None:
            result['Duration'] = self.duration

        if self.file_name is not None:
            result['FileName'] = self.file_name

        if self.file_type is not None:
            result['FileType'] = self.file_type

        if self.format is not None:
            result['Format'] = self.format

        if self.has_expiration is not None:
            result['HasExpiration'] = self.has_expiration

        if self.text is not None:
            result['Text'] = self.text

        if self.thumb_url is not None:
            result['ThumbUrl'] = self.thumb_url

        if self.type is not None:
            result['Type'] = self.type

        if self.url is not None:
            result['Url'] = self.url

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AddSecretRecommendation') is not None:
            self.add_secret_recommendation = m.get('AddSecretRecommendation')

        self.buttons = []
        if m.get('Buttons') is not None:
            for k1 in m.get('Buttons'):
                temp_model = main_models.ModifyChatappTemplateRequestComponentsButtons()
                self.buttons.append(temp_model.from_map(k1))

        if m.get('Caption') is not None:
            self.caption = m.get('Caption')

        self.cards = []
        if m.get('Cards') is not None:
            for k1 in m.get('Cards'):
                temp_model = main_models.ModifyChatappTemplateRequestComponentsCards()
                self.cards.append(temp_model.from_map(k1))

        if m.get('CodeExpirationMinutes') is not None:
            self.code_expiration_minutes = m.get('CodeExpirationMinutes')

        if m.get('Duration') is not None:
            self.duration = m.get('Duration')

        if m.get('FileName') is not None:
            self.file_name = m.get('FileName')

        if m.get('FileType') is not None:
            self.file_type = m.get('FileType')

        if m.get('Format') is not None:
            self.format = m.get('Format')

        if m.get('HasExpiration') is not None:
            self.has_expiration = m.get('HasExpiration')

        if m.get('Text') is not None:
            self.text = m.get('Text')

        if m.get('ThumbUrl') is not None:
            self.thumb_url = m.get('ThumbUrl')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        if m.get('Url') is not None:
            self.url = m.get('Url')

        return self

class ModifyChatappTemplateRequestComponentsCards(DaraModel):
    def __init__(
        self,
        card_components: List[main_models.ModifyChatappTemplateRequestComponentsCardsCardComponents] = None,
    ):
        # The list of components in the carousel card.
        # 
        # This parameter is required.
        self.card_components = card_components

    def validate(self):
        if self.card_components:
            for v1 in self.card_components:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['CardComponents'] = []
        if self.card_components is not None:
            for k1 in self.card_components:
                result['CardComponents'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.card_components = []
        if m.get('CardComponents') is not None:
            for k1 in m.get('CardComponents'):
                temp_model = main_models.ModifyChatappTemplateRequestComponentsCardsCardComponents()
                self.card_components.append(temp_model.from_map(k1))

        return self

class ModifyChatappTemplateRequestComponentsCardsCardComponents(DaraModel):
    def __init__(
        self,
        buttons: List[main_models.ModifyChatappTemplateRequestComponentsCardsCardComponentsButtons] = None,
        format: str = None,
        text: str = None,
        type: str = None,
        url: str = None,
    ):
        # The buttons in the carousel card. The button type, name, and order must be consistent across all cards. A maximum of two buttons are allowed per card.
        self.buttons = buttons
        # The format of the header in the carousel template. Only IMAGE and VIDEO are supported. The header must be consistent across all cards. Valid values: IMAGE (image) and VIDEO (video).
        self.format = format
        # The body content of the carousel card.
        self.text = text
        # The component type. Valid values: BODY, HEADER, and BUTTONS.
        # 
        # This parameter is required.
        self.type = type
        # The URL of the image or video in the header.
        self.url = url

    def validate(self):
        if self.buttons:
            for v1 in self.buttons:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Buttons'] = []
        if self.buttons is not None:
            for k1 in self.buttons:
                result['Buttons'].append(k1.to_map() if k1 else None)

        if self.format is not None:
            result['Format'] = self.format

        if self.text is not None:
            result['Text'] = self.text

        if self.type is not None:
            result['Type'] = self.type

        if self.url is not None:
            result['Url'] = self.url

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.buttons = []
        if m.get('Buttons') is not None:
            for k1 in m.get('Buttons'):
                temp_model = main_models.ModifyChatappTemplateRequestComponentsCardsCardComponentsButtons()
                self.buttons.append(temp_model.from_map(k1))

        if m.get('Format') is not None:
            self.format = m.get('Format')

        if m.get('Text') is not None:
            self.text = m.get('Text')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        if m.get('Url') is not None:
            self.url = m.get('Url')

        return self

class ModifyChatappTemplateRequestComponentsCardsCardComponentsButtons(DaraModel):
    def __init__(
        self,
        phone_number: str = None,
        text: str = None,
        type: str = None,
        url: str = None,
        url_type: str = None,
    ):
        # The phone number.
        self.phone_number = phone_number
        # The button text.
        self.text = text
        # The button type of the carousel template. Valid values: URL, PHONE_NUMBER, and QUICK_REPLY.
        # 
        # This parameter is required.
        self.type = type
        # The URL to be accessed when the button is clicked.
        self.url = url
        # The URL type. Valid values: static and dynamic.
        self.url_type = url_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.phone_number is not None:
            result['PhoneNumber'] = self.phone_number

        if self.text is not None:
            result['Text'] = self.text

        if self.type is not None:
            result['Type'] = self.type

        if self.url is not None:
            result['Url'] = self.url

        if self.url_type is not None:
            result['UrlType'] = self.url_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('PhoneNumber') is not None:
            self.phone_number = m.get('PhoneNumber')

        if m.get('Text') is not None:
            self.text = m.get('Text')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        if m.get('Url') is not None:
            self.url = m.get('Url')

        if m.get('UrlType') is not None:
            self.url_type = m.get('UrlType')

        return self

class ModifyChatappTemplateRequestComponentsButtons(DaraModel):
    def __init__(
        self,
        autofill_text: str = None,
        coupon_code: str = None,
        flow_action: str = None,
        flow_id: str = None,
        is_opt_out: bool = None,
        navigate_screen: str = None,
        package_name: str = None,
        phone_number: str = None,
        signature_hash: str = None,
        supported_apps: List[main_models.ModifyChatappTemplateRequestComponentsButtonsSupportedApps] = None,
        text: str = None,
        ttl_minutes: int = None,
        type: str = None,
        url: str = None,
        url_type: str = None,
    ):
        # The button text for the WhatsApp autofill operation. This parameter is required for WhatsApp templates where Category is set to Authentication and Button Type is set to ONE_TAP.
        self.autofill_text = autofill_text
        # The coupon code.
        self.coupon_code = coupon_code
        # The flow data event type. Valid values: NAVIGATE and DATA_EXCHANGE.
        self.flow_action = flow_action
        # Flow id
        self.flow_id = flow_id
        # Specifies whether the button is a marketing opt-out button. This parameter is valid only for WhatsApp templates where Category is set to Marketing and Button Type is set to QUICK_REPLY. If a customer clicks this button and send control operations are configured on the Chat App Message Service platform, subsequent marketing messages are not sent to the customer.
        self.is_opt_out = is_opt_out
        # The navigation screen. This parameter is required when FlowAction is set to NAVIGATE.
        self.navigate_screen = navigate_screen
        # The package name of the application invoked by WhatsApp. This parameter is valid for WhatsApp templates where Category is set to Authentication and Button Type is set to ONE_TAP or ZERO_TAP.
        self.package_name = package_name
        # The phone number.
        self.phone_number = phone_number
        # The signature hash value of the application invoked by WhatsApp. This parameter is valid for WhatsApp templates where Category is set to Authentication and Button Type is set to ONE_TAP or ZERO_TAP.
        self.signature_hash = signature_hash
        # The applications supported by the ONE_TAP or ZERO_TAP verification code.
        self.supported_apps = supported_apps
        # The text of the message to be sent.
        self.text = text
        # The validity period.
        self.ttl_minutes = ttl_minutes
        # The button type. Valid values: PHONE_NUMBER (phone number), URL (web page button), and QUICK_REPLY (quick reply).
        # 
        # This parameter is required.
        self.type = type
        # The URL to be accessed when the button is clicked.
        self.url = url
        # The URL type. Valid values: static and dynamic.
        self.url_type = url_type

    def validate(self):
        if self.supported_apps:
            for v1 in self.supported_apps:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.autofill_text is not None:
            result['AutofillText'] = self.autofill_text

        if self.coupon_code is not None:
            result['CouponCode'] = self.coupon_code

        if self.flow_action is not None:
            result['FlowAction'] = self.flow_action

        if self.flow_id is not None:
            result['FlowId'] = self.flow_id

        if self.is_opt_out is not None:
            result['IsOptOut'] = self.is_opt_out

        if self.navigate_screen is not None:
            result['NavigateScreen'] = self.navigate_screen

        if self.package_name is not None:
            result['PackageName'] = self.package_name

        if self.phone_number is not None:
            result['PhoneNumber'] = self.phone_number

        if self.signature_hash is not None:
            result['SignatureHash'] = self.signature_hash

        result['SupportedApps'] = []
        if self.supported_apps is not None:
            for k1 in self.supported_apps:
                result['SupportedApps'].append(k1.to_map() if k1 else None)

        if self.text is not None:
            result['Text'] = self.text

        if self.ttl_minutes is not None:
            result['TtlMinutes'] = self.ttl_minutes

        if self.type is not None:
            result['Type'] = self.type

        if self.url is not None:
            result['Url'] = self.url

        if self.url_type is not None:
            result['UrlType'] = self.url_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AutofillText') is not None:
            self.autofill_text = m.get('AutofillText')

        if m.get('CouponCode') is not None:
            self.coupon_code = m.get('CouponCode')

        if m.get('FlowAction') is not None:
            self.flow_action = m.get('FlowAction')

        if m.get('FlowId') is not None:
            self.flow_id = m.get('FlowId')

        if m.get('IsOptOut') is not None:
            self.is_opt_out = m.get('IsOptOut')

        if m.get('NavigateScreen') is not None:
            self.navigate_screen = m.get('NavigateScreen')

        if m.get('PackageName') is not None:
            self.package_name = m.get('PackageName')

        if m.get('PhoneNumber') is not None:
            self.phone_number = m.get('PhoneNumber')

        if m.get('SignatureHash') is not None:
            self.signature_hash = m.get('SignatureHash')

        self.supported_apps = []
        if m.get('SupportedApps') is not None:
            for k1 in m.get('SupportedApps'):
                temp_model = main_models.ModifyChatappTemplateRequestComponentsButtonsSupportedApps()
                self.supported_apps.append(temp_model.from_map(k1))

        if m.get('Text') is not None:
            self.text = m.get('Text')

        if m.get('TtlMinutes') is not None:
            self.ttl_minutes = m.get('TtlMinutes')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        if m.get('Url') is not None:
            self.url = m.get('Url')

        if m.get('UrlType') is not None:
            self.url_type = m.get('UrlType')

        return self

class ModifyChatappTemplateRequestComponentsButtonsSupportedApps(DaraModel):
    def __init__(
        self,
        package_name: str = None,
        signature_hash: str = None,
    ):
        # The package name of the application invoked by WhatsApp. This parameter is valid for WhatsApp templates where Category is set to Authentication and Button Type is set to ONE_TAP or ZERO_TAP.
        self.package_name = package_name
        # The signature hash value of the application invoked by WhatsApp. This parameter is valid for WhatsApp templates where Category is set to Authentication and Button Type is set to ONE_TAP or ZERO_TAP.
        self.signature_hash = signature_hash

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.package_name is not None:
            result['PackageName'] = self.package_name

        if self.signature_hash is not None:
            result['SignatureHash'] = self.signature_hash

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('PackageName') is not None:
            self.package_name = m.get('PackageName')

        if m.get('SignatureHash') is not None:
            self.signature_hash = m.get('SignatureHash')

        return self

