# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class AddSmarttagTemplateRequest(DaraModel):
    def __init__(
        self,
        analyse_types: str = None,
        face_category_ids: str = None,
        face_custom_params_config: str = None,
        industry: str = None,
        is_default: bool = None,
        keyword_config: str = None,
        knowledge_config: str = None,
        label_custom_category_ids: str = None,
        label_custom_params_config: str = None,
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
        template_name: str = None,
    ):
        # The analysis types. You can select multiple types and separate them with commas (,). The following types are supported: 
        # > Make sure that the file to be analyzed contains the results of the selected analysis types. Otherwise, the query result may be empty. For example, if you select ocr as the analysis type but the uploaded image does not contain OCR results, an empty result is returned.
        # 
        # - **ocr**: recognizes labels from text in images.
        # - **asr**: recognizes labels from audio speech.
        # - **classification**: video categorization.
        # - **shows**: recognizes TV shows in videos.
        # - **face**: recognizes faces in videos or images.
        # - **role**: recognizes character roles in videos.
        # - **object**: recognizes objects in videos.
        # - **tvstation**: recognizes TV station logos in videos.
        # - **action**: recognizes action events in videos.
        # - **emotion**: recognizes facial expressions in videos.
        # - **landmark**: recognizes landmarks in videos.
        # - **scene**: recognizes scenarios in videos.
        # - **movieIp**: recognizes movie IPs in videos. This type is currently supported only in the China (Beijing) region.
        # - **subtitle**: caption fetch feature.
        # 
        # The mapping between analysis types and billable items is as follows:
        # 
        # > Fees are generated for the analysis types enabled by configuring the smart tagging feature through this operation. For billing standards, see [Billable items](https://help.aliyun.com/document_detail/299952.html).
        # 
        # - Video categorization and structured labels: All analysis types except face, ocr, and asr belong to this billable item. Fees are not accumulated.
        # - Video face recognition: enabled when face is selected.
        # - Video text recognition labels: enabled when ocr is selected.
        # - Video speech recognition labels: enabled when asr is selected.
        # 
        # This parameter is required.
        self.analyse_types = analyse_types
        # The IDs of the face libraries used for recognition. You can select multiple IDs and separate them with commas (,). You can specify system face library IDs and custom face library IDs. The system face library IDs are as follows:
        # 
        # - **celebrity**: celebrities.
        # - **politician**: political figures.
        # - **sensitive**: sensitive figures.
        # 
        # For custom face library IDs, see [Register custom faces](https://help.aliyun.com/document_detail/187777.html).
        self.face_category_ids = face_category_ids
        # The parameters of the face algorithm in JSON string format. Currently, you can adjust the face detection threshold and face recognition threshold.
        # 
        # - **faceDetThreshold**: the face detection threshold. The default value is 0.999. This parameter takes effect only for unknown face analysis.
        # 
        # - **faceRegThreshold**: the face recognition threshold. The default value is 0.9.
        self.face_custom_params_config = face_custom_params_config
        # The industry of the file to be analyzed. Default value: **common** (general industry). Select an appropriate industry so that the system can match the algorithm combinations suitable for the industry in the background. Valid values: 
        # 
        # - **microVideo**: short video industry.
        # - **common**: general industry.
        # 
        # This parameter is required.
        self.industry = industry
        # Specifies whether to set the template as the default template. If the template is set as the default template and no transcoding template is specified during transcoding, the default template is used. Valid values: **true** and **false**. Default value: **false**. An Alibaba Cloud account can have only one default template. An error is reported if you set multiple default templates.
        self.is_default = is_default
        # The keyword tag configuration. The **type** field specifies the part-of-speech categories. You can select multiple categories and separate them with commas (,). The following categories are supported:
        # 
        # - **name**: person name.
        # 
        # - **location**: location name.
        # 
        # - **organization**: organization name.
        # 
        # - **other**: other.
        # 
        # > If KeywordConfig is not passed, the Keyword field is invalid (not a JSON string), KeywordsConfig does not contain the type field, or the type field is invalid, keywords of all types are returned by default.
        self.keyword_config = keyword_config
        # The scope of knowledge graph information fields recognized in the returned tag results in Smart Tagging 2.0 and 2.0-custom modes. For more information about knowledge graph information, see [Knowledge graph fields in smart tagging operations](https://help.aliyun.com/document_detail/356383.html). If this parameter is not specified, is empty, or is invalid (not a JSON string), the following fields are returned by default:
        # 
        # - movie:
        # 
        #     - name: the IP name.
        # 
        #     - alias: the IP alias.
        #     - chnl: the category.
        #     - genre: the genre.
        #     - country: the producing country or region.
        #     - language: the language.
        #     - releaseYear: the release year.
        # 
        # - music:
        # 
        #     - songName: the song name.
        #     - artistName: the artist name.
        #     - artistArea: the region of the artist, such as Chinese, Japanese, Korean, European and American, or other.
        #     - albumName: the album name.
        # 
        # - person:
        # 
        #     - name: the name.
        #     - gender: the gender.
        #     - citizenship: the citizenship.
        #     - occupation: the occupation.
        #     - classification: the classification.
        #     - nationality: the nationality.
        #     - birthPlace: the birthplace.
        #     - birthDate: the birth date.
        # 
        # - landmark:
        #     - name: the name.
        #     - nameEn: the English name.
        #     - description: the description.
        #     - address: the address.
        # 
        # - item:
        # 
        #     - brandName: the brand name.
        #     - finegrainName: the fine-grained description.
        self.knowledge_config = knowledge_config
        # The IDs of the custom tag libraries used for recognition. You can select multiple IDs and separate them with commas (,).
        self.label_custom_category_ids = label_custom_category_ids
        # The parameter settings for additional custom label libraries. Currently, only threshold settings are supported.
        # {"threshold": xxx}
        self.label_custom_params_config = label_custom_params_config
        # The tagging type. The following types are supported:
        # 
        # - **auto**: machine tagging.
        # 
        # - **hmi**: human-machine collaboration.
        self.label_type = label_type
        # The smart tagging version. Default value: 1.0. Valid values:
        # 
        # - 1.0: Smart Tagging 1.0.
        # 
        # - 2.0: Smart Tagging 2.0 (CPV tags).
        # 
        # - 2.0-custom: Smart Tagging 2.0-custom (custom model for CPV tags).
        self.label_version = label_version
        # The IDs of the landmark libraries used for recognition. You can select multiple IDs and separate them with commas (,). You can specify system landmark library IDs and custom landmark library IDs. The system landmark library IDs are as follows:
        # 
        # - common: general.
        # 
        # For custom landmark library IDs, see [Register custom entity photos](https://help.aliyun.com/document_detail/451182.html).
        self.landmark_group_ids = landmark_group_ids
        # The IDs of the object libraries used for recognition. You can select multiple IDs and separate them with commas (,). You can specify system object library IDs and custom object library IDs. The system object library IDs are as follows:
        # 
        # - **general**: general.
        # 
        # - **item**: commodities.
        # 
        # - **weapon**: weapons.
        # 
        # - **animal**: animals.
        # 
        # For custom object library IDs, see [Register custom entities](https://help.aliyun.com/document_detail/451180.html).
        self.object_group_ids = object_group_ids
        self.owner_account = owner_account
        self.owner_id = owner_id
        self.resource_owner_account = resource_owner_account
        self.resource_owner_id = resource_owner_id
        # The scenarios of the file to be analyzed. Select appropriate scenarios so that the system can match the applicable algorithm combinations in the background. Valid values:
        # 
        # - **search**: search scenario.
        # - **recommend**: recommendation scenario.
        # 
        # - Default value: **search**.
        # 
        # This parameter is required.
        self.scene = scene
        # The smart tagging template configuration, passed as a JSON string. Configuration items include the industry, scenarios, and analysis types. The passed configuration items overwrite the corresponding original configurations in the template.
        self.template_config = template_config
        # The custom template name. The name can contain Chinese and English characters and must be up to 120 characters in length.
        # 
        # This parameter is required.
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

        if self.label_custom_category_ids is not None:
            result['LabelCustomCategoryIds'] = self.label_custom_category_ids

        if self.label_custom_params_config is not None:
            result['LabelCustomParamsConfig'] = self.label_custom_params_config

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

        if m.get('LabelCustomCategoryIds') is not None:
            self.label_custom_category_ids = m.get('LabelCustomCategoryIds')

        if m.get('LabelCustomParamsConfig') is not None:
            self.label_custom_params_config = m.get('LabelCustomParamsConfig')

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

        if m.get('TemplateName') is not None:
            self.template_name = m.get('TemplateName')

        return self

