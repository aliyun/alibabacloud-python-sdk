# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_dms20250414 import models as main_models
from darabonba.model import DaraModel

class DataAgentApplication(DaraModel):
    def __init__(
        self,
        agent_id: str = None,
        app_id: str = None,
        app_name: str = None,
        app_url: str = None,
        application_extra_info: str = None,
        application_revision: int = None,
        availability_error_code: str = None,
        availability_error_message: str = None,
        creator_name: str = None,
        creator_uid: str = None,
        description: str = None,
        gmt_created: str = None,
        gmt_modified: str = None,
        last_request: main_models.DataAgentApplicationLastRequest = None,
        main_uid: str = None,
        network_mode: str = None,
        observation_stale: bool = None,
        public_access_enabled: bool = None,
        ready: bool = None,
        region: str = None,
        security_group_id: str = None,
        session_id: str = None,
        status: str = None,
        v_switch_id: str = None,
        version_no: str = None,
        vpc_id: str = None,
        workspace_id: str = None,
    ):
        self.agent_id = agent_id
        self.app_id = app_id
        self.app_name = app_name
        self.app_url = app_url
        self.application_extra_info = application_extra_info
        self.application_revision = application_revision
        self.availability_error_code = availability_error_code
        self.availability_error_message = availability_error_message
        self.creator_name = creator_name
        self.creator_uid = creator_uid
        self.description = description
        self.gmt_created = gmt_created
        self.gmt_modified = gmt_modified
        self.last_request = last_request
        self.main_uid = main_uid
        self.network_mode = network_mode
        self.observation_stale = observation_stale
        self.public_access_enabled = public_access_enabled
        self.ready = ready
        self.region = region
        self.security_group_id = security_group_id
        self.session_id = session_id
        self.status = status
        self.v_switch_id = v_switch_id
        self.version_no = version_no
        self.vpc_id = vpc_id
        self.workspace_id = workspace_id

    def validate(self):
        if self.last_request:
            self.last_request.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.agent_id is not None:
            result['AgentId'] = self.agent_id

        if self.app_id is not None:
            result['AppId'] = self.app_id

        if self.app_name is not None:
            result['AppName'] = self.app_name

        if self.app_url is not None:
            result['AppUrl'] = self.app_url

        if self.application_extra_info is not None:
            result['ApplicationExtraInfo'] = self.application_extra_info

        if self.application_revision is not None:
            result['ApplicationRevision'] = self.application_revision

        if self.availability_error_code is not None:
            result['AvailabilityErrorCode'] = self.availability_error_code

        if self.availability_error_message is not None:
            result['AvailabilityErrorMessage'] = self.availability_error_message

        if self.creator_name is not None:
            result['CreatorName'] = self.creator_name

        if self.creator_uid is not None:
            result['CreatorUid'] = self.creator_uid

        if self.description is not None:
            result['Description'] = self.description

        if self.gmt_created is not None:
            result['GmtCreated'] = self.gmt_created

        if self.gmt_modified is not None:
            result['GmtModified'] = self.gmt_modified

        if self.last_request is not None:
            result['LastRequest'] = self.last_request.to_map()

        if self.main_uid is not None:
            result['MainUid'] = self.main_uid

        if self.network_mode is not None:
            result['NetworkMode'] = self.network_mode

        if self.observation_stale is not None:
            result['ObservationStale'] = self.observation_stale

        if self.public_access_enabled is not None:
            result['PublicAccessEnabled'] = self.public_access_enabled

        if self.ready is not None:
            result['Ready'] = self.ready

        if self.region is not None:
            result['Region'] = self.region

        if self.security_group_id is not None:
            result['SecurityGroupId'] = self.security_group_id

        if self.session_id is not None:
            result['SessionId'] = self.session_id

        if self.status is not None:
            result['Status'] = self.status

        if self.v_switch_id is not None:
            result['VSwitchId'] = self.v_switch_id

        if self.version_no is not None:
            result['VersionNo'] = self.version_no

        if self.vpc_id is not None:
            result['VpcId'] = self.vpc_id

        if self.workspace_id is not None:
            result['WorkspaceId'] = self.workspace_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AgentId') is not None:
            self.agent_id = m.get('AgentId')

        if m.get('AppId') is not None:
            self.app_id = m.get('AppId')

        if m.get('AppName') is not None:
            self.app_name = m.get('AppName')

        if m.get('AppUrl') is not None:
            self.app_url = m.get('AppUrl')

        if m.get('ApplicationExtraInfo') is not None:
            self.application_extra_info = m.get('ApplicationExtraInfo')

        if m.get('ApplicationRevision') is not None:
            self.application_revision = m.get('ApplicationRevision')

        if m.get('AvailabilityErrorCode') is not None:
            self.availability_error_code = m.get('AvailabilityErrorCode')

        if m.get('AvailabilityErrorMessage') is not None:
            self.availability_error_message = m.get('AvailabilityErrorMessage')

        if m.get('CreatorName') is not None:
            self.creator_name = m.get('CreatorName')

        if m.get('CreatorUid') is not None:
            self.creator_uid = m.get('CreatorUid')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('GmtCreated') is not None:
            self.gmt_created = m.get('GmtCreated')

        if m.get('GmtModified') is not None:
            self.gmt_modified = m.get('GmtModified')

        if m.get('LastRequest') is not None:
            temp_model = main_models.DataAgentApplicationLastRequest()
            self.last_request = temp_model.from_map(m.get('LastRequest'))

        if m.get('MainUid') is not None:
            self.main_uid = m.get('MainUid')

        if m.get('NetworkMode') is not None:
            self.network_mode = m.get('NetworkMode')

        if m.get('ObservationStale') is not None:
            self.observation_stale = m.get('ObservationStale')

        if m.get('PublicAccessEnabled') is not None:
            self.public_access_enabled = m.get('PublicAccessEnabled')

        if m.get('Ready') is not None:
            self.ready = m.get('Ready')

        if m.get('Region') is not None:
            self.region = m.get('Region')

        if m.get('SecurityGroupId') is not None:
            self.security_group_id = m.get('SecurityGroupId')

        if m.get('SessionId') is not None:
            self.session_id = m.get('SessionId')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('VSwitchId') is not None:
            self.v_switch_id = m.get('VSwitchId')

        if m.get('VersionNo') is not None:
            self.version_no = m.get('VersionNo')

        if m.get('VpcId') is not None:
            self.vpc_id = m.get('VpcId')

        if m.get('WorkspaceId') is not None:
            self.workspace_id = m.get('WorkspaceId')

        return self

class DataAgentApplicationLastRequest(DaraModel):
    def __init__(
        self,
        action: str = None,
        error_code: str = None,
        error_message: str = None,
    ):
        self.action = action
        self.error_code = error_code
        self.error_message = error_message

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.action is not None:
            result['Action'] = self.action

        if self.error_code is not None:
            result['ErrorCode'] = self.error_code

        if self.error_message is not None:
            result['ErrorMessage'] = self.error_message

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Action') is not None:
            self.action = m.get('Action')

        if m.get('ErrorCode') is not None:
            self.error_code = m.get('ErrorCode')

        if m.get('ErrorMessage') is not None:
            self.error_message = m.get('ErrorMessage')

        return self

