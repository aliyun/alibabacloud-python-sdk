# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateSmsTemplateShrinkRequest(DaraModel):
    def __init__(
        self,
        apply_scene_content: str = None,
        intl_type: int = None,
        more_data_shrink: str = None,
        owner_id: int = None,
        related_sign_name: str = None,
        remark: str = None,
        resource_owner_account: str = None,
        resource_owner_id: int = None,
        sale_sku_code: str = None,
        template_code: str = None,
        template_content: str = None,
        template_name: str = None,
        template_rule: str = None,
        template_type: int = None,
        traffic_driving: str = None,
    ):
        # The business scenario.
        #  - If the scenario of the SMS signature associated with the template is "Online APP", `ApplySceneContent` must be an app link that starts with `http://` or `https://`.
        #  - If the scenario of the SMS signature associated with the template is "Registered trademark name" or "Enterprise or public institution name", `ApplySceneContent` is required.
        self.apply_scene_content = apply_scene_content
        # The international or Chinese Hong Kong, Chinese Macao, or Chinese Taiwan template type. When the **TemplateType** parameter is set to **3**, set this parameter for international or Chinese Hong Kong, Chinese Macao, or Chinese Taiwan templates. Valid values:
        # - **0**: SMS notification.
        # - **1**: Promotional SMS.
        # - **2**: Verification code.
        self.intl_type = intl_type
        # Additional materials. You can upload supplementary business proof files or business screenshots to help reviewers understand your business details. If the SMS template you are applying for is a promotional SMS (TemplateType is 2), upload user authorization proof materials. For details, see [User authorization proof material upload specifications](https://help.aliyun.com/document_detail/312341.html).
        self.more_data_shrink = more_data_shrink
        self.owner_id = owner_id
        # The SMS signature associated with the template application.
        self.related_sign_name = related_sign_name
        # Describe the business scenario in which you use SMS or provide an online link to the business scenario. Provide a complete SMS example with variable content filled in. Complete information helps improve the template review pass rate. If you do not fill in the information as required or leave it empty, the template review may be affected.
        self.remark = remark
        self.resource_owner_account = resource_owner_account
        self.resource_owner_id = resource_owner_id
        # The Short Message Service specification code. Only verification code type templates support selecting an SMS service specification.
        self.sale_sku_code = sale_sku_code
        # The code of the template that failed the review. You can view the codes of templates that failed the review on the [China Mainland Messages > Template Management](https://dysms.console.aliyun.com/domestic/text/template) tab in the console. You can also call the [QuerySmsTemplateList](~~QuerySmsTemplateList~~) operation to query the codes of templates that failed the review.
        # 
        # This parameter is required.
        self.template_code = template_code
        # The template content. The content can be up to 500 characters in length.
        # 
        # The template content and variable content must comply with the [SMS template specifications](https://help.aliyun.com/document_detail/463161.html). Otherwise, the template will fail the review. You can also view common template examples on the [Apply for Template](https://dysms.console.aliyun.com/domestic/text/template/add) page. Using example templates can improve the review efficiency and success rate. For variable specifications, see [TemplateContent parameter variable specifications](https://help.aliyun.com/document_detail/2806243.html).
        # 
        # This parameter is required.
        self.template_content = template_content
        # The template name. The name can be up to 30 characters in length. You can view the names of templates that failed the review on the [China Mainland Messages > Template Management](https://dysms.console.aliyun.com/domestic/text/template) tab in the console. You can also call the [QuerySmsTemplateList](~~QuerySmsTemplateList~~) operation to query the names of SMS templates that failed the review.
        # 
        # This parameter is required.
        self.template_name = template_name
        # The template variable rules. For information about how to fill in variable rules, see the [example documentation](https://help.aliyun.com/document_detail/2806243.html).
        self.template_rule = template_rule
        # The SMS type. Valid values:
        # 
        # - **0**: Verification code.
        # - **1**: SMS notification.
        # - **2**: Promotional SMS.
        # - **3**: International or Chinese Hong Kong, Chinese Macao, or Chinese Taiwan message.
        # 
        # > Only enterprise-authenticated users can apply for promotional SMS and international or Chinese Hong Kong, Chinese Macao, or Chinese Taiwan messages. For details about the differences between individual and enterprise user privileges, see [Usage notes](https://www.alibabacloud.com/help/en/sms/user-guide/usage-notes).
        # 
        # This parameter is required.
        self.template_type = template_type
        # >Warning: 
        # To manage SMS content security, SMS content that contains traffic-driving information such as phone numbers and links may be blocked by carriers, resulting in delivery failures. Avoid including such information in SMS templates to reduce the risk of delivery failures.
        # 
        # The JSON string of the traffic-driving information list.
        # >Notice: The value is in JSON format. Convert it to a string before passing it in.
        # 
        # ### 1. Field description:
        # 
        # {
        #     "trafficDrivingType":"Traffic-driving type",
        #     "trafficDrivingContent":"Traffic-driving content",
        #     "variableName":"Variable name",
        #     "companyName":"Enterprise or public institution name",
        #     "organizationCode":"Unified social credit code",
        #     "icpNo":"ICP filing/license number",
        #     "icpPicOssKey":"ICP filing screenshot OssKey",
        #     "companyDifferentFromSignQuaReason":"Reason why the enterprise or public institution name differs from the signature qualification"
        # }
        # 
        # ### 2. Precautions:
        # 
        # - If the value is not a variable, do not pass in variableName.
        # 
        # - If the enterprise or public institution name differs from the enterprise or public institution name in the signature qualification, pass in companyDifferentFromSignQuaReason.
        # 
        # - If trafficDrivingType=DOMAIN, pass in all parameters.
        # 
        # - If trafficDrivingType is set to other values, pass in trafficDrivingType, trafficDrivingContent, variableName (as needed), companyName, organizationCode, and companyDifferentFromSignQuaReason (as needed).
        # 
        # ### 3. Enumeration values for trafficDrivingType:
        # >Warning: Due to regulatory requirements, mobile phone numbers are not supported.
        # 
        # - DOMAIN: Domain name link.
        # - FIXED_PHONE: Landline phone number.
        # - 400_PHONE: Phone number starting with 400.
        # - 800_PHONE: Phone number starting with 800.
        # - 95_PHONE: Phone number starting with 95.
        # - 96_PHONE: Phone number starting with 96.
        # - 1_PHONE: Phone number starting with 1, 3 to 8 digits.
        # - OTHER_PHONE: Other phone numbers.
        self.traffic_driving = traffic_driving

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.apply_scene_content is not None:
            result['ApplySceneContent'] = self.apply_scene_content

        if self.intl_type is not None:
            result['IntlType'] = self.intl_type

        if self.more_data_shrink is not None:
            result['MoreData'] = self.more_data_shrink

        if self.owner_id is not None:
            result['OwnerId'] = self.owner_id

        if self.related_sign_name is not None:
            result['RelatedSignName'] = self.related_sign_name

        if self.remark is not None:
            result['Remark'] = self.remark

        if self.resource_owner_account is not None:
            result['ResourceOwnerAccount'] = self.resource_owner_account

        if self.resource_owner_id is not None:
            result['ResourceOwnerId'] = self.resource_owner_id

        if self.sale_sku_code is not None:
            result['SaleSkuCode'] = self.sale_sku_code

        if self.template_code is not None:
            result['TemplateCode'] = self.template_code

        if self.template_content is not None:
            result['TemplateContent'] = self.template_content

        if self.template_name is not None:
            result['TemplateName'] = self.template_name

        if self.template_rule is not None:
            result['TemplateRule'] = self.template_rule

        if self.template_type is not None:
            result['TemplateType'] = self.template_type

        if self.traffic_driving is not None:
            result['TrafficDriving'] = self.traffic_driving

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ApplySceneContent') is not None:
            self.apply_scene_content = m.get('ApplySceneContent')

        if m.get('IntlType') is not None:
            self.intl_type = m.get('IntlType')

        if m.get('MoreData') is not None:
            self.more_data_shrink = m.get('MoreData')

        if m.get('OwnerId') is not None:
            self.owner_id = m.get('OwnerId')

        if m.get('RelatedSignName') is not None:
            self.related_sign_name = m.get('RelatedSignName')

        if m.get('Remark') is not None:
            self.remark = m.get('Remark')

        if m.get('ResourceOwnerAccount') is not None:
            self.resource_owner_account = m.get('ResourceOwnerAccount')

        if m.get('ResourceOwnerId') is not None:
            self.resource_owner_id = m.get('ResourceOwnerId')

        if m.get('SaleSkuCode') is not None:
            self.sale_sku_code = m.get('SaleSkuCode')

        if m.get('TemplateCode') is not None:
            self.template_code = m.get('TemplateCode')

        if m.get('TemplateContent') is not None:
            self.template_content = m.get('TemplateContent')

        if m.get('TemplateName') is not None:
            self.template_name = m.get('TemplateName')

        if m.get('TemplateRule') is not None:
            self.template_rule = m.get('TemplateRule')

        if m.get('TemplateType') is not None:
            self.template_type = m.get('TemplateType')

        if m.get('TrafficDriving') is not None:
            self.traffic_driving = m.get('TrafficDriving')

        return self

