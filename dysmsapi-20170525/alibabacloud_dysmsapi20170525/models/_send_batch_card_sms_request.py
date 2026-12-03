# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SendBatchCardSmsRequest(DaraModel):
    def __init__(
        self,
        card_template_code: str = None,
        card_template_param_json: str = None,
        digital_template_code: str = None,
        digital_template_param_json: str = None,
        fallback_type: str = None,
        out_id: str = None,
        phone_number_json: str = None,
        sign_name_json: str = None,
        sms_template_code: str = None,
        sms_template_param_json: str = None,
        sms_up_extend_code_json: str = None,
        template_code: str = None,
        template_param_json: str = None,
    ):
        # The code of the card message template. On the **Card Message** [Template Management](https://dysms.console.aliyun.com/domestic/card) page in the console, select a card message template code that has **passed the review**.
        # 
        # This parameter is required.
        self.card_template_code = card_template_code
        # The actual values of the variables in the card message template. This parameter is required when the **CardTemplateCode** card message template contains variables.
        # 
        # >If the JSON contains line breaks, process them according to the standard JSON protocol.
        self.card_template_param_json = card_template_param_json
        # The code of the fallback digital message template. This parameter is required when **FallbackType** is set to **DIGITALSMS** for fallback to digital messages.
        # 
        # You can view the digital message template list on the **Domestic Digital Message** [Template Management](https://dysms.console.aliyun.com/domestic/digit) page in the console.
        # >The template must be added and approved.
        self.digital_template_code = digital_template_code
        # The actual values of the variables in the digital message template. This parameter is required when the **DigitalTemplateCode** fallback digital message template contains variables.
        # >If the JSON contains line breaks, process them according to the standard JSON protocol.
        self.digital_template_param_json = digital_template_param_json
        # The fallback type. Valid values:
        # - **SMS**: Falls back to text messages for phone numbers that do not support card messages.
        # - **DIGITALSMS**: Falls back to digital messages for phone numbers that do not support card messages.
        # - **NONE**: No fallback is required.
        # 
        # This parameter is required.
        self.fallback_type = fallback_type
        # The ID reserved for the caller.
        self.out_id = out_id
        # The phone numbers to receive the messages.
        # 
        # This parameter is required.
        self.phone_number_json = phone_number_json
        # The signature names for the messages.
        # You can call the [QuerySmsSignList](https://help.aliyun.com/document_detail/419282.html) operation to query signatures applied for under the current account, or view the signature list in the [SMS Service console](https://dysms.console.aliyun.com/domestic/text/sign).
        # >The signatures must be added and approved. The number of signatures must be the same as the number of phone numbers, and they must correspond one-to-one.
        # 
        # This parameter is required.
        self.sign_name_json = sign_name_json
        # The code of the fallback text message template. This parameter is required when **FallbackType** is set to **SMS** for fallback to text messages.
        # 
        # You can call the [QuerySmsTemplateList](https://help.aliyun.com/document_detail/419288.html) operation to query templates applied for under the current account, or view the template list in the [SMS Service console](https://dysms.console.aliyun.com/domestic/text/template).
        # >The template must be added and approved.
        self.sms_template_code = sms_template_code
        # The actual values of the variables in the text message template. This parameter is required when the **SmsTemplateCode** fallback text message template contains variables.
        # 
        # >If the JSON contains line breaks, process them according to the standard JSON protocol.
        self.sms_template_param_json = sms_template_param_json
        # The upstream message extension code.
        self.sms_up_extend_code_json = sms_up_extend_code_json
        # The code of the custom content template.
        # 
        # The custom content is sent to the terminal in the format of the selected text message template plus the card parsing link. Log on to the [SMS Service console](https://dysms.console.aliyun.com/overview), select **Domestic Messages** or **International/Hong Kong, Macao, and Taiwan Messages**, and view the **Template CODE** on the **Template Management** page.
        # 
        # > - The template must be added and approved. When sending international/Hong Kong, Macao, and Taiwan messages, use the corresponding international message template.
        # > - For example, if the selected text message template content is: You have a message to view, and the card parsing link is: `1*.cn/2**d`, the final delivered content is: `You have a message to view 1*.cn/2**d`. Test and control the character count before sending.
        self.template_code = template_code
        # The actual values of the variables in the custom content template. This parameter is required when the **TemplateCode** contains a message template with variables.
        # 
        # > - If the JSON contains line breaks, process them according to the standard JSON protocol.
        # > - The number of template variable values must be the same as the number of phone numbers and signatures, and they must correspond one-to-one. This indicates that the message with the corresponding signature is sent to the specified phone number, and the variables in the message template are replaced with the corresponding values.
        self.template_param_json = template_param_json

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.card_template_code is not None:
            result['CardTemplateCode'] = self.card_template_code

        if self.card_template_param_json is not None:
            result['CardTemplateParamJson'] = self.card_template_param_json

        if self.digital_template_code is not None:
            result['DigitalTemplateCode'] = self.digital_template_code

        if self.digital_template_param_json is not None:
            result['DigitalTemplateParamJson'] = self.digital_template_param_json

        if self.fallback_type is not None:
            result['FallbackType'] = self.fallback_type

        if self.out_id is not None:
            result['OutId'] = self.out_id

        if self.phone_number_json is not None:
            result['PhoneNumberJson'] = self.phone_number_json

        if self.sign_name_json is not None:
            result['SignNameJson'] = self.sign_name_json

        if self.sms_template_code is not None:
            result['SmsTemplateCode'] = self.sms_template_code

        if self.sms_template_param_json is not None:
            result['SmsTemplateParamJson'] = self.sms_template_param_json

        if self.sms_up_extend_code_json is not None:
            result['SmsUpExtendCodeJson'] = self.sms_up_extend_code_json

        if self.template_code is not None:
            result['TemplateCode'] = self.template_code

        if self.template_param_json is not None:
            result['TemplateParamJson'] = self.template_param_json

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CardTemplateCode') is not None:
            self.card_template_code = m.get('CardTemplateCode')

        if m.get('CardTemplateParamJson') is not None:
            self.card_template_param_json = m.get('CardTemplateParamJson')

        if m.get('DigitalTemplateCode') is not None:
            self.digital_template_code = m.get('DigitalTemplateCode')

        if m.get('DigitalTemplateParamJson') is not None:
            self.digital_template_param_json = m.get('DigitalTemplateParamJson')

        if m.get('FallbackType') is not None:
            self.fallback_type = m.get('FallbackType')

        if m.get('OutId') is not None:
            self.out_id = m.get('OutId')

        if m.get('PhoneNumberJson') is not None:
            self.phone_number_json = m.get('PhoneNumberJson')

        if m.get('SignNameJson') is not None:
            self.sign_name_json = m.get('SignNameJson')

        if m.get('SmsTemplateCode') is not None:
            self.sms_template_code = m.get('SmsTemplateCode')

        if m.get('SmsTemplateParamJson') is not None:
            self.sms_template_param_json = m.get('SmsTemplateParamJson')

        if m.get('SmsUpExtendCodeJson') is not None:
            self.sms_up_extend_code_json = m.get('SmsUpExtendCodeJson')

        if m.get('TemplateCode') is not None:
            self.template_code = m.get('TemplateCode')

        if m.get('TemplateParamJson') is not None:
            self.template_param_json = m.get('TemplateParamJson')

        return self

