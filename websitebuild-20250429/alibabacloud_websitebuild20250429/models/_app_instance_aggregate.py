# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_websitebuild20250429 import models as main_models
from darabonba.model import DaraModel

class AppInstanceAggregate(DaraModel):
    def __init__(
        self,
        ai_staff_list: List[main_models.AppAiStaff] = None,
        app_operation_address: main_models.AppOperationAddress = None,
        app_service_list: List[main_models.AppServiceAggregate] = None,
        app_sub_type: str = None,
        app_type: str = None,
        biz_id: str = None,
        brand_knowledge_domain_type: str = None,
        build_type: str = None,
        conversation_info: main_models.AppInstanceAggregateConversationInfo = None,
        create_time: str = None,
        deleted: int = None,
        description: str = None,
        design_spec_biz_id: str = None,
        design_spec_id: str = None,
        domain: str = None,
        end_time: str = None,
        esp_biz_id: str = None,
        gmt_delete: str = None,
        gmt_modified: str = None,
        gmt_publish: str = None,
        icon_url: str = None,
        name: str = None,
        offline: bool = None,
        partner_detail: main_models.AppInstanceAggregatePartnerDetail = None,
        profile: main_models.AppInstanceProfile = None,
        resource_group_id: str = None,
        site_host: str = None,
        slug: str = None,
        source_type: str = None,
        start_time: str = None,
        status: str = None,
        status_text: str = None,
        tags: List[main_models.AppInstanceAggregateTags] = None,
        template_record: main_models.TemplateRecord = None,
        thumbnail_url: str = None,
        user_id: str = None,
        version: str = None,
    ):
        # The list of AI staff associated with the application.
        self.ai_staff_list = ai_staff_list
        # The application operation address.
        self.app_operation_address = app_operation_address
        # The list of service instances associated with the application.
        self.app_service_list = app_service_list
        # The application subtype.
        self.app_sub_type = app_sub_type
        # The application type.
        self.app_type = app_type
        # The business ID of the application instance.
        self.biz_id = biz_id
        # The domain name type of the Domain field, returned only in the BRAND_KNOWLEDGE query mode. Valid values: CUSTOM and PLATFORM_PREFIX.
        self.brand_knowledge_domain_type = brand_knowledge_domain_type
        # The build type.
        self.build_type = build_type
        # The value is null when no conversation is associated.
        self.conversation_info = conversation_info
        # The creation time.
        self.create_time = create_time
        # Specifies whether the instance is deleted.
        self.deleted = deleted
        # The application description.
        self.description = description
        # The business ID of the design specification.
        self.design_spec_biz_id = design_spec_biz_id
        # The design specification ID.
        self.design_spec_id = design_spec_id
        # The primary domain name.
        self.domain = domain
        # The end time.
        self.end_time = end_time
        # The ID of the associated delivery order.
        self.esp_biz_id = esp_biz_id
        # The deletion time.
        self.gmt_delete = gmt_delete
        # The modification time.
        self.gmt_modified = gmt_modified
        # The publish time.
        self.gmt_publish = gmt_publish
        # The application icon.
        self.icon_url = icon_url
        # The application name.
        self.name = name
        # The current offline status. A value of true indicates that the website is currently offline. A value of false indicates that the website is not offline, and historical offline reasons do not determine the current status. If the current status cannot be determined or a legacy response may not contain this field, the caller must not default an unknown status to online.
        self.offline = offline
        # The partner details.
        self.partner_detail = partner_detail
        # The configuration and runtime information of the application instance.
        self.profile = profile
        # The ID of the enterprise resource group to which the instance belongs.
        self.resource_group_id = resource_group_id
        # The website domain name.
        self.site_host = site_host
        # The application identifier.
        self.slug = slug
        # The source type.
        self.source_type = source_type
        # The start time.
        self.start_time = start_time
        # trial,draft,live,refunded,expired,released
        self.status = status
        # The status text.
        self.status_text = status_text
        # The tags.
        self.tags = tags
        # The application template record information.
        self.template_record = template_record
        # The application thumbnail.
        self.thumbnail_url = thumbnail_url
        # The user ID.
        self.user_id = user_id
        # The version.
        self.version = version

    def validate(self):
        if self.ai_staff_list:
            for v1 in self.ai_staff_list:
                 if v1:
                    v1.validate()
        if self.app_operation_address:
            self.app_operation_address.validate()
        if self.app_service_list:
            for v1 in self.app_service_list:
                 if v1:
                    v1.validate()
        if self.conversation_info:
            self.conversation_info.validate()
        if self.partner_detail:
            self.partner_detail.validate()
        if self.profile:
            self.profile.validate()
        if self.tags:
            for v1 in self.tags:
                 if v1:
                    v1.validate()
        if self.template_record:
            self.template_record.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['AiStaffList'] = []
        if self.ai_staff_list is not None:
            for k1 in self.ai_staff_list:
                result['AiStaffList'].append(k1.to_map() if k1 else None)

        if self.app_operation_address is not None:
            result['AppOperationAddress'] = self.app_operation_address.to_map()

        result['AppServiceList'] = []
        if self.app_service_list is not None:
            for k1 in self.app_service_list:
                result['AppServiceList'].append(k1.to_map() if k1 else None)

        if self.app_sub_type is not None:
            result['AppSubType'] = self.app_sub_type

        if self.app_type is not None:
            result['AppType'] = self.app_type

        if self.biz_id is not None:
            result['BizId'] = self.biz_id

        if self.brand_knowledge_domain_type is not None:
            result['BrandKnowledgeDomainType'] = self.brand_knowledge_domain_type

        if self.build_type is not None:
            result['BuildType'] = self.build_type

        if self.conversation_info is not None:
            result['ConversationInfo'] = self.conversation_info.to_map()

        if self.create_time is not None:
            result['CreateTime'] = self.create_time

        if self.deleted is not None:
            result['Deleted'] = self.deleted

        if self.description is not None:
            result['Description'] = self.description

        if self.design_spec_biz_id is not None:
            result['DesignSpecBizId'] = self.design_spec_biz_id

        if self.design_spec_id is not None:
            result['DesignSpecId'] = self.design_spec_id

        if self.domain is not None:
            result['Domain'] = self.domain

        if self.end_time is not None:
            result['EndTime'] = self.end_time

        if self.esp_biz_id is not None:
            result['EspBizId'] = self.esp_biz_id

        if self.gmt_delete is not None:
            result['GmtDelete'] = self.gmt_delete

        if self.gmt_modified is not None:
            result['GmtModified'] = self.gmt_modified

        if self.gmt_publish is not None:
            result['GmtPublish'] = self.gmt_publish

        if self.icon_url is not None:
            result['IconUrl'] = self.icon_url

        if self.name is not None:
            result['Name'] = self.name

        if self.offline is not None:
            result['Offline'] = self.offline

        if self.partner_detail is not None:
            result['PartnerDetail'] = self.partner_detail.to_map()

        if self.profile is not None:
            result['Profile'] = self.profile.to_map()

        if self.resource_group_id is not None:
            result['ResourceGroupId'] = self.resource_group_id

        if self.site_host is not None:
            result['SiteHost'] = self.site_host

        if self.slug is not None:
            result['Slug'] = self.slug

        if self.source_type is not None:
            result['SourceType'] = self.source_type

        if self.start_time is not None:
            result['StartTime'] = self.start_time

        if self.status is not None:
            result['Status'] = self.status

        if self.status_text is not None:
            result['StatusText'] = self.status_text

        result['Tags'] = []
        if self.tags is not None:
            for k1 in self.tags:
                result['Tags'].append(k1.to_map() if k1 else None)

        if self.template_record is not None:
            result['TemplateRecord'] = self.template_record.to_map()

        if self.thumbnail_url is not None:
            result['ThumbnailUrl'] = self.thumbnail_url

        if self.user_id is not None:
            result['UserId'] = self.user_id

        if self.version is not None:
            result['Version'] = self.version

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.ai_staff_list = []
        if m.get('AiStaffList') is not None:
            for k1 in m.get('AiStaffList'):
                temp_model = main_models.AppAiStaff()
                self.ai_staff_list.append(temp_model.from_map(k1))

        if m.get('AppOperationAddress') is not None:
            temp_model = main_models.AppOperationAddress()
            self.app_operation_address = temp_model.from_map(m.get('AppOperationAddress'))

        self.app_service_list = []
        if m.get('AppServiceList') is not None:
            for k1 in m.get('AppServiceList'):
                temp_model = main_models.AppServiceAggregate()
                self.app_service_list.append(temp_model.from_map(k1))

        if m.get('AppSubType') is not None:
            self.app_sub_type = m.get('AppSubType')

        if m.get('AppType') is not None:
            self.app_type = m.get('AppType')

        if m.get('BizId') is not None:
            self.biz_id = m.get('BizId')

        if m.get('BrandKnowledgeDomainType') is not None:
            self.brand_knowledge_domain_type = m.get('BrandKnowledgeDomainType')

        if m.get('BuildType') is not None:
            self.build_type = m.get('BuildType')

        if m.get('ConversationInfo') is not None:
            temp_model = main_models.AppInstanceAggregateConversationInfo()
            self.conversation_info = temp_model.from_map(m.get('ConversationInfo'))

        if m.get('CreateTime') is not None:
            self.create_time = m.get('CreateTime')

        if m.get('Deleted') is not None:
            self.deleted = m.get('Deleted')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('DesignSpecBizId') is not None:
            self.design_spec_biz_id = m.get('DesignSpecBizId')

        if m.get('DesignSpecId') is not None:
            self.design_spec_id = m.get('DesignSpecId')

        if m.get('Domain') is not None:
            self.domain = m.get('Domain')

        if m.get('EndTime') is not None:
            self.end_time = m.get('EndTime')

        if m.get('EspBizId') is not None:
            self.esp_biz_id = m.get('EspBizId')

        if m.get('GmtDelete') is not None:
            self.gmt_delete = m.get('GmtDelete')

        if m.get('GmtModified') is not None:
            self.gmt_modified = m.get('GmtModified')

        if m.get('GmtPublish') is not None:
            self.gmt_publish = m.get('GmtPublish')

        if m.get('IconUrl') is not None:
            self.icon_url = m.get('IconUrl')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Offline') is not None:
            self.offline = m.get('Offline')

        if m.get('PartnerDetail') is not None:
            temp_model = main_models.AppInstanceAggregatePartnerDetail()
            self.partner_detail = temp_model.from_map(m.get('PartnerDetail'))

        if m.get('Profile') is not None:
            temp_model = main_models.AppInstanceProfile()
            self.profile = temp_model.from_map(m.get('Profile'))

        if m.get('ResourceGroupId') is not None:
            self.resource_group_id = m.get('ResourceGroupId')

        if m.get('SiteHost') is not None:
            self.site_host = m.get('SiteHost')

        if m.get('Slug') is not None:
            self.slug = m.get('Slug')

        if m.get('SourceType') is not None:
            self.source_type = m.get('SourceType')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('StatusText') is not None:
            self.status_text = m.get('StatusText')

        self.tags = []
        if m.get('Tags') is not None:
            for k1 in m.get('Tags'):
                temp_model = main_models.AppInstanceAggregateTags()
                self.tags.append(temp_model.from_map(k1))

        if m.get('TemplateRecord') is not None:
            temp_model = main_models.TemplateRecord()
            self.template_record = temp_model.from_map(m.get('TemplateRecord'))

        if m.get('ThumbnailUrl') is not None:
            self.thumbnail_url = m.get('ThumbnailUrl')

        if m.get('UserId') is not None:
            self.user_id = m.get('UserId')

        if m.get('Version') is not None:
            self.version = m.get('Version')

        return self

class AppInstanceAggregateTags(DaraModel):
    def __init__(
        self,
        tag_key: str = None,
        tag_value: str = None,
    ):
        # The tag key of the instance. Valid values of N: **1** to **20**. If you specify this parameter, it cannot be an empty string.
        # 
        # The tag key can be up to 64 characters in length, and cannot start with `aliyun` or `acs:`. It cannot contain `http://` or `https://`.
        self.tag_key = tag_key
        # The tag value of the instance. Valid values of N: **1** to **20**. If you specify this parameter, it can be an empty string.
        # 
        # The tag value can be up to 128 characters in length, and cannot start with `aliyun` or `acs:`. It cannot contain `http://` or `https://`.
        self.tag_value = tag_value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.tag_key is not None:
            result['TagKey'] = self.tag_key

        if self.tag_value is not None:
            result['TagValue'] = self.tag_value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('TagKey') is not None:
            self.tag_key = m.get('TagKey')

        if m.get('TagValue') is not None:
            self.tag_value = m.get('TagValue')

        return self

class AppInstanceAggregatePartnerDetail(DaraModel):
    def __init__(
        self,
        bind_data: main_models.AppInstanceAggregatePartnerDetailBindData = None,
        partner_id: str = None,
        status: str = None,
    ):
        # data
        self.bind_data = bind_data
        # The partner ID.
        self.partner_id = partner_id
        # The partner binding status. Valid values: BOUND (bound) and UNBOUND (pending binding).
        self.status = status

    def validate(self):
        if self.bind_data:
            self.bind_data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.bind_data is not None:
            result['BindData'] = self.bind_data.to_map()

        if self.partner_id is not None:
            result['PartnerId'] = self.partner_id

        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BindData') is not None:
            temp_model = main_models.AppInstanceAggregatePartnerDetailBindData()
            self.bind_data = temp_model.from_map(m.get('BindData'))

        if m.get('PartnerId') is not None:
            self.partner_id = m.get('PartnerId')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

class AppInstanceAggregatePartnerDetailBindData(DaraModel):
    def __init__(
        self,
        biz_id: str = None,
        gmt_create: str = None,
        gmt_modified: str = None,
        id: str = None,
        mobile: str = None,
        parent_pk: str = None,
        partner_id: str = None,
        user_id: str = None,
    ):
        # The external business ID.
        self.biz_id = biz_id
        # The creation time.
        self.gmt_create = gmt_create
        # The modification time.
        self.gmt_modified = gmt_modified
        # The record ID.
        self.id = id
        # The mobile phone number.
        self.mobile = mobile
        # The primary key of the parent record.
        self.parent_pk = parent_pk
        # The partner ID.
        self.partner_id = partner_id
        # The Alibaba Cloud account ID of the bound user.
        self.user_id = user_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.biz_id is not None:
            result['BizId'] = self.biz_id

        if self.gmt_create is not None:
            result['GmtCreate'] = self.gmt_create

        if self.gmt_modified is not None:
            result['GmtModified'] = self.gmt_modified

        if self.id is not None:
            result['Id'] = self.id

        if self.mobile is not None:
            result['Mobile'] = self.mobile

        if self.parent_pk is not None:
            result['ParentPk'] = self.parent_pk

        if self.partner_id is not None:
            result['PartnerId'] = self.partner_id

        if self.user_id is not None:
            result['UserId'] = self.user_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BizId') is not None:
            self.biz_id = m.get('BizId')

        if m.get('GmtCreate') is not None:
            self.gmt_create = m.get('GmtCreate')

        if m.get('GmtModified') is not None:
            self.gmt_modified = m.get('GmtModified')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('Mobile') is not None:
            self.mobile = m.get('Mobile')

        if m.get('ParentPk') is not None:
            self.parent_pk = m.get('ParentPk')

        if m.get('PartnerId') is not None:
            self.partner_id = m.get('PartnerId')

        if m.get('UserId') is not None:
            self.user_id = m.get('UserId')

        return self



class AppInstanceAggregateConversationInfo(DaraModel):
    def __init__(
        self,
        chat_num: int = None,
    ):
        # A value of 0 indicates an empty conversation.
        self.chat_num = chat_num

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.chat_num is not None:
            result['ChatNum'] = self.chat_num

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ChatNum') is not None:
            self.chat_num = m.get('ChatNum')

        return self

