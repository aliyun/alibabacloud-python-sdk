# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SendRCSRequest(DaraModel):
    def __init__(
        self,
        fallback_strategy: str = None,
        out_id: str = None,
        phone_numbers: str = None,
        sign_name: str = None,
        template_code: str = None,
        template_param: str = None,
    ):
        # The fallback configuration for 5G messages. Pass a JSON string to specify the time threshold, target template, and template variables for falling back to text messages.
        # 
        # If `FallbackStrategy` is omitted, the message does not fall back to a text message after a 5G message sending failure.
        # 
        # - `fallbackTimeThreshold` (Object, optional): The fallback time threshold. If `FallbackStrategy` is passed but this field is omitted, the default relative time of 120 minutes is used. If this field is passed, both `type` and `value` are required.
        #   - `type` (String): Set to `RELATIVE` for relative time, or `ABSOLUTE` for absolute time.
        #   - `value`: If `type` is `RELATIVE`, pass an integer from 1 to 4320, in minutes. If `type` is `ABSOLUTE`, pass a string in the `yyyy-MM-dd HH:mm:ss` format.
        # - `fallbackPolicies` (Array, required): The fallback policies. The current list length must be 1. List elements contain the following fields:
        #   - `priority` (Integer, optional): The fallback priority. Currently fixed to 1. Other values are processed as 1.
        #   - `targetSmsType` (String, required): The target fallback type. Currently, only `SMS` (text message) is supported.
        #   - `targetTemplateCode` (String, required): The code of the text message template used for fallback.
        #   - `templateVariables` (Object, optional): The key-value pairs of the fallback template variables. The key names must match the variable names in the template. The system passes them through with the original key names.
        #   - `extraParams` (Object, optional): The extended parameters. For example, provide the signature name through `signName`.
        self.fallback_strategy = fallback_strategy
        # The external transaction extension field, which is carried in the receipt message.
        self.out_id = out_id
        # The 11-digit mobile phone number.
        # 
        # This parameter is required.
        self.phone_numbers = phone_numbers
        # The name of the SMS signature.
        # 
        # This parameter is required.
        self.sign_name = sign_name
        # The template code.
        # 
        # This parameter is required.
        self.template_code = template_code
        # The template parameters in JSON format, such as {"username":"Li","account":"1001112"}.
        self.template_param = template_param

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.fallback_strategy is not None:
            result['FallbackStrategy'] = self.fallback_strategy

        if self.out_id is not None:
            result['OutId'] = self.out_id

        if self.phone_numbers is not None:
            result['PhoneNumbers'] = self.phone_numbers

        if self.sign_name is not None:
            result['SignName'] = self.sign_name

        if self.template_code is not None:
            result['TemplateCode'] = self.template_code

        if self.template_param is not None:
            result['TemplateParam'] = self.template_param

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('FallbackStrategy') is not None:
            self.fallback_strategy = m.get('FallbackStrategy')

        if m.get('OutId') is not None:
            self.out_id = m.get('OutId')

        if m.get('PhoneNumbers') is not None:
            self.phone_numbers = m.get('PhoneNumbers')

        if m.get('SignName') is not None:
            self.sign_name = m.get('SignName')

        if m.get('TemplateCode') is not None:
            self.template_code = m.get('TemplateCode')

        if m.get('TemplateParam') is not None:
            self.template_param = m.get('TemplateParam')

        return self

