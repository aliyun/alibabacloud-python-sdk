# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateSmsTemplateShrinkRequest(DaraModel):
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
        template_content: str = None,
        template_name: str = None,
        template_rule: str = None,
        template_type: int = None,
        traffic_driving: str = None,
    ):
        # The business scenario.
        #  - If the scenarios of the SMS signature associated with the template is "Online app", `ApplySceneContent` must be an app link starting with `http://` or `https://`.
        #  - If the scenarios of the SMS signature associated with the template is "Registered trademark name" or "Enterprise or public institution name", `ApplySceneContent` is required.
        self.apply_scene_content = apply_scene_content
        # The international/Hong Kong (China), Macao (China), and Taiwan (China) template type. This parameter is required when the **TemplateType** parameter is set to **3**. Valid values:
        # - **0**: SMS notification.
        # - **1**: Promotional SMS.
        # - **2**: Verification code.
        self.intl_type = intl_type
        # Additional materials. You can upload business proof files or business screenshots to help reviewers understand your business details. If you are applying for a promotional SMS template (TemplateType is 2), upload user authorization proof materials. For specifications, see [User authorization proof material upload specifications](https://help.aliyun.com/document_detail/312341.html).
        self.more_data_shrink = more_data_shrink
        self.owner_id = owner_id
        # The signature name to associate with the template. The associated SMS signature must be an approved signature.
        # 
        # <notice>
        # 
        # - This parameter is required when the TemplateType parameter is set to **0**, **1**, or **2**.
        # 
        # - Associating a signature can improve the review efficiency. The signature associated here is not related to the signature selected when sending SMS messages.</notice>
        self.related_sign_name = related_sign_name
        # Describe your SMS business scenario or provide an online link to the business scenario, and provide a complete SMS example with variable values filled in. Complete information helps improve the template approval rate. Failure to follow the specifications or leaving this field empty may affect the template review result.
        self.remark = remark
        self.resource_owner_account = resource_owner_account
        self.resource_owner_id = resource_owner_id
        # The Short Message Service specification code. Only verification code type templates support selecting an SMS service specification.
        self.sale_sku_code = sale_sku_code
        # The template content. The content can be up to 500 characters in length.
        # 
        # The template content and variable content must comply with the [SMS template specifications](https://help.aliyun.com/document_detail/463161.html). Otherwise, the template will fail the review. You can also view common template examples on the [Apply for template](https://dysms.console.aliyun.com/domestic/text/template/add) page. Using example templates can improve the review efficiency and approval rate. For variable specifications, see [TemplateContent parameter variable specifications](https://help.aliyun.com/document_detail/2806243.html).
        # 
        # This parameter is required.
        self.template_content = template_content
        # The template name. The name can be up to 30 characters in length.
        # 
        # This parameter is required.
        self.template_name = template_name
        # The template variable rules. For how to fill in variable rules, see the [example documentation](https://help.aliyun.com/document_detail/2806243.html).
        # 
        # > - This field is required if the SMS template contains variables.
        self.template_rule = template_rule
        # The SMS type. Valid values:
        # 
        # - **0**: Verification code.
        # - **1**: SMS notification.
        # - **2**: Promotional SMS.
        # - **3**: International/Hong Kong (China), Macao (China), and Taiwan (China) message.
        # 
        # > Only users that have completed enterprise identity authentication can apply for promotional SMS and international/Hong Kong (China), Macao (China), and Taiwan (China) messages. For details about the differences between individual and enterprise user privileges, see [Usage notes](https://www.alibabacloud.com/help/en/sms/user-guide/usage-notes).
        # 
        # This parameter is required.
        self.template_type = template_type
        # >Warning: 
        # To manage SMS content security, SMS content that contains traffic-driving information such as phone numbers and links may be blocked by carriers, resulting in delivery failures. Avoid including such information in SMS templates to reduce the risk of delivery failures.
        # 
        # The JSON string of the traffic-driving information list.
        # >Notice: Pass the value as a JSON string.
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
        #     "companyDifferentFromSignQuaReason":"Reason why the enterprise name differs from the signature qualification"
        # }
        # 
        # ### 2. Precautions:
        # 
        # - If the content is not a variable, do not pass variableName.
        # 
        # - If the enterprise or public institution name differs from the enterprise name in the signature qualification, pass companyDifferentFromSignQuaReason.
        # 
        # - If trafficDrivingType=DOMAIN, pass all parameters.
        # 
        # - If trafficDrivingType is set to other values, pass trafficDrivingType, trafficDrivingContent, variableName (as needed), companyName, organizationCode, and companyDifferentFromSignQuaReason (as needed).
        # 
        # ### 3. Enumerated values for trafficDrivingType:
        # >Warning: Due to regulatory requirements, mobile phone numbers are not supported.
        # - DOMAIN: domain name link.
        # - FIXED_PHONE: landline phone number.
        # - 400_PHONE: phone number starting with 400.
        # - 800_PHONE: phone number starting with 800.
        # - 95_PHONE: phone number starting with 95.
        # - 96_PHONE: phone number starting with 96.
        # - 1_PHONE: phone number starting with 1, 3 to 8 digits.
        # - OTHER_PHONE: other phone number.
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

