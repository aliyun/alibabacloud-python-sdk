# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict

from alibabacloud_aligenieoauth2_1_0 import models as main_models
from darabonba.model import DaraModel

class PushDeviceNotificationRequest(DaraModel):
    def __init__(
        self,
        tenant_info: main_models.PushDeviceNotificationRequestTenantInfo = None,
        body: main_models.PushDeviceNotificationRequestBody = None,
    ):
        # Identity information.
        self.tenant_info = tenant_info
        # Input parameter object for message push.
        self.body = body

    def validate(self):
        if self.tenant_info:
            self.tenant_info.validate()
        if self.body:
            self.body.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.tenant_info is not None:
            result['TenantInfo'] = self.tenant_info.to_map()

        if self.body is not None:
            result['body'] = self.body.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('TenantInfo') is not None:
            temp_model = main_models.PushDeviceNotificationRequestTenantInfo()
            self.tenant_info = temp_model.from_map(m.get('TenantInfo'))

        if m.get('body') is not None:
            temp_model = main_models.PushDeviceNotificationRequestBody()
            self.body = temp_model.from_map(m.get('body'))

        return self

class PushDeviceNotificationRequestBody(DaraModel):
    def __init__(
        self,
        encode_key: str = None,
        encode_type: str = None,
        is_debug: bool = None,
        message_template_id: str = None,
        organization_id: str = None,
        place_holder: Dict[str, str] = None,
        send_target: main_models.PushDeviceNotificationRequestBodySendTarget = None,
    ):
        # Entity key
        # 
        # This parameter is required.
        self.encode_key = encode_key
        # Entity type
        # 
        # This parameter is required.
        self.encode_type = encode_type
        # Debug flag
        self.is_debug = is_debug
        # Message template ID obtained when applying for a message template on the Tmall Genie application platform.
        # 
        # This parameter is required.
        self.message_template_id = message_template_id
        # Organization identifier. This parameter is required only when the push type is XX_UNION_XX. If you obtain MAOJING device or user identifiers through multiple channels and need interoperability among them, you must request an organization from the platform. After approval, the platform will assign an organization identifier.
        self.organization_id = organization_id
        # Placeholder information. For example, if the template is [Hello, {nick}!], this can be: {"nick":"Sweetie"}.
        self.place_holder = place_holder
        # Target information for message push.
        # 
        # This parameter is required.
        self.send_target = send_target

    def validate(self):
        if self.send_target:
            self.send_target.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.encode_key is not None:
            result['EncodeKey'] = self.encode_key

        if self.encode_type is not None:
            result['EncodeType'] = self.encode_type

        if self.is_debug is not None:
            result['IsDebug'] = self.is_debug

        if self.message_template_id is not None:
            result['MessageTemplateId'] = self.message_template_id

        if self.organization_id is not None:
            result['OrganizationId'] = self.organization_id

        if self.place_holder is not None:
            result['PlaceHolder'] = self.place_holder

        if self.send_target is not None:
            result['SendTarget'] = self.send_target.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EncodeKey') is not None:
            self.encode_key = m.get('EncodeKey')

        if m.get('EncodeType') is not None:
            self.encode_type = m.get('EncodeType')

        if m.get('IsDebug') is not None:
            self.is_debug = m.get('IsDebug')

        if m.get('MessageTemplateId') is not None:
            self.message_template_id = m.get('MessageTemplateId')

        if m.get('OrganizationId') is not None:
            self.organization_id = m.get('OrganizationId')

        if m.get('PlaceHolder') is not None:
            self.place_holder = m.get('PlaceHolder')

        if m.get('SendTarget') is not None:
            temp_model = main_models.PushDeviceNotificationRequestBodySendTarget()
            self.send_target = temp_model.from_map(m.get('SendTarget'))

        return self

class PushDeviceNotificationRequestBodySendTarget(DaraModel):
    def __init__(
        self,
        target_identity: str = None,
        target_type: str = None,
    ):
        # The identity value corresponding to the push target type.
        self.target_identity = target_identity
        # The target type for push, used to obtain the corresponding device type.  
        # DEVICE_UNION_ID: Device unionId  
        # DEVICE_OPEN_ID: Device openId
        self.target_type = target_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.target_identity is not None:
            result['TargetIdentity'] = self.target_identity

        if self.target_type is not None:
            result['TargetType'] = self.target_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('TargetIdentity') is not None:
            self.target_identity = m.get('TargetIdentity')

        if m.get('TargetType') is not None:
            self.target_type = m.get('TargetType')

        return self

class PushDeviceNotificationRequestTenantInfo(DaraModel):
    def __init__(
        self,
        subject_id: str = None,
    ):
        # Cat Spirit application ID obtained after creating an application in [Developer Platform - Skill Applications].
        self.subject_id = subject_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.subject_id is not None:
            result['SubjectId'] = self.subject_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('SubjectId') is not None:
            self.subject_id = m.get('SubjectId')

        return self

