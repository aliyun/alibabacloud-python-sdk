# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ModifySmsTemplateRequest(DaraModel):
    def __init__(
        self,
        owner_id: int = None,
        remark: str = None,
        resource_owner_account: str = None,
        resource_owner_id: int = None,
        template_code: str = None,
        template_content: str = None,
        template_name: str = None,
        template_type: int = None,
    ):
        self.owner_id = owner_id
        # The application description for the SMS template. The description can be up to 100 characters in length.
        # 
        # This is reference information for template review. A complete application description helps reviewers understand your business scenarios and improves review efficiency. Guidelines:
        # 
        # - You can provide the usage scenarios of your launched business.
        # - You can provide SMS examples in real scenarios to reflect your business scenarios.
        # - You can provide the parameter passing content of variables to describe the business usage scenarios in detail and explain the reasons for choosing the variable attributes.
        # - You can provide website links, ICP-filed domain names, or app store download links for your actual business.
        # - For logon scenarios, you can provide a test account and password.
        # 
        # This parameter is required.
        self.remark = remark
        self.resource_owner_account = resource_owner_account
        self.resource_owner_id = resource_owner_id
        # The code of the SMS template that failed the review.
        # 
        # - Call the [QuerySmsTemplateList](https://help.aliyun.com/document_detail/419288.html) API operation to obtain the code of the SMS template that failed the review.
        # - View the code of the SMS template that failed the review on the [Template Management](https://dysms.console.aliyun.com/domestic/text/template) page.
        # 
        # This parameter is required.
        self.template_code = template_code
        # The template content. The content can be up to 500 characters in length.
        # 
        # The template content and variable content must comply with the [SMS template specifications](https://help.aliyun.com/document_detail/463161.html). Otherwise, the template fails the review. You can also view common template examples on the [Apply for Template](https://dysms.console.aliyun.com/domestic/text/template/add) page. Using example templates can improve review efficiency and success rate. For variable specifications, see [Variable specifications for the TemplateContent parameter](https://help.aliyun.com/document_detail/2806243.html).
        # 
        # This parameter is required.
        self.template_content = template_content
        # The template name. The name must be 1 to 30 characters in length.
        # 
        # This parameter is required.
        self.template_name = template_name
        # The SMS type. Valid values:
        # 
        # - **0**: Verification code.
        # - **1**: SMS notification.
        # - **2**: Promotional SMS.
        # - **3**: International, Hong Kong, Macao, and Taiwan messages.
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
        if self.owner_id is not None:
            result['OwnerId'] = self.owner_id

        if self.remark is not None:
            result['Remark'] = self.remark

        if self.resource_owner_account is not None:
            result['ResourceOwnerAccount'] = self.resource_owner_account

        if self.resource_owner_id is not None:
            result['ResourceOwnerId'] = self.resource_owner_id

        if self.template_code is not None:
            result['TemplateCode'] = self.template_code

        if self.template_content is not None:
            result['TemplateContent'] = self.template_content

        if self.template_name is not None:
            result['TemplateName'] = self.template_name

        if self.template_type is not None:
            result['TemplateType'] = self.template_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('OwnerId') is not None:
            self.owner_id = m.get('OwnerId')

        if m.get('Remark') is not None:
            self.remark = m.get('Remark')

        if m.get('ResourceOwnerAccount') is not None:
            self.resource_owner_account = m.get('ResourceOwnerAccount')

        if m.get('ResourceOwnerId') is not None:
            self.resource_owner_id = m.get('ResourceOwnerId')

        if m.get('TemplateCode') is not None:
            self.template_code = m.get('TemplateCode')

        if m.get('TemplateContent') is not None:
            self.template_content = m.get('TemplateContent')

        if m.get('TemplateName') is not None:
            self.template_name = m.get('TemplateName')

        if m.get('TemplateType') is not None:
            self.template_type = m.get('TemplateType')

        return self

