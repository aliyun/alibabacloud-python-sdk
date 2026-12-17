# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateSmarttagTemplateRequest(DaraModel):
    def __init__(
        self,
        analyse_types: str = None,
        face_category_ids: str = None,
        face_custom_params_config: str = None,
        industry: str = None,
        is_default: bool = None,
        keyword_config: str = None,
        knowledge_config: str = None,
        label_type: str = None,
        label_version: str = None,
        landmark_group_ids: str = None,
        object_group_ids: str = None,
        owner_account: str = None,
        owner_id: int = None,
        resource_owner_account: str = None,
        resource_owner_id: int = None,
        scene: str = None,
        template_config: str = None,
        template_id: str = None,
        template_name: str = None,
    ):
        # The analysis types. You can specify multiple types and separate them with commas (,). Valid values:
        # 
        # - **ocr**: recognizes labels from text in images.
        # - **asr**: recognizes labels from audio speech.
        # - **classification**: video categorization.
        # - **shows**: recognizes TV shows in videos.
        # - **face**: recognizes faces in videos.
        # - **role**: recognizes character roles in videos.
        # - **object**: recognizes objects in videos.
        # - **tvstation**: recognizes TV station logos in videos.
        # - **action**: recognizes actions and events in videos.
        # - **emotion**: recognizes facial expressions in videos.
        # - **landmark**: recognizes landmarks in videos.
        # - **scene**: recognizes scenarios in videos.
        # 
        # - **movielp**: recognizes movie IPs in videos.
        # 
        # - **subtitle**: the caption fetch feature.
        self.analyse_types = analyse_types
        # The IDs of the face libraries used for recognition. You can specify multiple IDs and separate them with commas (,). You can specify system face library IDs and custom face library IDs. The system face library IDs are as follows:
        # 
        # - **celebrity**: celebrities.
        # - **politician**: politicians.
        # - **sensitive**: sensitive figures.
        # 
        # Default value: **celebrity**, **politician**, and **sensitive**.
        # 
        # > For more information about custom face library IDs, see [Custom face API description](https://help.aliyun.com/document_detail/187777.html).
        self.face_category_ids = face_category_ids
        # The parameters for the face algorithm in JSON string format. Currently, the face detection threshold and face recognition threshold are supported.
        # 
        # - **faceDetThreshold**: the face detection threshold. Default value: 0.999. This parameter takes effect only for unknown face analysis.
        # 
        # - **faceRegThreshold**: the face recognition threshold. Default value: 0.9.
        self.face_custom_params_config = face_custom_params_config
        # The industry of the file to be analyzed. Default value: **common** (general industry). Select an appropriate industry so that the system can match the algorithm combination applicable to the industry in the background. Valid values: 
        # 
        # - **microVideo**: short video industry.
        # - **common**: general industry.
        self.industry = industry
        # Specifies whether the template is the default template. Valid values:
        # 
        # - **true**: yes.
        # - **false**: no.
        # 
        # Default value: **false**. A user can have only one default template.
        self.is_default = is_default
        # The keyword tag configuration. The type parameter specifies the part-of-speech categories. You can specify multiple categories and separate them with commas (,). Valid values:
        # 
        # - name: person name
        # 
        # - location: location name
        # 
        # - organization: organization name
        # 
        # - other: other
        # 
        # > If KeywordConfig is not passed, the Keyword field is invalid (not a JSON string), KeywordsConfig does not contain the type field, or the type field is invalid, keywords of all types are returned by default.
        self.keyword_config = keyword_config
        # The field scope of the knowledge graph information recognized in the returned tag results in Smart Tag 2.0 and 2.0-custom modes. For more information about the knowledge graph, see [Description of knowledge graph fields in smart tag operations](https://help.aliyun.com/document_detail/356383.html). If this parameter is not specified, is empty, or is invalid (not a JSON string), the following fields are returned by default:
        # 
        # - movie:
        # 
        #     - name: IP name
        # 
        #     - alias: IP alias
        #     - chnl: category
        #     - genre: genre
        #     - country: producing country or region
        #     - language: language
        #     - releaseYear: release year
        # 
        # - music:
        # 
        #     - songName: song name
        #     - artistName: artist name
        #     - artistArea: artist region, such as Chinese, Japanese, Korean, European and American, or other
        #     - albumName: album name
        # 
        # - person:
        # 
        #     - name: name
        #     - gender: gender
        #     - citizenship: nationality
        #     - occupation: occupation
        #     - classification: category
        #     - nationality: ethnicity
        #     - birthPlace: birthplace
        #     - birthDate: date of birth
        # 
        # - landmark:
        #     - name: name
        #     - nameEn: English name
        #     - description: description
        #     - address: address
        # 
        # - item:
        # 
        #     - brandName: brand
        #     - finegrainName: fine-grained description
        self.knowledge_config = knowledge_config
        # The tagging type. Default value: **auto**. Valid values:
        # 
        # - **auto**: machine tagging.
        # 
        # - **hmi**: human-machine collaboration.
        self.label_type = label_type
        # The smart tag version. Default value: 1.0. Valid values:
        # 
        # - 1.0: Smart Tag 1.0.
        # 
        # - 2.0: Smart Tag 2.0 (CPV tags).
        # 
        # - 2.0-custom: Smart Tag 2.0-custom (custom model for CPV tags).
        self.label_version = label_version
        # The IDs of the landmark libraries used for recognition. You can specify multiple IDs and separate them with commas (,). You can specify system landmark library IDs and custom landmark library IDs. The system landmark library IDs are as follows:
        # 
        # - **common**: general.
        # 
        # - For more information about custom landmark library IDs, see the description of the [Register custom entity photo](https://help.aliyun.com/document_detail/451182.html) operation.
        self.landmark_group_ids = landmark_group_ids
        # The IDs of the object libraries used for recognition. You can specify multiple IDs and separate them with commas (,). You can specify system object library IDs and custom object library IDs. The system object library IDs are as follows:
        # 
        # - **general**: general.
        # 
        # - **item**: commodities.
        # 
        # - **weapon**: weapons.
        # 
        # - **animal**: animals.
        # 
        # - For more information about custom object library IDs, see the description of the [Register custom entity](https://help.aliyun.com/document_detail/451180.html) operation.
        self.object_group_ids = object_group_ids
        self.owner_account = owner_account
        self.owner_id = owner_id
        self.resource_owner_account = resource_owner_account
        self.resource_owner_id = resource_owner_id
        # The scenario. Select an appropriate scenario so that the system can match the applicable algorithm combination in the background. Valid values:
        # 
        # - **search**: search scenario.
        # - **recommend**: recommendation scenario.
        # 
        # - Default value: **search**.
        self.scene = scene
        # The smart tag template configuration in JSON character string format. Configuration items include the industry, scenarios, and analysis types. The passed configuration items overwrite the corresponding original configurations in the template.
        self.template_config = template_config
        # The template ID. You can obtain the ID from the response parameters of the [Add template](https://help.aliyun.com/document_detail/187759.html) operation.
        # 
        # This parameter is required.
        self.template_id = template_id
        # The custom template name. The name can contain Chinese and English characters and must be up to 120 characters in length.
        self.template_name = template_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.analyse_types is not None:
            result['AnalyseTypes'] = self.analyse_types

        if self.face_category_ids is not None:
            result['FaceCategoryIds'] = self.face_category_ids

        if self.face_custom_params_config is not None:
            result['FaceCustomParamsConfig'] = self.face_custom_params_config

        if self.industry is not None:
            result['Industry'] = self.industry

        if self.is_default is not None:
            result['IsDefault'] = self.is_default

        if self.keyword_config is not None:
            result['KeywordConfig'] = self.keyword_config

        if self.knowledge_config is not None:
            result['KnowledgeConfig'] = self.knowledge_config

        if self.label_type is not None:
            result['LabelType'] = self.label_type

        if self.label_version is not None:
            result['LabelVersion'] = self.label_version

        if self.landmark_group_ids is not None:
            result['LandmarkGroupIds'] = self.landmark_group_ids

        if self.object_group_ids is not None:
            result['ObjectGroupIds'] = self.object_group_ids

        if self.owner_account is not None:
            result['OwnerAccount'] = self.owner_account

        if self.owner_id is not None:
            result['OwnerId'] = self.owner_id

        if self.resource_owner_account is not None:
            result['ResourceOwnerAccount'] = self.resource_owner_account

        if self.resource_owner_id is not None:
            result['ResourceOwnerId'] = self.resource_owner_id

        if self.scene is not None:
            result['Scene'] = self.scene

        if self.template_config is not None:
            result['TemplateConfig'] = self.template_config

        if self.template_id is not None:
            result['TemplateId'] = self.template_id

        if self.template_name is not None:
            result['TemplateName'] = self.template_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AnalyseTypes') is not None:
            self.analyse_types = m.get('AnalyseTypes')

        if m.get('FaceCategoryIds') is not None:
            self.face_category_ids = m.get('FaceCategoryIds')

        if m.get('FaceCustomParamsConfig') is not None:
            self.face_custom_params_config = m.get('FaceCustomParamsConfig')

        if m.get('Industry') is not None:
            self.industry = m.get('Industry')

        if m.get('IsDefault') is not None:
            self.is_default = m.get('IsDefault')

        if m.get('KeywordConfig') is not None:
            self.keyword_config = m.get('KeywordConfig')

        if m.get('KnowledgeConfig') is not None:
            self.knowledge_config = m.get('KnowledgeConfig')

        if m.get('LabelType') is not None:
            self.label_type = m.get('LabelType')

        if m.get('LabelVersion') is not None:
            self.label_version = m.get('LabelVersion')

        if m.get('LandmarkGroupIds') is not None:
            self.landmark_group_ids = m.get('LandmarkGroupIds')

        if m.get('ObjectGroupIds') is not None:
            self.object_group_ids = m.get('ObjectGroupIds')

        if m.get('OwnerAccount') is not None:
            self.owner_account = m.get('OwnerAccount')

        if m.get('OwnerId') is not None:
            self.owner_id = m.get('OwnerId')

        if m.get('ResourceOwnerAccount') is not None:
            self.resource_owner_account = m.get('ResourceOwnerAccount')

        if m.get('ResourceOwnerId') is not None:
            self.resource_owner_id = m.get('ResourceOwnerId')

        if m.get('Scene') is not None:
            self.scene = m.get('Scene')

        if m.get('TemplateConfig') is not None:
            self.template_config = m.get('TemplateConfig')

        if m.get('TemplateId') is not None:
            self.template_id = m.get('TemplateId')

        if m.get('TemplateName') is not None:
            self.template_name = m.get('TemplateName')

        return self

