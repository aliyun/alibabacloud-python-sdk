# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateEditingProjectRequest(DaraModel):
    def __init__(
        self,
        business_config: str = None,
        clips_param: str = None,
        cover_url: str = None,
        description: str = None,
        material_maps: str = None,
        project_type: str = None,
        template_id: str = None,
        template_type: str = None,
        timeline: str = None,
        title: str = None,
    ):
        # The business configuration of the project. You can ignore this parameter for standard editing projects.
        # 
        # - If the project is a live streaming editing project, OutputMediaConfig.StorageLocation is required.
        # 
        # - If OutputMediaConfig.Path is not specified, the produced live streaming clips are stored in the root directory by default. 
        # 
        # - OutputMediaTarget can be set to vod-media or oss-object. If not specified, the default value is oss-object.
        # 
        # - If OutputMediaTarget is set to vod-media, the Path parameter does not take effect.
        self.business_config = business_config
        # The material parameters for the template in JSON format. If TemplateId is specified, ClipsParam must also be specified. For more information about the format, see [Create and use standard templates](https://help.aliyun.com/document_detail/445399.html) and [Create and use advanced templates](https://help.aliyun.com/document_detail/445389.html).
        self.clips_param = clips_param
        # The cover of the cloud editing project.
        self.cover_url = cover_url
        # The description of the cloud editing project.
        self.description = description
        # The materials associated with the project. Separate multiple material IDs with commas (,). You can associate up to 10 material IDs of each type.
        self.material_maps = material_maps
        # The type of the editing project.
        # 
        # - EditingProject: standard editing project.
        # 
        # - LiveEditingProject: live streaming editing project.
        self.project_type = project_type
        # The template ID. You can use a template to quickly build a timeline.
        # >Notice: You must specify either Timeline or TemplateId, but not both. If TemplateId is specified, ClipsParam must also be specified.
        self.template_id = template_id
        # The templatetype. This parameter is required when you create a cloud editing project based on a template. Default value: Timeline.
        # Valid values:
        # - Timeline: standard template.
        # - VETemplate: advanced template.
        self.template_type = template_type
        # The timeline of the cloud editing project in JSON format.
        self.timeline = timeline
        # The title of the cloud editing project.
        # 
        # This parameter is required.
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

        if self.clips_param is not None:
            result['ClipsParam'] = self.clips_param

        if self.cover_url is not None:
            result['CoverURL'] = self.cover_url

        if self.description is not None:
            result['Description'] = self.description

        if self.material_maps is not None:
            result['MaterialMaps'] = self.material_maps

        if self.project_type is not None:
            result['ProjectType'] = self.project_type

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

        if m.get('ClipsParam') is not None:
            self.clips_param = m.get('ClipsParam')

        if m.get('CoverURL') is not None:
            self.cover_url = m.get('CoverURL')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('MaterialMaps') is not None:
            self.material_maps = m.get('MaterialMaps')

        if m.get('ProjectType') is not None:
            self.project_type = m.get('ProjectType')

        if m.get('TemplateId') is not None:
            self.template_id = m.get('TemplateId')

        if m.get('TemplateType') is not None:
            self.template_type = m.get('TemplateType')

        if m.get('Timeline') is not None:
            self.timeline = m.get('Timeline')

        if m.get('Title') is not None:
            self.title = m.get('Title')

        return self

