# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict

from alibabacloud_dm20151123 import models as main_models
from darabonba.model import DaraModel

class BatchSendMailRequest(DaraModel):
    def __init__(
        self,
        account_name: str = None,
        address_type: int = None,
        click_trace: str = None,
        domain_auth: bool = None,
        headers: str = None,
        ip_pool_id: str = None,
        owner_id: int = None,
        receivers: List[main_models.BatchSendMailRequestReceivers] = None,
        receivers_name: str = None,
        reply_address: str = None,
        reply_address_alias: str = None,
        resource_owner_account: str = None,
        resource_owner_id: int = None,
        tag_name: str = None,
        template_content: main_models.BatchSendMailRequestTemplateContent = None,
        template_name: str = None,
        un_subscribe_filter_level: str = None,
        un_subscribe_link_type: str = None,
    ):
        # The sender address configured in the console.
        # 
        # This parameter is required.
        self.account_name = account_name
        # Valid values:
        # - 0: Random account.
        # - 1: Sender address.
        # 
        # This parameter is required.
        self.address_type = address_type
        # Specifies whether to enable data tracking. Valid values:
        # - 1: Enabled.
        # - 0: Disabled. This is the default value.
        self.click_trace = click_trace
        # Specifies whether to enable domain-level authentication. Valid values:
        # 
        # - true: Enables domain-level authentication.
        # 
        # - false: Disables domain-level authentication.
        # 
        # This parameter is used only for domain-level authentication. Ignore this parameter for sender address-level authentication.
        # 
        # 1. Create the address domain-auth-created-by-system@example.com in the console. Keep the prefix before @ fixed and use your own domain name as the suffix.
        # 
        # 2.
        # 
        # **API scenario**
        # 
        # If AccountName is set to the domain name, the recipient sees domain-auth-created-by-system@example.com as the sender.
        # 
        # If AccountName is set to a custom sender address of the domain name, the recipient sees the custom sender address as the sender.
        # 
        # **SMTP scenario**
        # 
        # a. Call the ModifyPWByDomain operation to set the domain name password.
        # 
        # b. Use the domain name and the set password for authentication. Pass a custom address, such as user@example.com, as the actual sender in the mailfrom parameter. The recipient sees user@example.com as the sender.
        self.domain_auth = domain_auth
        # The email header settings.
        # 
        # Both standard and non-standard fields must comply with the syntax requirements for headers in the standard. For API email sending, you can pass up to 10 headers through the headers field. Headers that exceed the limit are ignored. SMTP has no limit.
        # 
        # 1. Standard fields
        # 
        # Message-ID, List-Unsubscribe, and List-Unsubscribe-Post.
        # 
        # Standard fields overwrite the original values in the email header.
        # 
        # 2. Non-standard fields
        # 
        # Case-insensitive.
        # 
        # a. Starts with X-User-: Not pushed to EventBridge (EB) or Message Service (MNS). This is required only for the API. SMTP allows any custom prefix.
        # 
        # b. Starts with X-User-Notify-: Pushed to EB and MNS. Supported by both the API and SMTP.
        # 
        # When pushed to EB or MNS, the header field includes these fields.
        self.headers = headers
        # The ID of the independent IP address pool. Users who have purchased independent IP addresses can use this parameter to specify the outbound IP address for this email sending.
        self.ip_pool_id = ip_pool_id
        self.owner_id = owner_id
        # The recipient list. The number of recipients cannot exceed 100. This parameter and ReceiversName are mutually exclusive. If both Receivers and ReceiversName are specified, ReceiversName takes precedence. Example: [{"To":["Jackie@example.com"],"TemplateData":{"UserName":"Jackie"}},{"To":["Tom@example.com"],"TemplateData":{"UserName":"Tom"}}]
        self.receivers = receivers
        # The name of the pre-created recipient list to which recipients have been uploaded.
        # 
        # Note:
        # 
        # The number of recipients in the list must not exceed the remaining daily quota. Otherwise, the email sending fails.
        # 
        # The recipient list must not be deleted for at least 10 minutes after the task is triggered. Otherwise, the email sending may fail.
        self.receivers_name = receivers_name
        # The reply-to address.
        self.reply_address = reply_address
        # The alias of the reply-to address.
        self.reply_address_alias = reply_address_alias
        self.resource_owner_account = resource_owner_account
        self.resource_owner_id = resource_owner_id
        # The name of the email tag.
        self.tag_name = tag_name
        # The custom email content. You can directly specify the content to send without creating a template in advance. This parameter and TemplateName are mutually exclusive. If both TemplateContent and TemplateName are specified, TemplateName takes precedence.
        self.template_content = template_content
        # The name of the pre-created and approved template.
        self.template_name = template_name
        # The filtering level. For more information, see [Unsubscribe link generation and filtering mechanism](https://help.aliyun.com/document_detail/2689048.html). Valid values:
        # - disabled: Does not filter.
        # - default: Uses the default policy. Bulk addresses are filtered at the sender address level.
        # - mailfrom: Filtered at the sender address level.
        # - mailfrom_domain: Filtered at the sender domain name level.
        # - edm_id: Filtered at the account level.
        self.un_subscribe_filter_level = un_subscribe_filter_level
        # The type of the generated unsubscribe link. For more information, see [Unsubscribe link generation and filtering mechanism](https://help.aliyun.com/document_detail/2689048.html). Valid values:
        # - disabled: Does not generate an unsubscribe link.
        # - default: Uses the default policy. An unsubscribe link is generated when a bulk sender address sends emails to specific domain names, such as those containing the keywords "gmail", "yahoo", "google", "aol.com", "hotmail", "outlook", and "ymail.com". The display language is automatically identified based on the recipient\"s browser settings.
        self.un_subscribe_link_type = un_subscribe_link_type

    def validate(self):
        if self.receivers:
            for v1 in self.receivers:
                 if v1:
                    v1.validate()
        if self.template_content:
            self.template_content.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.account_name is not None:
            result['AccountName'] = self.account_name

        if self.address_type is not None:
            result['AddressType'] = self.address_type

        if self.click_trace is not None:
            result['ClickTrace'] = self.click_trace

        if self.domain_auth is not None:
            result['DomainAuth'] = self.domain_auth

        if self.headers is not None:
            result['Headers'] = self.headers

        if self.ip_pool_id is not None:
            result['IpPoolId'] = self.ip_pool_id

        if self.owner_id is not None:
            result['OwnerId'] = self.owner_id

        result['Receivers'] = []
        if self.receivers is not None:
            for k1 in self.receivers:
                result['Receivers'].append(k1.to_map() if k1 else None)

        if self.receivers_name is not None:
            result['ReceiversName'] = self.receivers_name

        if self.reply_address is not None:
            result['ReplyAddress'] = self.reply_address

        if self.reply_address_alias is not None:
            result['ReplyAddressAlias'] = self.reply_address_alias

        if self.resource_owner_account is not None:
            result['ResourceOwnerAccount'] = self.resource_owner_account

        if self.resource_owner_id is not None:
            result['ResourceOwnerId'] = self.resource_owner_id

        if self.tag_name is not None:
            result['TagName'] = self.tag_name

        if self.template_content is not None:
            result['TemplateContent'] = self.template_content.to_map()

        if self.template_name is not None:
            result['TemplateName'] = self.template_name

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

        if m.get('ClickTrace') is not None:
            self.click_trace = m.get('ClickTrace')

        if m.get('DomainAuth') is not None:
            self.domain_auth = m.get('DomainAuth')

        if m.get('Headers') is not None:
            self.headers = m.get('Headers')

        if m.get('IpPoolId') is not None:
            self.ip_pool_id = m.get('IpPoolId')

        if m.get('OwnerId') is not None:
            self.owner_id = m.get('OwnerId')

        self.receivers = []
        if m.get('Receivers') is not None:
            for k1 in m.get('Receivers'):
                temp_model = main_models.BatchSendMailRequestReceivers()
                self.receivers.append(temp_model.from_map(k1))

        if m.get('ReceiversName') is not None:
            self.receivers_name = m.get('ReceiversName')

        if m.get('ReplyAddress') is not None:
            self.reply_address = m.get('ReplyAddress')

        if m.get('ReplyAddressAlias') is not None:
            self.reply_address_alias = m.get('ReplyAddressAlias')

        if m.get('ResourceOwnerAccount') is not None:
            self.resource_owner_account = m.get('ResourceOwnerAccount')

        if m.get('ResourceOwnerId') is not None:
            self.resource_owner_id = m.get('ResourceOwnerId')

        if m.get('TagName') is not None:
            self.tag_name = m.get('TagName')

        if m.get('TemplateContent') is not None:
            temp_model = main_models.BatchSendMailRequestTemplateContent()
            self.template_content = temp_model.from_map(m.get('TemplateContent'))

        if m.get('TemplateName') is not None:
            self.template_name = m.get('TemplateName')

        if m.get('UnSubscribeFilterLevel') is not None:
            self.un_subscribe_filter_level = m.get('UnSubscribeFilterLevel')

        if m.get('UnSubscribeLinkType') is not None:
            self.un_subscribe_link_type = m.get('UnSubscribeLinkType')

        return self

class BatchSendMailRequestTemplateContent(DaraModel):
    def __init__(
        self,
        alias: str = None,
        html_body: str = None,
        subject: str = None,
        text_body: str = None,
    ):
        # The display name of the sender.
        self.alias = alias
        # The HTML body of the email. Note: HtmlBody and TextBody are for different types of email content. You must specify one of them. The new SDK limits the Body parameter to approximately 8 MB (Java 1.4.0 and later, Python 3 1.4.0 and later, PHP 1.4.0 and later).
        self.html_body = html_body
        # The subject of the email.
        self.subject = subject
        # The text body of the email. Note: HtmlBody and TextBody are for different types of email content. You must specify one of them. The new SDK limits the Body parameter to approximately 8 MB (Java 1.4.0 and later, Python 3 1.4.0 and later, PHP 1.4.0 and later).
        self.text_body = text_body

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.alias is not None:
            result['Alias'] = self.alias

        if self.html_body is not None:
            result['HtmlBody'] = self.html_body

        if self.subject is not None:
            result['Subject'] = self.subject

        if self.text_body is not None:
            result['TextBody'] = self.text_body

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Alias') is not None:
            self.alias = m.get('Alias')

        if m.get('HtmlBody') is not None:
            self.html_body = m.get('HtmlBody')

        if m.get('Subject') is not None:
            self.subject = m.get('Subject')

        if m.get('TextBody') is not None:
            self.text_body = m.get('TextBody')

        return self



class BatchSendMailRequestReceivers(DaraModel):
    def __init__(
        self,
        template_data: Dict[str, str] = None,
        to: List[str] = None,
    ):
        # The email template parameters, which are of the JSON map data type.
        self.template_data = template_data
        # The recipient list, which is an array.
        self.to = to

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.template_data is not None:
            result['TemplateData'] = self.template_data

        if self.to is not None:
            result['To'] = self.to

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('TemplateData') is not None:
            self.template_data = m.get('TemplateData')

        if m.get('To') is not None:
            self.to = m.get('To')

        return self

