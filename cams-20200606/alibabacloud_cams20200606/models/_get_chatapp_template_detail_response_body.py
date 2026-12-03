# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict

from alibabacloud_cams20200606 import models as main_models
from darabonba.model import DaraModel

class GetChatappTemplateDetailResponseBody(DaraModel):
    def __init__(
        self,
        access_denied_detail: str = None,
        code: str = None,
        data: main_models.GetChatappTemplateDetailResponseBodyData = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The details of the access denied error.
        self.access_denied_detail = access_denied_detail
        # The request status code.
        # 
        # - A value of OK indicates that the request is successful.
        # 
        # - For other error codes, see [Error codes](https://help.aliyun.com/document_detail/196974.html).
        self.code = code
        # The response data.
        self.data = data
        # The error message.
        self.message = message
        # The request ID.
        self.request_id = request_id
        # Indicates whether the request is successful.
        self.success = success

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.access_denied_detail is not None:
            result['AccessDeniedDetail'] = self.access_denied_detail

        if self.code is not None:
            result['Code'] = self.code

        if self.data is not None:
            result['Data'] = self.data.to_map()

        if self.message is not None:
            result['Message'] = self.message

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccessDeniedDetail') is not None:
            self.access_denied_detail = m.get('AccessDeniedDetail')

        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Data') is not None:
            temp_model = main_models.GetChatappTemplateDetailResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class GetChatappTemplateDetailResponseBodyData(DaraModel):
    def __init__(
        self,
        allow_send: bool = None,
        audit_status: str = None,
        category: str = None,
        category_change_paused: bool = None,
        components: List[main_models.GetChatappTemplateDetailResponseBodyDataComponents] = None,
        example: Dict[str, str] = None,
        language: str = None,
        message_send_ttl_seconds: int = None,
        name: str = None,
        product_set_id: str = None,
        quality_score: str = None,
        reason: str = None,
        template_code: str = None,
        template_type: str = None,
    ):
        # Indicates whether the current template can be sent. This parameter is valid only for marketing templates.
        self.allow_send = allow_send
        # The review status. Valid values:
        # 
        # - **pass**: Approved.
        # 
        # - **fail**: Rejected.
        # 
        # - **auditing**: Under review.
        # 
        # - **unaudit**: Review suspended.
        self.audit_status = audit_status
        # The WhatsApp template categorization. Valid values:
        # 
        # - **UTILITY**: Transaction-related.
        # 
        # - **MARKETING**: Marketing template.
        # 
        # - **AUTHENTICATION**: Identity verification.
        # 
        # Viber template categorization:
        # 
        # - **UTILITY**: Transaction-related.
        # 
        # - **MARKETING**: Marketing template.
        # 
        # - **AUTHENTICATION**: Identity verification.
        self.category = category
        # Indicates whether the sending of the template is paused when a utility template is changed to a marketing template.
        self.category_change_paused = category_change_paused
        # The list of message template components.
        self.components = components
        # The variable example.
        self.example = example
        # The language of the template. For more information about language codes, see [Language codes](https://help.aliyun.com/document_detail/463420.html).
        self.language = language
        # The time-to-live (TTL) in seconds for messages sent by using WhatsApp authentication templates.
        self.message_send_ttl_seconds = message_send_ttl_seconds
        # The name of the template.
        self.name = name
        # productSetId
        self.product_set_id = product_set_id
        # The template quality. Valid values:
        # - RED: Low quality.
        # - YELLOW: Medium quality.
        # - UNKNOWN: Unknown quality.
        # - GREEN: High quality.
        self.quality_score = quality_score
        # The reason why the template was rejected.
        self.reason = reason
        # The template code.
        self.template_code = template_code
        # The templatetype. Valid values:
        # 
        # - **WHATSAPP**
        # 
        # - **VIBER**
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
        if self.allow_send is not None:
            result['AllowSend'] = self.allow_send

        if self.audit_status is not None:
            result['AuditStatus'] = self.audit_status

        if self.category is not None:
            result['Category'] = self.category

        if self.category_change_paused is not None:
            result['CategoryChangePaused'] = self.category_change_paused

        result['Components'] = []
        if self.components is not None:
            for k1 in self.components:
                result['Components'].append(k1.to_map() if k1 else None)

        if self.example is not None:
            result['Example'] = self.example

        if self.language is not None:
            result['Language'] = self.language

        if self.message_send_ttl_seconds is not None:
            result['MessageSendTtlSeconds'] = self.message_send_ttl_seconds

        if self.name is not None:
            result['Name'] = self.name

        if self.product_set_id is not None:
            result['ProductSetId'] = self.product_set_id

        if self.quality_score is not None:
            result['QualityScore'] = self.quality_score

        if self.reason is not None:
            result['Reason'] = self.reason

        if self.template_code is not None:
            result['TemplateCode'] = self.template_code

        if self.template_type is not None:
            result['TemplateType'] = self.template_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AllowSend') is not None:
            self.allow_send = m.get('AllowSend')

        if m.get('AuditStatus') is not None:
            self.audit_status = m.get('AuditStatus')

        if m.get('Category') is not None:
            self.category = m.get('Category')

        if m.get('CategoryChangePaused') is not None:
            self.category_change_paused = m.get('CategoryChangePaused')

        self.components = []
        if m.get('Components') is not None:
            for k1 in m.get('Components'):
                temp_model = main_models.GetChatappTemplateDetailResponseBodyDataComponents()
                self.components.append(temp_model.from_map(k1))

        if m.get('Example') is not None:
            self.example = m.get('Example')

        if m.get('Language') is not None:
            self.language = m.get('Language')

        if m.get('MessageSendTtlSeconds') is not None:
            self.message_send_ttl_seconds = m.get('MessageSendTtlSeconds')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('ProductSetId') is not None:
            self.product_set_id = m.get('ProductSetId')

        if m.get('QualityScore') is not None:
            self.quality_score = m.get('QualityScore')

        if m.get('Reason') is not None:
            self.reason = m.get('Reason')

        if m.get('TemplateCode') is not None:
            self.template_code = m.get('TemplateCode')

        if m.get('TemplateType') is not None:
            self.template_type = m.get('TemplateType')

        return self

class GetChatappTemplateDetailResponseBodyDataComponents(DaraModel):
    def __init__(
        self,
        add_secret_recommendation: bool = None,
        buttons: List[main_models.GetChatappTemplateDetailResponseBodyDataComponentsButtons] = None,
        caption: str = None,
        cards: List[main_models.GetChatappTemplateDetailResponseBodyDataComponentsCards] = None,
        code_expiration_minutes: int = None,
        duration: int = None,
        file_name: str = None,
        file_type: str = None,
        format: str = None,
        latitude: str = None,
        location_address: str = None,
        location_name: str = None,
        longitude: str = None,
        offer_expiration_time_ms: str = None,
        text: str = None,
        thumb_url: str = None,
        type: str = None,
        url: str = None,
        has_expiration: bool = None,
    ):
        # Indicates whether to display a security recommendation above the body to remind users not to share the verification code with others. This parameter is valid only for WhatsApp templates whose category is AUTHENTICATION and component type is BODY.
        self.add_secret_recommendation = add_secret_recommendation
        # The list of buttons. This parameter is valid only for the **BUTTONS** component.
        # 
        # > WhatsApp button limits
        # > - For MARKETING or UTILITY templates, a maximum of 10 buttons are allowed.
        # > - Only one PHONE_NUMBER button is allowed.
        # > - A maximum of two URL buttons are allowed.
        # > - QUICK_REPLY buttons cannot be mixed with PHONE_NUMBER or URL buttons in an unordered manner.
        self.buttons = buttons
        # The description of the file.
        self.caption = caption
        # The list of carousel cards.
        self.cards = cards
        # The validity period of the verification code in minutes for WhatsApp authentication templates. This is valid only for WhatsApp messages where the category is Authentication and the component type is Footer. This information is displayed in the footer.
        self.code_expiration_minutes = code_expiration_minutes
        # The video duration in seconds for Viber video messages. Valid values: 0 to 600.
        self.duration = duration
        # The name of the file.
        self.file_name = file_name
        # The file type for Viber file messages.
        self.file_type = file_type
        # The format.
        self.format = format
        # The latitude of the location.
        self.latitude = latitude
        # The address of the location.
        self.location_address = location_address
        # The name of the location.
        self.location_name = location_name
        # The longitude of the location.
        self.longitude = longitude
        # The offer expiration variable for limited-time offer (LTO) templates.
        self.offer_expiration_time_ms = offer_expiration_time_ms
        # The text of the message to send.
        self.text = text
        # The thumbnail URL for Viber video messages.
        self.thumb_url = thumb_url
        # The component type. Valid values:
        # 
        # - **BODY**
        # 
        # - **HEADER**
        # 
        # - **FOOTER**
        # 
        # - **BUTTONS**
        # 
        # - **CAROUSEL**
        # 
        # - **LIMITED_TIME_OFFER**
        # 
        # > - For WhatsApp templates, the **BODY** component cannot exceed 1,024 characters. The **HEADER** and **FOOTER** components cannot exceed 60 characters.
        # > - For Viber templates, the **FOOTER**, **CAROUSEL**, and **LIMITED_TIME_OFFER** types are invalid.
        # > - In Viber templates, images, videos, and files are placed in the **HEADER**. The client displays the image below the text.
        self.type = type
        # The media URL.
        self.url = url
        # Specifies whether the offer code has an expiration time in LTO templates.
        self.has_expiration = has_expiration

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

        if self.latitude is not None:
            result['Latitude'] = self.latitude

        if self.location_address is not None:
            result['LocationAddress'] = self.location_address

        if self.location_name is not None:
            result['LocationName'] = self.location_name

        if self.longitude is not None:
            result['Longitude'] = self.longitude

        if self.offer_expiration_time_ms is not None:
            result['OfferExpirationTimeMs'] = self.offer_expiration_time_ms

        if self.text is not None:
            result['Text'] = self.text

        if self.thumb_url is not None:
            result['ThumbUrl'] = self.thumb_url

        if self.type is not None:
            result['Type'] = self.type

        if self.url is not None:
            result['Url'] = self.url

        if self.has_expiration is not None:
            result['hasExpiration'] = self.has_expiration

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AddSecretRecommendation') is not None:
            self.add_secret_recommendation = m.get('AddSecretRecommendation')

        self.buttons = []
        if m.get('Buttons') is not None:
            for k1 in m.get('Buttons'):
                temp_model = main_models.GetChatappTemplateDetailResponseBodyDataComponentsButtons()
                self.buttons.append(temp_model.from_map(k1))

        if m.get('Caption') is not None:
            self.caption = m.get('Caption')

        self.cards = []
        if m.get('Cards') is not None:
            for k1 in m.get('Cards'):
                temp_model = main_models.GetChatappTemplateDetailResponseBodyDataComponentsCards()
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

        if m.get('Latitude') is not None:
            self.latitude = m.get('Latitude')

        if m.get('LocationAddress') is not None:
            self.location_address = m.get('LocationAddress')

        if m.get('LocationName') is not None:
            self.location_name = m.get('LocationName')

        if m.get('Longitude') is not None:
            self.longitude = m.get('Longitude')

        if m.get('OfferExpirationTimeMs') is not None:
            self.offer_expiration_time_ms = m.get('OfferExpirationTimeMs')

        if m.get('Text') is not None:
            self.text = m.get('Text')

        if m.get('ThumbUrl') is not None:
            self.thumb_url = m.get('ThumbUrl')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        if m.get('Url') is not None:
            self.url = m.get('Url')

        if m.get('hasExpiration') is not None:
            self.has_expiration = m.get('hasExpiration')

        return self

class GetChatappTemplateDetailResponseBodyDataComponentsCards(DaraModel):
    def __init__(
        self,
        card_components: List[main_models.GetChatappTemplateDetailResponseBodyDataComponentsCardsCardComponents] = None,
    ):
        # The list of card controls.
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
                temp_model = main_models.GetChatappTemplateDetailResponseBodyDataComponentsCardsCardComponents()
                self.card_components.append(temp_model.from_map(k1))

        return self

class GetChatappTemplateDetailResponseBodyDataComponentsCardsCardComponents(DaraModel):
    def __init__(
        self,
        buttons: List[main_models.GetChatappTemplateDetailResponseBodyDataComponentsCardsCardComponentsButtons] = None,
        format: str = None,
        text: str = None,
        type: str = None,
        url: str = None,
    ):
        # The list of card buttons.
        self.buttons = buttons
        # The header type for carousel templates. Only IMAGE and VIDEO are supported. The header must be consistent across all cards.
        self.format = format
        # The text content of the card.
        self.text = text
        # The component type.
        self.type = type
        # The web address.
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
                temp_model = main_models.GetChatappTemplateDetailResponseBodyDataComponentsCardsCardComponentsButtons()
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

class GetChatappTemplateDetailResponseBodyDataComponentsCardsCardComponentsButtons(DaraModel):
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
        # The button content.
        self.text = text
        # The button type for carousel templates. Valid values: URL, PHONE_NUMBER, and QUICK_REQLY.
        self.type = type
        # The URL to visit after the button is clicked.
        self.url = url
        # The URL type. Valid values:
        # - static: Static.
        # - dynamic: Dynamic.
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

class GetChatappTemplateDetailResponseBodyDataComponentsButtons(DaraModel):
    def __init__(
        self,
        autofill_text: str = None,
        coupon_code: str = None,
        extend_attrs: main_models.GetChatappTemplateDetailResponseBodyDataComponentsButtonsExtendAttrs = None,
        flow_action: str = None,
        flow_id: str = None,
        is_opt_out: bool = None,
        navigate_screen: str = None,
        package_name: str = None,
        phone_number: str = None,
        signature_hash: str = None,
        supported_apps: List[main_models.GetChatappTemplateDetailResponseBodyDataComponentsButtonsSupportedApps] = None,
        text: str = None,
        ttl_minutes: int = None,
        type: str = None,
        url: str = None,
        url_type: str = None,
    ):
        # The button text for the WhatsApp autofill operation. This parameter is required for WhatsApp templates whose category is AUTHENTICATION and button type is ONE_TAP.
        self.autofill_text = autofill_text
        # The coupon code.
        self.coupon_code = coupon_code
        # The extended attributes.
        self.extend_attrs = extend_attrs
        # The flow data event type. Valid values:
        # 
        # - NAVIGATE: Navigation.
        # 
        # - DATA_EXCHANGE: Data exchange.
        self.flow_action = flow_action
        # Flow ID
        self.flow_id = flow_id
        # Indicates whether the button is a marketing opt-out button. This parameter is valid only for WhatsApp templates whose category is MARKETING and button type is QUICK_REPLY. If a customer clicks this button and send control operations are configured on the Chat App Message Service platform, subsequent marketing messages are not sent to the customer.
        self.is_opt_out = is_opt_out
        # The navigation screen. This parameter is required when FlowAction is set to NAVIGATE.
        self.navigate_screen = navigate_screen
        # The package name of the application invoked by WhatsApp. This parameter is required for WhatsApp templates whose category is AUTHENTICATION and button type is ONE_TAP.
        self.package_name = package_name
        # The phone number. This parameter is valid only when the button type is **PHONE_NUMBER**.
        self.phone_number = phone_number
        # The signature hash value of the application invoked by WhatsApp. This parameter is required for WhatsApp templates whose category is AUTHENTICATION and button type is ONE_TAP.
        self.signature_hash = signature_hash
        # The applications supported by the ONE_TAP or ZERO_TAP verification code.
        self.supported_apps = supported_apps
        # The display name of the button.
        self.text = text
        # The validity period.
        self.ttl_minutes = ttl_minutes
        # The button type. Valid values:
        # 
        # - **PHONE_NUMBER**: Call button.
        # 
        # - **URL**: URL button.
        # 
        # - **QUICK_REPLY**: Quick reply button.
        # 
        # - **COPY_CODE**: Copy verification code or coupon code button.
        # 
        # - **ONE_TAP**: Autofill button for AUTHENTICATION templates.
        # 
        # - **ZERO_TAP**: Autofill button for AUTHENTICATION templates.
        # 
        # - **MPM**: Multi-product message.
        # 
        # - **CATALOG**: Catalog.
        # 
        # - **FLOW**: Open WhatsApp flow.
        # 
        # > - For WhatsApp templates whose category is AUTHENTICATION, only one button is allowed, and the type must be COPY_CODE or ONE_TAP. If the type is COPY_CODE, Text is required. If the type is ONE_TAP, Text (displayed when the target application is not installed on the terminal, indicating the name of the copy verification code button), SignatureHash, PackageName, and AutofillText are required.
        # > - For Viber templates, only one button is allowed, and the type must be URL.
        self.type = type
        # The URL to be accessed when the link button is clicked.
        self.url = url
        # The URL type. Valid values:
        # 
        # - **static**: Static.
        # 
        # - **dynamic**: Dynamic.
        self.url_type = url_type

    def validate(self):
        if self.extend_attrs:
            self.extend_attrs.validate()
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

        if self.extend_attrs is not None:
            result['ExtendAttrs'] = self.extend_attrs.to_map()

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

        if m.get('ExtendAttrs') is not None:
            temp_model = main_models.GetChatappTemplateDetailResponseBodyDataComponentsButtonsExtendAttrs()
            self.extend_attrs = temp_model.from_map(m.get('ExtendAttrs'))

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
                temp_model = main_models.GetChatappTemplateDetailResponseBodyDataComponentsButtonsSupportedApps()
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

class GetChatappTemplateDetailResponseBodyDataComponentsButtonsSupportedApps(DaraModel):
    def __init__(
        self,
        package_name: str = None,
        signature_hash: str = None,
    ):
        # The package name.
        self.package_name = package_name
        # The package signature hash.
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

class GetChatappTemplateDetailResponseBodyDataComponentsButtonsExtendAttrs(DaraModel):
    def __init__(
        self,
        action: str = None,
        intent_code: str = None,
        next_language_code: str = None,
        next_template_code: str = None,
        next_template_name: str = None,
    ):
        # The event type.
        self.action = action
        # The intent code.
        self.intent_code = intent_code
        # The language of the next template.
        self.next_language_code = next_language_code
        # The code of the next template.
        self.next_template_code = next_template_code
        # The name of the next template.
        self.next_template_name = next_template_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.action is not None:
            result['Action'] = self.action

        if self.intent_code is not None:
            result['IntentCode'] = self.intent_code

        if self.next_language_code is not None:
            result['NextLanguageCode'] = self.next_language_code

        if self.next_template_code is not None:
            result['NextTemplateCode'] = self.next_template_code

        if self.next_template_name is not None:
            result['NextTemplateName'] = self.next_template_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Action') is not None:
            self.action = m.get('Action')

        if m.get('IntentCode') is not None:
            self.intent_code = m.get('IntentCode')

        if m.get('NextLanguageCode') is not None:
            self.next_language_code = m.get('NextLanguageCode')

        if m.get('NextTemplateCode') is not None:
            self.next_template_code = m.get('NextTemplateCode')

        if m.get('NextTemplateName') is not None:
            self.next_template_name = m.get('NextTemplateName')

        return self

