# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_ice20201109 import models as main_models
from darabonba.model import DaraModel

class CreateEditingProjectResponseBody(DaraModel):
    def __init__(
        self,
        project: main_models.CreateEditingProjectResponseBodyProject = None,
        request_id: str = None,
    ):
        # The cloud editing project.
        self.project = project
        # Id of the request
        self.request_id = request_id

    def validate(self):
        if self.project:
            self.project.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.project is not None:
            result['Project'] = self.project.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Project') is not None:
            temp_model = main_models.CreateEditingProjectResponseBodyProject()
            self.project = temp_model.from_map(m.get('Project'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class CreateEditingProjectResponseBodyProject(DaraModel):
    def __init__(
        self,
        business_config: str = None,
        business_status: str = None,
        clips_param: str = None,
        cover_url: str = None,
        create_source: str = None,
        create_time: str = None,
        description: str = None,
        duration: float = None,
        modified_source: str = None,
        modified_time: str = None,
        project_id: str = None,
        project_type: str = None,
        status: int = None,
        status_name: str = None,
        template_id: str = None,
        template_type: str = None,
        timeline: str = None,
        title: str = None,
    ):
        # The business configuration of the project. You can ignore this parameter for standard editing projects.
        self.business_config = business_config
        # The business status of the project. You can ignore this parameter for standard editing projects.
        # 
        # - Reserving
        # 
        # - ReservationCanceled 
        # 
        # - BroadCasting
        # 
        # - LoadingFailed
        # 
        # - LiveFinished
        self.business_status = business_status
        # The material parameters for the template.
        self.clips_param = clips_param
        # The cover of the cloud editing project.
        self.cover_url = cover_url
        # The method used to create the cloud editing project.
        # 
        # - OpenAPI
        # 
        # - AliyunConsole
        # 
        # - WebSDK
        # 
        # - LiveEditingOpenAPI 
        # 
        # - LiveEditingConsole
        self.create_source = create_source
        # The time when the cloud editing project was created. The time follows the ISO 8601 standard and is displayed in UTC (ending with Z).
        self.create_time = create_time
        # The description of the project.
        self.description = description
        # The duration of the cloud editing project.
        self.duration = duration
        # The method used to modify the cloud editing project.
        # 
        # - OpenAPI
        # - AliyunConsole
        # - WebSDK
        # - LiveEditingOpenAPI 
        # - LiveEditingConsole
        self.modified_source = modified_source
        # The time when the cloud editing project was modified. The time follows the ISO 8601 standard and is displayed in UTC (ending with Z).
        self.modified_time = modified_time
        # The ID of the cloud editing project.
        self.project_id = project_id
        # The type of the editing project. Default value: EditingProject.
        # 
        # - EditingProject: standard editing project.
        # 
        # - LiveEditingProject: live streaming editing project.
        self.project_type = project_type
        # The status of the cloud editing project.
        # 
        # All cloud editing project statuses:
        # 
        # - 1: Draft.
        # 
        # - 2: Editing.
        # 
        # - 3: Producing.
        # 
        # - 4: Produced.
        # 
        # - 5: ProduceFailed.
        # 
        # - 7: Deleted.
        self.status = status
        # The name of the cloud editing status, which corresponds to the status name in the status list.
        self.status_name = status_name
        # The template ID.
        self.template_id = template_id
        # The template type of the cloud editing project.
        # 
        # - Timeline
        # 
        # - VETemplate
        self.template_type = template_type
        # The timeline of the cloud editing project in JSON format. For more information about the structure, see [TimeLine](~~198823#topic-2024662~~). If this field is empty, an empty timeline is created and the total duration of the cloud editing project is 0.
        self.timeline = timeline
        # The title of the cloud editing project.
        self.title = title

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.business_config is not None:
            result['BusinessConfig'] = self.business_config

        if self.business_status is not None:
            result['BusinessStatus'] = self.business_status

        if self.clips_param is not None:
            result['ClipsParam'] = self.clips_param

        if self.cover_url is not None:
            result['CoverURL'] = self.cover_url

        if self.create_source is not None:
            result['CreateSource'] = self.create_source

        if self.create_time is not None:
            result['CreateTime'] = self.create_time

        if self.description is not None:
            result['Description'] = self.description

        if self.duration is not None:
            result['Duration'] = self.duration

        if self.modified_source is not None:
            result['ModifiedSource'] = self.modified_source

        if self.modified_time is not None:
            result['ModifiedTime'] = self.modified_time

        if self.project_id is not None:
            result['ProjectId'] = self.project_id

        if self.project_type is not None:
            result['ProjectType'] = self.project_type

        if self.status is not None:
            result['Status'] = self.status

        if self.status_name is not None:
            result['StatusName'] = self.status_name

        if self.template_id is not None:
            result['TemplateId'] = self.template_id

        if self.template_type is not None:
            result['TemplateType'] = self.template_type

        if self.timeline is not None:
            result['Timeline'] = self.timeline

        if self.title is not None:
            result['Title'] = self.title

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BusinessConfig') is not None:
            self.business_config = m.get('BusinessConfig')

        if m.get('BusinessStatus') is not None:
            self.business_status = m.get('BusinessStatus')

        if m.get('ClipsParam') is not None:
            self.clips_param = m.get('ClipsParam')

        if m.get('CoverURL') is not None:
            self.cover_url = m.get('CoverURL')

        if m.get('CreateSource') is not None:
            self.create_source = m.get('CreateSource')

        if m.get('CreateTime') is not None:
            self.create_time = m.get('CreateTime')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('Duration') is not None:
            self.duration = m.get('Duration')

        if m.get('ModifiedSource') is not None:
            self.modified_source = m.get('ModifiedSource')

        if m.get('ModifiedTime') is not None:
            self.modified_time = m.get('ModifiedTime')

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        if m.get('ProjectType') is not None:
            self.project_type = m.get('ProjectType')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('StatusName') is not None:
            self.status_name = m.get('StatusName')

        if m.get('TemplateId') is not None:
            self.template_id = m.get('TemplateId')

        if m.get('TemplateType') is not None:
            self.template_type = m.get('TemplateType')

        if m.get('Timeline') is not None:
            self.timeline = m.get('Timeline')

        if m.get('Title') is not None:
            self.title = m.get('Title')

        return self

