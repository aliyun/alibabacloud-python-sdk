# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class GetAgentResponseBody(DaraModel):
    def __init__(
        self,
        agent_id: str = None,
        auth_mode: str = None,
        avatar_url: str = None,
        business_analysis: List[str] = None,
        business_logics: List[str] = None,
        code: str = None,
        connection_codes: List[str] = None,
        department_id: str = None,
        description: str = None,
        display_name: str = None,
        gmt_create: str = None,
        gmt_modified: str = None,
        graph_name: str = None,
        is_active: bool = None,
        job_description: str = None,
        linked_directories: List[str] = None,
        message: str = None,
        operating_object_name: str = None,
        primary_object_type: str = None,
        recommended_skills: List[str] = None,
        relation_object_types: List[str] = None,
        request_id: str = None,
        skills: List[str] = None,
    ):
        # The ID of the digital worker, represented as a decimal string.
        self.agent_id = agent_id
        # The authorization mode for using the worker. SPECIFIED_USERS indicates specified users, and ALL_USERS indicates all users.
        self.auth_mode = auth_mode
        # The avatar URL of the digital worker. This field is an empty string if no custom avatar is set.
        self.avatar_url = avatar_url
        # The list of configured business analysis references.
        self.business_analysis = business_analysis
        # The list of configured business logic references.
        self.business_logics = business_logics
        # The business execution status code. The value is 200 if the request is successful.
        self.code = code
        # The list of codes of associated application connections. If the name bindings of historical workers with the same name cannot be distinguished, this list does not return valid binding values.
        self.connection_codes = connection_codes
        # The ID of the valid position department to which the worker belongs, represented as a decimal string. This field is empty if the worker does not belong to a valid department.
        self.department_id = department_id
        # The business description of the digital worker.
        self.description = description
        # The display name of the digital worker.
        self.display_name = display_name
        # The creation time of the digital worker, in RFC 3339 format in the UTC time zone, ending with Z.
        self.gmt_create = gmt_create
        # The time when the digital worker was last modified, in RFC 3339 format in the UTC time zone, ending with Z.
        self.gmt_modified = gmt_modified
        # The technical name of the graph bound to the worker. This field is empty if no graph is bound.
        self.graph_name = graph_name
        # Indicates whether the digital worker is enabled.
        self.is_active = is_active
        # The responsibility or job description of the digital worker.
        self.job_description = job_description
        # The list of root directory IDs of the enterprise knowledge base explicitly bound to the worker.
        self.linked_directories = linked_directories
        # The business result description.
        self.message = message
        # The technical name of the digital worker.
        self.operating_object_name = operating_object_name
        # The technical name of the configured primary object type.
        self.primary_object_type = primary_object_type
        # The list of codes of skills recommended for display. If the name bindings of historical workers with the same name cannot be distinguished, this list does not return valid binding values.
        self.recommended_skills = recommended_skills
        # The list of technical names of associated object types.
        self.relation_object_types = relation_object_types
        # The unique identifier of the request, which can be used for troubleshooting.
        self.request_id = request_id
        # The list of codes of associated skills. If the name bindings of historical workers with the same name cannot be distinguished, this list does not return valid binding values.
        self.skills = skills

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.agent_id is not None:
            result['agentId'] = self.agent_id

        if self.auth_mode is not None:
            result['authMode'] = self.auth_mode

        if self.avatar_url is not None:
            result['avatarUrl'] = self.avatar_url

        if self.business_analysis is not None:
            result['businessAnalysis'] = self.business_analysis

        if self.business_logics is not None:
            result['businessLogics'] = self.business_logics

        if self.code is not None:
            result['code'] = self.code

        if self.connection_codes is not None:
            result['connectionCodes'] = self.connection_codes

        if self.department_id is not None:
            result['departmentId'] = self.department_id

        if self.description is not None:
            result['description'] = self.description

        if self.display_name is not None:
            result['displayName'] = self.display_name

        if self.gmt_create is not None:
            result['gmtCreate'] = self.gmt_create

        if self.gmt_modified is not None:
            result['gmtModified'] = self.gmt_modified

        if self.graph_name is not None:
            result['graphName'] = self.graph_name

        if self.is_active is not None:
            result['isActive'] = self.is_active

        if self.job_description is not None:
            result['jobDescription'] = self.job_description

        if self.linked_directories is not None:
            result['linkedDirectories'] = self.linked_directories

        if self.message is not None:
            result['message'] = self.message

        if self.operating_object_name is not None:
            result['operatingObjectName'] = self.operating_object_name

        if self.primary_object_type is not None:
            result['primaryObjectType'] = self.primary_object_type

        if self.recommended_skills is not None:
            result['recommendedSkills'] = self.recommended_skills

        if self.relation_object_types is not None:
            result['relationObjectTypes'] = self.relation_object_types

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.skills is not None:
            result['skills'] = self.skills

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('agentId') is not None:
            self.agent_id = m.get('agentId')

        if m.get('authMode') is not None:
            self.auth_mode = m.get('authMode')

        if m.get('avatarUrl') is not None:
            self.avatar_url = m.get('avatarUrl')

        if m.get('businessAnalysis') is not None:
            self.business_analysis = m.get('businessAnalysis')

        if m.get('businessLogics') is not None:
            self.business_logics = m.get('businessLogics')

        if m.get('code') is not None:
            self.code = m.get('code')

        if m.get('connectionCodes') is not None:
            self.connection_codes = m.get('connectionCodes')

        if m.get('departmentId') is not None:
            self.department_id = m.get('departmentId')

        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('displayName') is not None:
            self.display_name = m.get('displayName')

        if m.get('gmtCreate') is not None:
            self.gmt_create = m.get('gmtCreate')

        if m.get('gmtModified') is not None:
            self.gmt_modified = m.get('gmtModified')

        if m.get('graphName') is not None:
            self.graph_name = m.get('graphName')

        if m.get('isActive') is not None:
            self.is_active = m.get('isActive')

        if m.get('jobDescription') is not None:
            self.job_description = m.get('jobDescription')

        if m.get('linkedDirectories') is not None:
            self.linked_directories = m.get('linkedDirectories')

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('operatingObjectName') is not None:
            self.operating_object_name = m.get('operatingObjectName')

        if m.get('primaryObjectType') is not None:
            self.primary_object_type = m.get('primaryObjectType')

        if m.get('recommendedSkills') is not None:
            self.recommended_skills = m.get('recommendedSkills')

        if m.get('relationObjectTypes') is not None:
            self.relation_object_types = m.get('relationObjectTypes')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('skills') is not None:
            self.skills = m.get('skills')

        return self

