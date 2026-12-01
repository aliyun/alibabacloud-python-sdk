# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_ice20201109 import models as main_models
from darabonba.model import DaraModel

class LivePackagingConfig(DaraModel):
    def __init__(
        self,
        drm_config: main_models.LivePackagingConfigDrmConfig = None,
        live_manifest_configs: List[main_models.LiveManifestConfig] = None,
        part_duration_ms: int = None,
        segment_duration: int = None,
        use_audio_rendition_groups: bool = None,
    ):
        # The DRM encryption provider configuration. If encryption is not used, leave all fields empty.
        self.drm_config = drm_config
        # The live streaming manifest configuration. Up to one configuration is supported.
        self.live_manifest_configs = live_manifest_configs
        # The duration of an LL-HLS part or an LL-DASH chunk in milliseconds. The value must be no less than 200 and no greater than the segment duration in milliseconds.
        self.part_duration_ms = part_duration_ms
        # The duration of each segment in seconds. Default value: the segment duration of the channel. The actual segment duration is the nearest multiple of the source segment duration that is greater than or equal to the configured value. Valid values: 1 to 30.
        self.segment_duration = segment_duration
        # Specifies whether to separate audio tracks for TS segments.
        self.use_audio_rendition_groups = use_audio_rendition_groups

    def validate(self):
        if self.drm_config:
            self.drm_config.validate()
        if self.live_manifest_configs:
            for v1 in self.live_manifest_configs:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.drm_config is not None:
            result['DrmConfig'] = self.drm_config.to_map()

        result['LiveManifestConfigs'] = []
        if self.live_manifest_configs is not None:
            for k1 in self.live_manifest_configs:
                result['LiveManifestConfigs'].append(k1.to_map() if k1 else None)

        if self.part_duration_ms is not None:
            result['PartDurationMs'] = self.part_duration_ms

        if self.segment_duration is not None:
            result['SegmentDuration'] = self.segment_duration

        if self.use_audio_rendition_groups is not None:
            result['UseAudioRenditionGroups'] = self.use_audio_rendition_groups

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DrmConfig') is not None:
            temp_model = main_models.LivePackagingConfigDrmConfig()
            self.drm_config = temp_model.from_map(m.get('DrmConfig'))

        self.live_manifest_configs = []
        if m.get('LiveManifestConfigs') is not None:
            for k1 in m.get('LiveManifestConfigs'):
                temp_model = main_models.LiveManifestConfig()
                self.live_manifest_configs.append(temp_model.from_map(k1))

        if m.get('PartDurationMs') is not None:
            self.part_duration_ms = m.get('PartDurationMs')

        if m.get('SegmentDuration') is not None:
            self.segment_duration = m.get('SegmentDuration')

        if m.get('UseAudioRenditionGroups') is not None:
            self.use_audio_rendition_groups = m.get('UseAudioRenditionGroups')

        return self

class LivePackagingConfigDrmConfig(DaraModel):
    def __init__(
        self,
        content_id: str = None,
        encryption_method: str = None,
        iv: str = None,
        rotate_period: int = None,
        system_ids: List[str] = None,
        url: str = None,
    ):
        # The content ID in the DRM system. Format: [A-Za-z0-9_-]+. Maximum length: 256 characters. You must ensure the uniqueness of the content ID. Otherwise, DRM playback may fail.
        self.content_id = content_id
        # The encryption algorithm. Valid values:
        # - SAMPLE_AES
        # 
        # Default value: empty, which indicates no encryption.
        self.encryption_method = encryption_method
        # The optional 128-bit (16-byte) hexadecimal value represented by a 32-character string, used with the key for encrypted data blocks. If you do not specify this value, MediaPackage creates a constant initialization vector (IV). Default value: empty. If specified, the value is passed through to the provider as a constant initialization vector.
        self.iv = iv
        # The DRM key rotation interval in seconds. Default value: 0, which indicates that keys are not rotated.
        self.rotate_period = rotate_period
        # The DRM system IDs, which are determined by the protocol type used.
        # - DASH: supports Google Widevine and Microsoft PlayReady
        # - HLS: not supported
        # - HLS_CMAF: supports Apple FairPlay, Google Widevine, and Microsoft PlayReady
        # 
        # The following three DRM systems are supported, with their corresponding system IDs:
        # - Apple FairPlay:
        # 94ce86fb-07ff-4f43-adb8-93d2fa968ca2
        # - Google Widevine:
        # edef8ba9-79d6-4ace-a3c8-27dcd51d21ed
        # - Microsoft PlayReady:
        # 9a04f079-9840-4286-ab92-e65be0885f95.
        self.system_ids = system_ids
        # The URL of the DRM key provider.
        self.url = url

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.content_id is not None:
            result['ContentId'] = self.content_id

        if self.encryption_method is not None:
            result['EncryptionMethod'] = self.encryption_method

        if self.iv is not None:
            result['IV'] = self.iv

        if self.rotate_period is not None:
            result['RotatePeriod'] = self.rotate_period

        if self.system_ids is not None:
            result['SystemIds'] = self.system_ids

        if self.url is not None:
            result['Url'] = self.url

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ContentId') is not None:
            self.content_id = m.get('ContentId')

        if m.get('EncryptionMethod') is not None:
            self.encryption_method = m.get('EncryptionMethod')

        if m.get('IV') is not None:
            self.iv = m.get('IV')

        if m.get('RotatePeriod') is not None:
            self.rotate_period = m.get('RotatePeriod')

        if m.get('SystemIds') is not None:
            self.system_ids = m.get('SystemIds')

        if m.get('Url') is not None:
            self.url = m.get('Url')

        return self

