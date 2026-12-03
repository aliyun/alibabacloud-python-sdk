# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateRCSTemplateRequest(DaraModel):
    def __init__(
        self,
        related_sign_names: str = None,
        template_content: str = None,
        template_format: str = None,
        template_menu: str = None,
        template_name: str = None,
        template_rule: str = None,
        template_type: int = None,
    ):
        # The message signature name.
        # 
        # - Text template: You can specify multiple signatures. Separate multiple signatures with commas (,).
        # 
        # - Rich media template: You can specify only one signature.
        # 
        # This parameter is required.
        self.related_sign_names = related_sign_names
        # The template content.
        # 
        # - For a plain text template, the value is a string.
        # 
        # - For a rich media template, the value is in JSON format or the full variable mode ${Content}. The rich media JSON structure includes a Cards array and a Layout object. For more information, see the TemplateContent rich media template JSON structure below.
        # 
        # This parameter is required.
        self.template_content = template_content
        # The templatetype. Valid values:
        # 
        # - **PLAIN_TEXT**: plain text template.
        # - **RICH_MEDIA**: rich media template.
        # 
        # This parameter is required.
        self.template_format = template_format
        # The floating menu in JSON format. You must pass the complete floating menu JSON with suggestions as the root field, such as {"suggestions":[...]}. For the specific structure and field constraints, see the TemplateMenu floating menu syntax description in the supplementary description of request parameters.
        # 
        # - The full variable mode is supported. That is, TemplateMenu is set to ${param_key}. The variable type must be MENU_ANY, and the variable must exclusively occupy the entire value of TemplateMenu. Concatenation is not allowed.
        # - The embedded menu Cards[].CardMenu within a card also supports the MENU_ANY full variable.
        self.template_menu = template_menu
        # The template name.
        # 
        # This parameter is required.
        self.template_name = template_name
        # The template variable rules in JSON format. The rules must correspond one-to-one with the variables in the template content. The format is {"Variable name 1":"Variable type 1","Variable name 2":"Variable type 2"}. Valid values for the variable type:
        # 
        # - **ANY**: any text variable. Used for Card.Title, Card.Description, or plain text template content. It can be concatenated with constants or other variables.
        # - **MEDIA**: asset code variable. It must exclusively occupy the entire value of the MediaCode field and cannot be concatenated. The value is the asset code (assetCode).
        # - **MENU_ANY**: floating menu full variable. It must exclusively occupy the entire value of TemplateMenu or CardMenu within a card. For example, if TemplateMenu is set to ${menu}, it cannot be concatenated. You must pass the complete menu JSON when sending the message.
        # - **RCS_ANY**: rich media full variable. It must exclusively occupy the entire TemplateContent. That is, TemplateContent is set to ${Content} and cannot be concatenated.
        self.template_rule = template_rule
        # The message type. Valid values:
        # 
        # - **0**: verification code.
        # - **1**: notification message.
        # - **2**: promotional message.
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
        if self.related_sign_names is not None:
            result['RelatedSignNames'] = self.related_sign_names

        if self.template_content is not None:
            result['TemplateContent'] = self.template_content

        if self.template_format is not None:
            result['TemplateFormat'] = self.template_format

        if self.template_menu is not None:
            result['TemplateMenu'] = self.template_menu

        if self.template_name is not None:
            result['TemplateName'] = self.template_name

        if self.template_rule is not None:
            result['TemplateRule'] = self.template_rule

        if self.template_type is not None:
            result['TemplateType'] = self.template_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('RelatedSignNames') is not None:
            self.related_sign_names = m.get('RelatedSignNames')

        if m.get('TemplateContent') is not None:
            self.template_content = m.get('TemplateContent')

        if m.get('TemplateFormat') is not None:
            self.template_format = m.get('TemplateFormat')

        if m.get('TemplateMenu') is not None:
            self.template_menu = m.get('TemplateMenu')

        if m.get('TemplateName') is not None:
            self.template_name = m.get('TemplateName')

        if m.get('TemplateRule') is not None:
            self.template_rule = m.get('TemplateRule')

        if m.get('TemplateType') is not None:
            self.template_type = m.get('TemplateType')

        return self

