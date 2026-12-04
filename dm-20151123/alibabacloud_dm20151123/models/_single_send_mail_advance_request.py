# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict, BinaryIO

from alibabacloud_dm20151123 import models as main_models
from darabonba.model import DaraModel

class SingleSendMailAdvanceRequest(DaraModel):
    def __init__(
        self,
        account_name: str = None,
        address_type: int = None,
        attachments: List[main_models.SingleSendMailAdvanceRequestAttachments] = None,
        bcc_address: str = None,
        click_trace: str = None,
        domain_auth: bool = None,
        from_alias: str = None,
        headers: str = None,
        html_body: str = None,
        ip_pool_id: str = None,
        owner_id: int = None,
        reply_address: str = None,
        reply_address_alias: str = None,
        reply_to_address: bool = None,
        resource_owner_account: str = None,
        resource_owner_id: int = None,
        subject: str = None,
        tag_name: str = None,
        template: main_models.SingleSendMailAdvanceRequestTemplate = None,
        text_body: str = None,
        to_address: str = None,
        un_subscribe_filter_level: str = None,
        un_subscribe_link_type: str = None,
    ):
        # The sender address configured in the console.
        # 
        # This parameter is required.
        self.account_name = account_name
        # The address type. Valid values:
        # - 0: random account
        # - 1: sender address
        # 
        # This parameter is required.
        self.address_type = address_type
        # Supported only by the new SDK version. OpenAPI and signature mechanisms are not supported. For more information, see [How do I send emails with attachments by using the SDK?](https://help.aliyun.com/document_detail/2937843.html).
        self.attachments = attachments
        # - The list of blind carbon copy (BCC) recipients for the email.
        # - The system sends a copy with the same content as the main email to each BCC address. The BCC information is invisible to all recipients, including ToAddress and BccAddress.
        # - To protect the privacy of BCC recipients, email tracking features are disabled by default for emails sent to BCC recipients. This means that the system does not record behavioral data such as open rates and click-through rates for BCC emails. However, the billing for the sending volume, sending details, and sending status statistics are the same as those for normal emails.
        # - You can specify up to two BCC recipients for each sending task.
        # 
        # Note: The SingleSendMail operation does not have a Cc field. If you need to use CC, use the SMTP sending method.
        self.bcc_address = bcc_address
        # Specifies whether to enable the data tracking feature. Valid values:
        # - 1: Enables the data tracking feature.
        # - 0: Disables the data tracking feature. This is the default value.
        self.click_trace = click_trace
        # Specifies whether to enable domain-level authentication. Valid values:
        # - true
        # - false
        # 
        # This parameter is used only for domain-level authentication. Ignore this parameter for sender address-level authentication.
        # 
        # 1. Create the domain-auth-created-by-system@example.com address in the console. Keep the prefix before @ fixed and use your own domain name as the suffix.
        # 
        # 2.
        # 
        # **API scenario**
        # 
        # Set AccountName to the custom sender address of the domain name. The recipient sees the custom sender address as the sender.
        # 
        # **SMTP scenario**
        # 
        # a. Call the ModifyPWByDomain operation to set the domain name password.
        # 
        # b. Use the domain name and the set password for authentication. Pass the custom address, such as user@example.com, as the actual sender mailfrom. The recipient sees user@example.com as the sender.
        self.domain_auth = domain_auth
        # The sender alias. The alias must be less than 15 characters in length.
        # 
        # For example, if the sender alias is set to "Jane" and the sender address is test***@example.net, the recipient sees the sender address as "Jane" test***@example.net.
        self.from_alias = from_alias
        # The email header settings.
        # 
        # Both standard and non-standard fields must comply with the syntax requirements for headers in the standard. You can pass up to 10 headers through the headers field when sending emails by calling API operations. Headers that exceed the limit are ignored. SMTP has no limit.
        # 
        # 1. Standard fields: Message-ID, List-Unsubscribe, and List-Unsubscribe-Post. Standard fields overwrite the original values in the email header.
        # 
        # 2. Non-standard fields: case-insensitive.
        # a. Fields that start with X-User-: not pushed to EventBridge (EB) or Message Service (MNS). This is required only for API operations. SMTP allows any custom fields.
        # b. Fields that start with X-User-Notify-: pushed to EB and MNS. Supported by both API operations and SMTP.
        # 
        # When pushed to EB or MNS, the header field contains these fields.
        self.headers = headers
        # The HTML body of the email.
        # Note:
        # 1. If TemplateId is specified, this parameter is optional. If both are specified, the template body is used.
        # 2. If TemplateId is not specified, you must specify either HtmlBody or TextBody based on the email content type.
        # 
        # - The size limit for URL parameters is approximately 80 KB.
        # - The size limit for body parameters in the new SDK version is approximately 8 MB. This applies to Java SDK 1.4.0 and later, Python 3 SDK 1.4.0 and later, and PHP SDK 1.4.0 and later.
        self.html_body = html_body
        # The ID of the independent IP address pool. Users who have purchased independent IP addresses can use this parameter to specify the outbound IP address for the current email sending task. For more information, see [Independent IP addresses](https://help.aliyun.com/document_detail/2932088.html).
        self.ip_pool_id = ip_pool_id
        self.owner_id = owner_id
        # The reply-to address.
        self.reply_address = reply_address
        # The alias of the reply-to address.
        self.reply_address_alias = reply_address_alias
        # Specifies whether to enable the reply-to address configured in the console. The reply-to address must be verified. Valid values: true and false.
        # 
        # This parameter is required.
        self.reply_to_address = reply_to_address
        self.resource_owner_account = resource_owner_account
        self.resource_owner_id = resource_owner_id
        # The subject of the email. The subject can be up to 256 characters in length.
        self.subject = subject
        # The tag created in the DirectMail console to classify sent email batches. You can use tags to query the sending status of each email batch. If the email tracking feature is enabled, a tag is required for sending emails. The tag must be 1 to 128 characters in length and can contain letters, digits, underscores (_), and hyphens (-).
        self.tag_name = tag_name
        # The template information for sending emails.
        # 
        # When a template is used for sending, the values of Subject, HtmlBody, and TextBody are ignored.
        self.template = template
        # The text body of the email.
        # 
        # Note:
        # 1. If TemplateId is specified, this parameter is optional. If both are specified, the template body is used.
        # 2. If TemplateId is not specified, you must specify either HtmlBody or TextBody based on the email content type.
        # 
        # - The size limit for URL parameters is approximately 80 KB.
        # - The size limit for body parameters in the new SDK version is approximately 8 MB. This applies to Java SDK 1.4.0 and later, Python 3 SDK 1.4.0 and later, and PHP SDK 1.4.0 and later.
        self.text_body = text_body
        # The recipient addresses. You can separate multiple email addresses with commas (,). A maximum of 100 addresses are supported, including email groups.
        # 
        # This parameter is required.
        self.to_address = to_address
        # The filtering level. For more information, see [Unsubscribe link generation and filtering mechanism](https://help.aliyun.com/document_detail/2689048.html). Valid values:
        # - disabled: no filtering
        # - default: uses the default policy. Batch addresses are filtered at the sender address level.
        # - mailfrom: filtered at the sender address level
        # - mailfrom_domain: filtered at the sender domain name level
        # - edm_id: filtered at the account level
        self.un_subscribe_filter_level = un_subscribe_filter_level
        # The type of the unsubscribe link. Valid values:
        # - disabled: does not generate an unsubscribe link
        # - default: uses the default policy. An unsubscribe link is generated when a batch sender address sends emails to specific domain names, such as those containing the keywords "gmail", "yahoo", "google", "aol.com", "hotmail", "outlook", and "ymail.com". For more information, see [Unsubscribe link generation and filtering mechanism](https://help.aliyun.com/document_detail/2689048.html). The display language is automatically identified based on the recipient\"s browser settings.
        self.un_subscribe_link_type = un_subscribe_link_type

    def validate(self):
        if self.attachments:
            for v1 in self.attachments:
                 if v1:
                    v1.validate()
        if self.template:
            self.template.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.account_name is not None:
            result['AccountName'] = self.account_name

        if self.address_type is not None:
            result['AddressType'] = self.address_type

        result['Attachments'] = []
        if self.attachments is not None:
            for k1 in self.attachments:
                result['Attachments'].append(k1.to_map() if k1 else None)

        if self.bcc_address is not None:
            result['BccAddress'] = self.bcc_address

        if self.click_trace is not None:
            result['ClickTrace'] = self.click_trace

        if self.domain_auth is not None:
            result['DomainAuth'] = self.domain_auth

        if self.from_alias is not None:
            result['FromAlias'] = self.from_alias

        if self.headers is not None:
            result['Headers'] = self.headers

        if self.html_body is not None:
            result['HtmlBody'] = self.html_body

        if self.ip_pool_id is not None:
            result['IpPoolId'] = self.ip_pool_id

        if self.owner_id is not None:
            result['OwnerId'] = self.owner_id

        if self.reply_address is not None:
            result['ReplyAddress'] = self.reply_address

        if self.reply_address_alias is not None:
            result['ReplyAddressAlias'] = self.reply_address_alias

        if self.reply_to_address is not None:
            result['ReplyToAddress'] = self.reply_to_address

        if self.resource_owner_account is not None:
            result['ResourceOwnerAccount'] = self.resource_owner_account

        if self.resource_owner_id is not None:
            result['ResourceOwnerId'] = self.resource_owner_id

        if self.subject is not None:
            result['Subject'] = self.subject

        if self.tag_name is not None:
            result['TagName'] = self.tag_name

        if self.template is not None:
            result['Template'] = self.template.to_map()

        if self.text_body is not None:
            result['TextBody'] = self.text_body

        if self.to_address is not None:
            result['ToAddress'] = self.to_address

        if self.un_subscribe_filter_level is not None:
            result['UnSubscribeFilterLevel'] = self.un_subscribe_filter_level

        if self.un_subscribe_link_type is not None:
            result['UnSubscribeLinkType'] = self.un_subscribe_link_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccountName') is not None:
            self.account_name = m.get('AccountName')

        if m.get('AddressType') is not None:
            self.address_type = m.get('AddressType')

        self.attachments = []
        if m.get('Attachments') is not None:
            for k1 in m.get('Attachments'):
                temp_model = main_models.SingleSendMailAdvanceRequestAttachments()
                self.attachments.append(temp_model.from_map(k1))

        if m.get('BccAddress') is not None:
            self.bcc_address = m.get('BccAddress')

        if m.get('ClickTrace') is not None:
            self.click_trace = m.get('ClickTrace')

        if m.get('DomainAuth') is not None:
            self.domain_auth = m.get('DomainAuth')

        if m.get('FromAlias') is not None:
            self.from_alias = m.get('FromAlias')

        if m.get('Headers') is not None:
            self.headers = m.get('Headers')

        if m.get('HtmlBody') is not None:
            self.html_body = m.get('HtmlBody')

        if m.get('IpPoolId') is not None:
            self.ip_pool_id = m.get('IpPoolId')

        if m.get('OwnerId') is not None:
            self.owner_id = m.get('OwnerId')

        if m.get('ReplyAddress') is not None:
            self.reply_address = m.get('ReplyAddress')

        if m.get('ReplyAddressAlias') is not None:
            self.reply_address_alias = m.get('ReplyAddressAlias')

        if m.get('ReplyToAddress') is not None:
            self.reply_to_address = m.get('ReplyToAddress')

        if m.get('ResourceOwnerAccount') is not None:
            self.resource_owner_account = m.get('ResourceOwnerAccount')

        if m.get('ResourceOwnerId') is not None:
            self.resource_owner_id = m.get('ResourceOwnerId')

        if m.get('Subject') is not None:
            self.subject = m.get('Subject')

        if m.get('TagName') is not None:
            self.tag_name = m.get('TagName')

        if m.get('Template') is not None:
            temp_model = main_models.SingleSendMailAdvanceRequestTemplate()
            self.template = temp_model.from_map(m.get('Template'))

        if m.get('TextBody') is not None:
            self.text_body = m.get('TextBody')

        if m.get('ToAddress') is not None:
            self.to_address = m.get('ToAddress')

        if m.get('UnSubscribeFilterLevel') is not None:
            self.un_subscribe_filter_level = m.get('UnSubscribeFilterLevel')

        if m.get('UnSubscribeLinkType') is not None:
            self.un_subscribe_link_type = m.get('UnSubscribeLinkType')

        return self

class SingleSendMailAdvanceRequestTemplate(DaraModel):
    def __init__(
        self,
        template_data: Dict[str, str] = None,
        template_id: str = None,
    ):
        # The template variables and values.
        self.template_data = template_data
        # The template ID.
        self.template_id = template_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.template_data is not None:
            result['TemplateData'] = self.template_data

        if self.template_id is not None:
            result['TemplateId'] = self.template_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('TemplateData') is not None:
            self.template_data = m.get('TemplateData')

        if m.get('TemplateId') is not None:
            self.template_id = m.get('TemplateId')

        return self

class SingleSendMailAdvanceRequestAttachments(DaraModel):
    def __init__(
        self,
        attachment_name: str = None,
        attachment_url_object: BinaryIO = None,
    ):
        # Supported only by the new SDK version. OpenAPI and signature mechanisms are not supported.
        self.attachment_name = attachment_name
        # Supported only by the new SDK version. OpenAPI and signature mechanisms are not supported.
        self.attachment_url_object = attachment_url_object

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.attachment_name is not None:
            result['AttachmentName'] = self.attachment_name

        if self.attachment_url_object is not None:
            result['AttachmentUrl'] = self.attachment_url_object

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AttachmentName') is not None:
            self.attachment_name = m.get('AttachmentName')

        if m.get('AttachmentUrl') is not None:
            self.attachment_url_object = m.get('AttachmentUrl')

        return self

