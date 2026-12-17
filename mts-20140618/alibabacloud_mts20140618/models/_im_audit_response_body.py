# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict, Any

from alibabacloud_mts20140618 import models as main_models
from darabonba.model import DaraModel

class ImAuditResponseBody(DaraModel):
    def __init__(
        self,
        image_quota_exceed: bool = None,
        image_results: main_models.ImAuditResponseBodyImageResults = None,
        request_id: str = None,
        text_quota_exceed: bool = None,
        text_results: main_models.ImAuditResponseBodyTextResults = None,
    ):
        # Indicates whether the queries per second (QPS) limit for image moderation is exceeded. Valid values:
        # - true: The limit is exceeded.
        # - false: The limit is not exceeded.
        # The default QPS limit for image moderation is 5.
        self.image_quota_exceed = image_quota_exceed
        # The image moderation results. If the call is successful (code=200), the results contain one or more elements. For more information about the parameters, see [Return data of the image and text moderation API](https://help.aliyun.com/document_detail/268644.html).
        self.image_results = image_results
        # The request ID.
        self.request_id = request_id
        # Indicates whether the queries per second (QPS) limit for text moderation is exceeded. Valid values:
        # - true: The limit is exceeded.
        # - false: The limit is not exceeded.
        # The default QPS limit for text moderation is 5.
        self.text_quota_exceed = text_quota_exceed
        # The text moderation results. If the call is successful (code=200), the results contain one or more elements. For more information about the parameters, see [Return data of the image and text moderation API](https://help.aliyun.com/document_detail/268644.html).
        self.text_results = text_results

    def validate(self):
        if self.image_results:
            self.image_results.validate()
        if self.text_results:
            self.text_results.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.image_quota_exceed is not None:
            result['ImageQuotaExceed'] = self.image_quota_exceed

        if self.image_results is not None:
            result['ImageResults'] = self.image_results.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.text_quota_exceed is not None:
            result['TextQuotaExceed'] = self.text_quota_exceed

        if self.text_results is not None:
            result['TextResults'] = self.text_results.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ImageQuotaExceed') is not None:
            self.image_quota_exceed = m.get('ImageQuotaExceed')

        if m.get('ImageResults') is not None:
            temp_model = main_models.ImAuditResponseBodyImageResults()
            self.image_results = temp_model.from_map(m.get('ImageResults'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('TextQuotaExceed') is not None:
            self.text_quota_exceed = m.get('TextQuotaExceed')

        if m.get('TextResults') is not None:
            temp_model = main_models.ImAuditResponseBodyTextResults()
            self.text_results = temp_model.from_map(m.get('TextResults'))

        return self

class ImAuditResponseBodyTextResults(DaraModel):
    def __init__(
        self,
        result: List[main_models.ImAuditResponseBodyTextResultsResult] = None,
    ):
        # The text moderation results.
        self.result = result

    def validate(self):
        if self.result:
            for v1 in self.result:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['result'] = []
        if self.result is not None:
            for k1 in self.result:
                result['result'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.result = []
        if m.get('result') is not None:
            for k1 in m.get('result'):
                temp_model = main_models.ImAuditResponseBodyTextResultsResult()
                self.result.append(temp_model.from_map(k1))

        return self

class ImAuditResponseBodyTextResultsResult(DaraModel):
    def __init__(
        self,
        code: int = None,
        content: str = None,
        data_id: str = None,
        msg: str = None,
        results: List[main_models.ImAuditResponseBodyTextResultsResultResults] = None,
        task_id: str = None,
    ):
        # The error code, which is the same as the HTTP status code. For more information, see [Error codes](https://help.aliyun.com/document_detail/29254.html).
        self.code = code
        # The moderated text, which corresponds to the text to be moderated in the request.
        self.content = content
        # The sequence number of the text.
        self.data_id = data_id
        # The response message of the request.
        self.msg = msg
        # The returned results. If the call is successful (code=200), the results contain one or more elements. Each element is a struct.
        self.results = results
        # The ID of the moderation task.
        self.task_id = task_id

    def validate(self):
        if self.results:
            for v1 in self.results:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['code'] = self.code

        if self.content is not None:
            result['content'] = self.content

        if self.data_id is not None:
            result['dataId'] = self.data_id

        if self.msg is not None:
            result['msg'] = self.msg

        result['results'] = []
        if self.results is not None:
            for k1 in self.results:
                result['results'].append(k1.to_map() if k1 else None)

        if self.task_id is not None:
            result['taskId'] = self.task_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')

        if m.get('content') is not None:
            self.content = m.get('content')

        if m.get('dataId') is not None:
            self.data_id = m.get('dataId')

        if m.get('msg') is not None:
            self.msg = m.get('msg')

        self.results = []
        if m.get('results') is not None:
            for k1 in m.get('results'):
                temp_model = main_models.ImAuditResponseBodyTextResultsResultResults()
                self.results.append(temp_model.from_map(k1))

        if m.get('taskId') is not None:
            self.task_id = m.get('taskId')

        return self

class ImAuditResponseBodyTextResultsResultResults(DaraModel):
    def __init__(
        self,
        details: List[main_models.ImAuditResponseBodyTextResultsResultResultsDetails] = None,
        label: str = None,
        rate: float = None,
        scene: str = None,
        suggestion: str = None,
    ):
        # The hit risk information. A single piece of text may hit multiple risk details.
        self.details = details
        # The category of the text spam detection result. Valid values:
        # 
        # - normal: Normal text.
        # 
        # - spam: Spam.
        # 
        # - ad: Advertising.
        # 
        # - politics: Political content.
        # 
        # - terrorism: Terrorism.
        # 
        # - abuse: Abuse.
        # 
        # - porn: Pornography.
        # 
        # - flood: Flooding.
        # 
        # - contraband: Contraband.
        # 
        # - meaningless: Meaningless content.
        # 
        # - customized: Custom (for example, matched a custom keyword).
        self.label = label
        # The confidence level score. Valid values: 0 (lowest confidence level) to 100 (highest confidence level). If suggestion is pass, a higher confidence level indicates a higher probability that the content is normal. If suggestion is review or block, a lower confidence level indicates a higher probability of a content violation.
        # 
        # > This value is for reference only. We strongly recommend that you do not use it in your business. Refer to the suggestion and label (or sublabel returned by some operations) results to determine whether there is a content violation.
        self.rate = rate
        # The detection scenario.
        self.scene = scene
        # The recommended What to do next to execute. Valid values:
        # 
        # - pass: The text is normal and can be directly allowed.
        # 
        # - review: The text requires further manual review.
        # 
        # - block: The text is non-compliant and can be directly deleted or restricted from public access.
        self.suggestion = suggestion

    def validate(self):
        if self.details:
            for v1 in self.details:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['details'] = []
        if self.details is not None:
            for k1 in self.details:
                result['details'].append(k1.to_map() if k1 else None)

        if self.label is not None:
            result['label'] = self.label

        if self.rate is not None:
            result['rate'] = self.rate

        if self.scene is not None:
            result['scene'] = self.scene

        if self.suggestion is not None:
            result['suggestion'] = self.suggestion

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.details = []
        if m.get('details') is not None:
            for k1 in m.get('details'):
                temp_model = main_models.ImAuditResponseBodyTextResultsResultResultsDetails()
                self.details.append(temp_model.from_map(k1))

        if m.get('label') is not None:
            self.label = m.get('label')

        if m.get('rate') is not None:
            self.rate = m.get('rate')

        if m.get('scene') is not None:
            self.scene = m.get('scene')

        if m.get('suggestion') is not None:
            self.suggestion = m.get('suggestion')

        return self

class ImAuditResponseBodyTextResultsResultResultsDetails(DaraModel):
    def __init__(
        self,
        label: str = None,
        contexts: List[main_models.ImAuditResponseBodyTextResultsResultResultsDetailsContexts] = None,
    ):
        # The category of the risk hit by the text. Valid values:
        # 
        # - spam: spam.
        # 
        # - ad: ad.
        # 
        # - politics: political content.
        # 
        # - terrorism: terrorist content.
        # 
        # - abuse: abusive content.
        # 
        # - porn: pornographic content.
        # 
        # - flood: flood.
        # 
        # - contraband: contraband.
        # 
        # - meaningless: meaningless content.
        self.label = label
        # The context information of the hit risk.
        self.contexts = contexts

    def validate(self):
        if self.contexts:
            for v1 in self.contexts:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.label is not None:
            result['Label'] = self.label

        result['contexts'] = []
        if self.contexts is not None:
            for k1 in self.contexts:
                result['contexts'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Label') is not None:
            self.label = m.get('Label')

        self.contexts = []
        if m.get('contexts') is not None:
            for k1 in m.get('contexts'):
                temp_model = main_models.ImAuditResponseBodyTextResultsResultResultsDetailsContexts()
                self.contexts.append(temp_model.from_map(k1))

        return self

class ImAuditResponseBodyTextResultsResultResultsDetailsContexts(DaraModel):
    def __init__(
        self,
        context: str = None,
        lib_code: str = None,
        lib_name: str = None,
        positions: List[str] = None,
        rule_type: str = None,
    ):
        # The risk keyword hit by the moderated text. This parameter is returned if a keyword is hit. If an algorithm model is hit, this parameter is not returned.
        self.context = context
        # The code of the custom text library. This parameter is returned only when your custom text library is hit. The value is the text library code returned by the system after the risk text library is created.
        self.lib_code = lib_code
        # The name of the custom text library. This parameter is returned only when a custom text library is hit. The value is the name specified when the text library is created.
        self.lib_name = lib_name
        # The position of the keyword in the original text. This parameter is returned if a keyword is hit.
        self.positions = positions
        # The type of the behavior rule. This parameter is returned only when a behavior rule is hit. Valid values:
        # - user_id
        # - ip
        # - umid
        # - content
        # - similar_content
        # - imei
        # - imsi
        self.rule_type = rule_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.context is not None:
            result['context'] = self.context

        if self.lib_code is not None:
            result['libCode'] = self.lib_code

        if self.lib_name is not None:
            result['libName'] = self.lib_name

        if self.positions is not None:
            result['positions'] = self.positions

        if self.rule_type is not None:
            result['ruleType'] = self.rule_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('context') is not None:
            self.context = m.get('context')

        if m.get('libCode') is not None:
            self.lib_code = m.get('libCode')

        if m.get('libName') is not None:
            self.lib_name = m.get('libName')

        if m.get('positions') is not None:
            self.positions = m.get('positions')

        if m.get('ruleType') is not None:
            self.rule_type = m.get('ruleType')

        return self

class ImAuditResponseBodyImageResults(DaraModel):
    def __init__(
        self,
        result: List[main_models.ImAuditResponseBodyImageResultsResult] = None,
    ):
        # The image moderation results.
        self.result = result

    def validate(self):
        if self.result:
            for v1 in self.result:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['result'] = []
        if self.result is not None:
            for k1 in self.result:
                result['result'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.result = []
        if m.get('result') is not None:
            for k1 in m.get('result'):
                temp_model = main_models.ImAuditResponseBodyImageResultsResult()
                self.result.append(temp_model.from_map(k1))

        return self

class ImAuditResponseBodyImageResultsResult(DaraModel):
    def __init__(
        self,
        code: int = None,
        data_id: str = None,
        extras: Dict[str, Any] = None,
        msg: str = None,
        results: List[main_models.ImAuditResponseBodyImageResultsResultResults] = None,
        task_id: str = None,
        url: str = None,
    ):
        # The error code, which is the same as the HTTP status code. This parameter is not returned if the operation is successful.
        self.code = code
        # The data ID of the moderated object.
        # 
        # > If dataId is specified in the request parameters, the corresponding dataId is returned.
        self.data_id = data_id
        # The additional information. In the ad scenario, this parameter may return the following content:
        # hitLibInfo: the information about the custom text library that is hit by the text in the image. The value is an array. For more information about the structure, see [hitLibInfo](https://help.aliyun.com/document_detail/268644.html).
        self.extras = extras
        # The response message of the request.
        self.msg = msg
        # The returned results. If the call is successful, the results contain one or more elements. Each element is a struct.
        self.results = results
        # The ID of the moderation task.
        self.task_id = task_id
        # The URL of the moderated object.
        self.url = url

    def validate(self):
        if self.results:
            for v1 in self.results:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['code'] = self.code

        if self.data_id is not None:
            result['dataId'] = self.data_id

        if self.extras is not None:
            result['extras'] = self.extras

        if self.msg is not None:
            result['msg'] = self.msg

        result['results'] = []
        if self.results is not None:
            for k1 in self.results:
                result['results'].append(k1.to_map() if k1 else None)

        if self.task_id is not None:
            result['taskId'] = self.task_id

        if self.url is not None:
            result['url'] = self.url

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')

        if m.get('dataId') is not None:
            self.data_id = m.get('dataId')

        if m.get('extras') is not None:
            self.extras = m.get('extras')

        if m.get('msg') is not None:
            self.msg = m.get('msg')

        self.results = []
        if m.get('results') is not None:
            for k1 in m.get('results'):
                temp_model = main_models.ImAuditResponseBodyImageResultsResultResults()
                self.results.append(temp_model.from_map(k1))

        if m.get('taskId') is not None:
            self.task_id = m.get('taskId')

        if m.get('url') is not None:
            self.url = m.get('url')

        return self

class ImAuditResponseBodyImageResultsResultResults(DaraModel):
    def __init__(
        self,
        label: str = None,
        rate: float = None,
        scene: str = None,
        suggestion: str = None,
        frames: List[main_models.ImAuditResponseBodyImageResultsResultResultsFrames] = None,
        hint_words_info: List[main_models.ImAuditResponseBodyImageResultsResultResultsHintWordsInfo] = None,
        logo_data: List[main_models.ImAuditResponseBodyImageResultsResultResultsLogoData] = None,
        ocr_data: List[str] = None,
        program_code_data: List[main_models.ImAuditResponseBodyImageResultsResultResultsProgramCodeData] = None,
        qrcode_data: List[str] = None,
        qrcode_locations: List[main_models.ImAuditResponseBodyImageResultsResultResultsQrcodeLocations] = None,
        sface_data: List[main_models.ImAuditResponseBodyImageResultsResultResultsSfaceData] = None,
    ):
        # The category of the moderation result. The categories vary based on the moderation scenario. Details:
        # 
        # - Categories for the porn scenario:
        # 
        #     - normal: normal.
        # 
        #     - sexy: sexy.
        # 
        #     - porn: pornographic.
        # 
        # - Categories for the terrorism scenario:
        # 
        #     - normal: normal.
        # 
        #     - bloody: bloody.
        # 
        #     - explosion: explosion and smoke.
        # 
        #     - outfit: special outfit.
        # 
        #     - logo: special logo.
        # 
        #     - weapon: weapon.
        # 
        #     - politics: political content.
        # 
        #     - violence: violence.
        #     
        #     - crowd: crowd.
        # 
        #     - parade: parade.
        # 
        #     - carcrash: car crash.
        # 
        #     - flag: flag.
        # 
        #     - location: landmark.
        # 
        #     - others: others.
        # 
        # - Categories for the ad scenario:
        # 
        #     - normal: normal.
        # 
        #     - ad: other ads.
        # 
        #     - politics: political content in text.
        # 
        #     - porn: pornographic content in text.
        # 
        #     - abuse: abusive content in text.
        # 
        #     - terrorism: terrorist content in text.
        # 
        #     - contraband: contraband content in text.
        # 
        #     - spam: other spam content in text.
        # 
        #     - npx: nuisance ad.
        # 
        #     - qrcode: QR code.
        # 
        #     - programCode: mini program code.
        # 
        # - Categories for the qrcode scenario:
        # 
        #     - normal: normal.
        # 
        #     - qrcode: QR code.
        # 
        #     - programCode: mini program code.
        # 
        # - Categories for the live scenario:
        # 
        #     - normal: normal.
        # 
        #     - meaningless: no content in the image, such as a black or white screen.
        # 
        #     - PIP: picture-in-picture.
        # 
        #     - smoking: smoking.
        # 
        #     - drivelive: in-car live streaming.
        # 
        # - Categories for the logo scenario:
        # 
        #     - normal: normal.
        # 
        #     - TV: controlled logo.
        # 
        #     - trademark: trademark.
        self.label = label
        # The confidence level. Valid values: 0 to 100. A value of 0 indicates the lowest confidence level, and a value of 100 indicates the highest confidence level. If suggestion is pass, a higher confidence level indicates a higher probability that the content is normal. If suggestion is review or block, a lower confidence level indicates a higher probability of a content violation.
        # 
        # > This value is for reference only. Do not use this value in your business logic. Use the suggestion and label (or sublabel returned by some operations) results to determine content violations.
        self.rate = rate
        # The image moderation scenario. Valid values:
        # 
        # - porn: intelligent pornography detection for images.
        # 
        # - terrorism: terrorist and political content detection for images.
        # 
        # - ad: ad and text violation detection.
        # 
        # - qrcode: QR code detection for images.
        # 
        # - live: undesirable scene detection for images.
        # 
        # - logo: logo detection for images.
        self.scene = scene
        # The recommended operation to execute. Valid values for what to do next:
        # 
        # - pass: The content is normal, and no further operation is required.
        # 
        # - review: The result is uncertain, and manual review is required.
        # 
        # - block: The content violates regulations. Delete the content or restrict its public access.
        self.suggestion = suggestion
        # The temporary access URLs of each frame image after truncation. This parameter is returned if the image to be moderated is truncated because it is too long.
        self.frames = frames
        # The information about the risk keywords hit by the ad text in the image. This parameter is returned when the image contains ads or text violations.
        self.hint_words_info = hint_words_info
        # The recognized logo information. This parameter is returned when the image contains a logo.
        self.logo_data = logo_data
        # ocrData
        self.ocr_data = ocr_data
        # The location information of the mini program code. This parameter is returned when the image contains a mini program code.
        self.program_code_data = program_code_data
        # The text information contained in all QR codes in the image. This parameter is returned when the image contains QR codes.
        self.qrcode_data = qrcode_data
        # The coordinate information of the QR codes recognized in the image.
        self.qrcode_locations = qrcode_locations
        # The recognized terrorist and political content information. This parameter is returned when the image contains terrorist or political content.
        self.sface_data = sface_data

    def validate(self):
        if self.frames:
            for v1 in self.frames:
                 if v1:
                    v1.validate()
        if self.hint_words_info:
            for v1 in self.hint_words_info:
                 if v1:
                    v1.validate()
        if self.logo_data:
            for v1 in self.logo_data:
                 if v1:
                    v1.validate()
        if self.program_code_data:
            for v1 in self.program_code_data:
                 if v1:
                    v1.validate()
        if self.qrcode_locations:
            for v1 in self.qrcode_locations:
                 if v1:
                    v1.validate()
        if self.sface_data:
            for v1 in self.sface_data:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.label is not None:
            result['Label'] = self.label

        if self.rate is not None:
            result['Rate'] = self.rate

        if self.scene is not None:
            result['Scene'] = self.scene

        if self.suggestion is not None:
            result['Suggestion'] = self.suggestion

        result['frames'] = []
        if self.frames is not None:
            for k1 in self.frames:
                result['frames'].append(k1.to_map() if k1 else None)

        result['hintWordsInfo'] = []
        if self.hint_words_info is not None:
            for k1 in self.hint_words_info:
                result['hintWordsInfo'].append(k1.to_map() if k1 else None)

        result['logoData'] = []
        if self.logo_data is not None:
            for k1 in self.logo_data:
                result['logoData'].append(k1.to_map() if k1 else None)

        if self.ocr_data is not None:
            result['ocrData'] = self.ocr_data

        result['programCodeData'] = []
        if self.program_code_data is not None:
            for k1 in self.program_code_data:
                result['programCodeData'].append(k1.to_map() if k1 else None)

        if self.qrcode_data is not None:
            result['qrcodeData'] = self.qrcode_data

        result['qrcodeLocations'] = []
        if self.qrcode_locations is not None:
            for k1 in self.qrcode_locations:
                result['qrcodeLocations'].append(k1.to_map() if k1 else None)

        result['sfaceData'] = []
        if self.sface_data is not None:
            for k1 in self.sface_data:
                result['sfaceData'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Label') is not None:
            self.label = m.get('Label')

        if m.get('Rate') is not None:
            self.rate = m.get('Rate')

        if m.get('Scene') is not None:
            self.scene = m.get('Scene')

        if m.get('Suggestion') is not None:
            self.suggestion = m.get('Suggestion')

        self.frames = []
        if m.get('frames') is not None:
            for k1 in m.get('frames'):
                temp_model = main_models.ImAuditResponseBodyImageResultsResultResultsFrames()
                self.frames.append(temp_model.from_map(k1))

        self.hint_words_info = []
        if m.get('hintWordsInfo') is not None:
            for k1 in m.get('hintWordsInfo'):
                temp_model = main_models.ImAuditResponseBodyImageResultsResultResultsHintWordsInfo()
                self.hint_words_info.append(temp_model.from_map(k1))

        self.logo_data = []
        if m.get('logoData') is not None:
            for k1 in m.get('logoData'):
                temp_model = main_models.ImAuditResponseBodyImageResultsResultResultsLogoData()
                self.logo_data.append(temp_model.from_map(k1))

        if m.get('ocrData') is not None:
            self.ocr_data = m.get('ocrData')

        self.program_code_data = []
        if m.get('programCodeData') is not None:
            for k1 in m.get('programCodeData'):
                temp_model = main_models.ImAuditResponseBodyImageResultsResultResultsProgramCodeData()
                self.program_code_data.append(temp_model.from_map(k1))

        if m.get('qrcodeData') is not None:
            self.qrcode_data = m.get('qrcodeData')

        self.qrcode_locations = []
        if m.get('qrcodeLocations') is not None:
            for k1 in m.get('qrcodeLocations'):
                temp_model = main_models.ImAuditResponseBodyImageResultsResultResultsQrcodeLocations()
                self.qrcode_locations.append(temp_model.from_map(k1))

        self.sface_data = []
        if m.get('sfaceData') is not None:
            for k1 in m.get('sfaceData'):
                temp_model = main_models.ImAuditResponseBodyImageResultsResultResultsSfaceData()
                self.sface_data.append(temp_model.from_map(k1))

        return self

class ImAuditResponseBodyImageResultsResultResultsSfaceData(DaraModel):
    def __init__(
        self,
        faces: List[main_models.ImAuditResponseBodyImageResultsResultResultsSfaceDataFaces] = None,
        h: float = None,
        w: float = None,
        x: float = None,
        y: float = None,
    ):
        # The recognized face information.
        self.faces = faces
        # The height of the face area. Unit: pixels.
        self.h = h
        # The width of the face area. Unit: pixels.
        self.w = w
        # The distance from the upper-left corner of the face area to the y-axis, with the upper-left corner of the image as the coordinate origin. Unit: pixels.
        self.x = x
        # The distance from the upper-left corner of the face area to the y-axis, with the upper-left corner of the image as the coordinate origin. Unit: pixels.
        self.y = y

    def validate(self):
        if self.faces:
            for v1 in self.faces:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['faces'] = []
        if self.faces is not None:
            for k1 in self.faces:
                result['faces'].append(k1.to_map() if k1 else None)

        if self.h is not None:
            result['h'] = self.h

        if self.w is not None:
            result['w'] = self.w

        if self.x is not None:
            result['x'] = self.x

        if self.y is not None:
            result['y'] = self.y

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.faces = []
        if m.get('faces') is not None:
            for k1 in m.get('faces'):
                temp_model = main_models.ImAuditResponseBodyImageResultsResultResultsSfaceDataFaces()
                self.faces.append(temp_model.from_map(k1))

        if m.get('h') is not None:
            self.h = m.get('h')

        if m.get('w') is not None:
            self.w = m.get('w')

        if m.get('x') is not None:
            self.x = m.get('x')

        if m.get('y') is not None:
            self.y = m.get('y')

        return self

class ImAuditResponseBodyImageResultsResultResultsSfaceDataFaces(DaraModel):
    def __init__(
        self,
        idid: str = None,
        name: str = None,
        re: float = None,
    ):
        # The face ID. The value is a string.
        self.idid = idid
        # The name of the similar person. The value is a string.
        self.name = name
        # The confidence score. The value is a floating-point number. Valid values: 0 to 100. A value of 0 indicates the lowest confidence, and a value of 100 indicates the highest confidence. A higher confidence score indicates a higher credibility of the person recognition result.
        self.re = re

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.idid is not None:
            result['idid'] = self.idid

        if self.name is not None:
            result['name'] = self.name

        if self.re is not None:
            result['re'] = self.re

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('idid') is not None:
            self.idid = m.get('idid')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('re') is not None:
            self.re = m.get('re')

        return self

class ImAuditResponseBodyImageResultsResultResultsQrcodeLocations(DaraModel):
    def __init__(
        self,
        h: float = None,
        qrcode: str = None,
        w: float = None,
        x: float = None,
        y: float = None,
    ):
        # The height of the QR code area. Unit: pixels.
        self.h = h
        # The recognized QR code link.
        self.qrcode = qrcode
        # The width of the QR code area. Unit: pixels.
        self.w = w
        # The distance from the upper-left corner of the QR code area to the y-axis, with the upper-left corner of the image as the coordinate origin. Unit: pixels.
        self.x = x
        # The distance from the upper-left corner of the QR code area to the x-axis, with the upper-left corner of the image as the coordinate origin. Unit: pixels.
        self.y = y

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.h is not None:
            result['h'] = self.h

        if self.qrcode is not None:
            result['qrcode'] = self.qrcode

        if self.w is not None:
            result['w'] = self.w

        if self.x is not None:
            result['x'] = self.x

        if self.y is not None:
            result['y'] = self.y

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('h') is not None:
            self.h = m.get('h')

        if m.get('qrcode') is not None:
            self.qrcode = m.get('qrcode')

        if m.get('w') is not None:
            self.w = m.get('w')

        if m.get('x') is not None:
            self.x = m.get('x')

        if m.get('y') is not None:
            self.y = m.get('y')

        return self

class ImAuditResponseBodyImageResultsResultResultsProgramCodeData(DaraModel):
    def __init__(
        self,
        h: float = None,
        w: float = None,
        x: float = None,
        y: float = None,
    ):
        # The height of the mini program code area. Unit: pixels.
        self.h = h
        # The width of the mini program code area. Unit: pixels.
        self.w = w
        # The distance from the upper-left corner of the mini program code area to the y-axis, with the upper-left corner of the image as the coordinate origin. Unit: pixels.
        self.x = x
        # The distance from the upper-left corner of the mini program code area to the x-axis, with the upper-left corner of the image as the coordinate origin. Unit: pixels.
        self.y = y

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.h is not None:
            result['h'] = self.h

        if self.w is not None:
            result['w'] = self.w

        if self.x is not None:
            result['x'] = self.x

        if self.y is not None:
            result['y'] = self.y

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('h') is not None:
            self.h = m.get('h')

        if m.get('w') is not None:
            self.w = m.get('w')

        if m.get('x') is not None:
            self.x = m.get('x')

        if m.get('y') is not None:
            self.y = m.get('y')

        return self

class ImAuditResponseBodyImageResultsResultResultsLogoData(DaraModel):
    def __init__(
        self,
        h: float = None,
        name: str = None,
        type: str = None,
        w: float = None,
        x: float = None,
        y: float = None,
    ):
        # The height of the logo area. Unit: pixels.
        self.h = h
        # The name of the recognized logo.
        self.name = name
        # The type of the recognized logo. Valid values: TV (TV station logo).
        self.type = type
        # The width of the logo area. Unit: pixels.
        self.w = w
        # The distance from the upper-left corner of the logo area to the y-axis, with the upper-left corner of the image as the coordinate origin. Unit: pixels.
        self.x = x
        # The distance from the upper-left corner of the logo area to the x-axis, with the upper-left corner of the image as the coordinate origin. Unit: pixels.
        self.y = y

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.h is not None:
            result['h'] = self.h

        if self.name is not None:
            result['name'] = self.name

        if self.type is not None:
            result['type'] = self.type

        if self.w is not None:
            result['w'] = self.w

        if self.x is not None:
            result['x'] = self.x

        if self.y is not None:
            result['y'] = self.y

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('h') is not None:
            self.h = m.get('h')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('type') is not None:
            self.type = m.get('type')

        if m.get('w') is not None:
            self.w = m.get('w')

        if m.get('x') is not None:
            self.x = m.get('x')

        if m.get('y') is not None:
            self.y = m.get('y')

        return self

class ImAuditResponseBodyImageResultsResultResultsHintWordsInfo(DaraModel):
    def __init__(
        self,
        context: str = None,
    ):
        # The content of the risk keyword hit by the text.
        self.context = context

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.context is not None:
            result['context'] = self.context

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('context') is not None:
            self.context = m.get('context')

        return self

class ImAuditResponseBodyImageResultsResultResultsFrames(DaraModel):
    def __init__(
        self,
        rate: float = None,
        url: str = None,
    ):
        # The confidence score. Valid values: 0 to 100. A higher confidence score indicates a higher credibility of the moderation result. Do not use this score in your business logic.
        self.rate = rate
        # The temporary access URL of the truncated image. The URL is valid for 5 minutes.
        self.url = url

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.rate is not None:
            result['rate'] = self.rate

        if self.url is not None:
            result['url'] = self.url

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('rate') is not None:
            self.rate = m.get('rate')

        if m.get('url') is not None:
            self.url = m.get('url')

        return self

