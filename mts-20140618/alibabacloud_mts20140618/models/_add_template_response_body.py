# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_mts20140618 import models as main_models
from darabonba.model import DaraModel

class AddTemplateResponseBody(DaraModel):
    def __init__(
        self,
        request_id: str = None,
        template: main_models.AddTemplateResponseBodyTemplate = None,
    ):
        # The request ID.
        self.request_id = request_id
        # The details of the transcoding template.
        self.template = template

    def validate(self):
        if self.template:
            self.template.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.template is not None:
            result['Template'] = self.template.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Template') is not None:
            temp_model = main_models.AddTemplateResponseBodyTemplate()
            self.template = temp_model.from_map(m.get('Template'))

        return self

class AddTemplateResponseBodyTemplate(DaraModel):
    def __init__(
        self,
        audio: main_models.AddTemplateResponseBodyTemplateAudio = None,
        container: main_models.AddTemplateResponseBodyTemplateContainer = None,
        id: str = None,
        mux_config: main_models.AddTemplateResponseBodyTemplateMuxConfig = None,
        name: str = None,
        state: str = None,
        trans_config: main_models.AddTemplateResponseBodyTemplateTransConfig = None,
        video: main_models.AddTemplateResponseBodyTemplateVideo = None,
    ):
        # The audio codec configuration.
        self.audio = audio
        # The container.
        self.container = container
        # The ID of the transcoding template. Save this ID for subsequent calls to other related API operations.
        self.id = id
        # The transcoding muxing configuration.
        self.mux_config = mux_config
        # The name of the template.
        self.name = name
        # The status of the template.
        # 
        # - **Normal**: The template is normal.
        # 
        # - **Deleted**: The template is deleted.
        self.state = state
        # The general transcoding configuration.
        self.trans_config = trans_config
        # The video codec configuration.
        self.video = video

    def validate(self):
        if self.audio:
            self.audio.validate()
        if self.container:
            self.container.validate()
        if self.mux_config:
            self.mux_config.validate()
        if self.trans_config:
            self.trans_config.validate()
        if self.video:
            self.video.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.audio is not None:
            result['Audio'] = self.audio.to_map()

        if self.container is not None:
            result['Container'] = self.container.to_map()

        if self.id is not None:
            result['Id'] = self.id

        if self.mux_config is not None:
            result['MuxConfig'] = self.mux_config.to_map()

        if self.name is not None:
            result['Name'] = self.name

        if self.state is not None:
            result['State'] = self.state

        if self.trans_config is not None:
            result['TransConfig'] = self.trans_config.to_map()

        if self.video is not None:
            result['Video'] = self.video.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Audio') is not None:
            temp_model = main_models.AddTemplateResponseBodyTemplateAudio()
            self.audio = temp_model.from_map(m.get('Audio'))

        if m.get('Container') is not None:
            temp_model = main_models.AddTemplateResponseBodyTemplateContainer()
            self.container = temp_model.from_map(m.get('Container'))

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('MuxConfig') is not None:
            temp_model = main_models.AddTemplateResponseBodyTemplateMuxConfig()
            self.mux_config = temp_model.from_map(m.get('MuxConfig'))

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('State') is not None:
            self.state = m.get('State')

        if m.get('TransConfig') is not None:
            temp_model = main_models.AddTemplateResponseBodyTemplateTransConfig()
            self.trans_config = temp_model.from_map(m.get('TransConfig'))

        if m.get('Video') is not None:
            temp_model = main_models.AddTemplateResponseBodyTemplateVideo()
            self.video = temp_model.from_map(m.get('Video'))

        return self

class AddTemplateResponseBodyTemplateVideo(DaraModel):
    def __init__(
        self,
        bitrate: str = None,
        bitrate_bnd: main_models.AddTemplateResponseBodyTemplateVideoBitrateBnd = None,
        bufsize: str = None,
        codec: str = None,
        crf: str = None,
        crop: str = None,
        degrain: str = None,
        fps: str = None,
        gop: str = None,
        hdr_2sdr: str = None,
        height: str = None,
        long_short_mode: str = None,
        max_fps: str = None,
        maxrate: str = None,
        narrow_band: main_models.AddTemplateResponseBodyTemplateVideoNarrowBand = None,
        pad: str = None,
        pix_fmt: str = None,
        preset: str = None,
        profile: str = None,
        qscale: str = None,
        remove: str = None,
        reso_priority: str = None,
        scan_mode: str = None,
        width: str = None,
    ):
        # The bitrate of the output file. Unit: Kbps.
        self.bitrate = bitrate
        # The video bitrate range.
        self.bitrate_bnd = bitrate_bnd
        # The buffer size.
        # 
        # - Default value: **6000**.
        # - Unit: KB.
        self.bufsize = bufsize
        # The codec format. Valid values: H.264, H.265, GIF, and WEBP. Default value: **H.264**.
        self.codec = codec
        # The constant rate factor (CRF) for bitrate and quality control. Default value: When the encoding format is H.264, the default value is **23**. When the encoding format is H.265, the default value is **26**.
        # 
        # > If Crf is set, the Bitrate Settings become invalid.
        self.crf = crf
        # The video cropping configuration. Two methods are supported:
        # 
        # - **Automatic detection and cropping of black bars**: Set the value to border.
        # - **Custom cropping**: Specify custom parameters for cropping. Parameter format: width:height:left:top. Example: 1280:800:0:140.
        self.crop = crop
        # The video quality control level.
        self.degrain = degrain
        # The frame rate. Default value: the frame rate of the input file. If the frame rate of the input file exceeds 60, the value 60 is used. Unit: FPS.
        self.fps = fps
        # The maximum time interval or maximum number of frames between keyframes. When specifying the maximum time interval, the unit must be seconds. When specifying the maximum number of frames, no unit is required. Default value: **10s**.
        self.gop = gop
        # Specifies whether to enable the HDR to SDR conversion feature. When enabled, HDR videos are converted to SDR.
        self.hdr_2sdr = hdr_2sdr
        # The video height.
        # 
        # - Unit: pixels.
        # - Default value: **the original video height**.
        self.height = height
        # Specifies whether to enable adaptive landscape and portrait mode (long and short side mode). Default value: **false**. Valid values:
        # 
        # - **true**: enables adaptive landscape and portrait mode.
        # - **false**: disables adaptive landscape and portrait mode.
        # 
        # > The width of the transcoded output corresponds to the long side of the input video (the height for portrait videos), and the height corresponds to the short side of the input video (the width for portrait videos).
        self.long_short_mode = long_short_mode
        # The maximum frame rate.
        self.max_fps = max_fps
        # The peak video bitrate. Unit: Kbps.
        self.maxrate = maxrate
        # The Narrowband HD configuration parameters.
        self.narrow_band = narrow_band
        # The video padding configuration. Parameter format: width:height:left:top.
        self.pad = pad
        # The video pixel format. Valid values include standard pixel formats such as yuv420p and yuvj420p. Default value: **yuv420p** or **the original pixel format**.
        self.pix_fmt = pix_fmt
        # The video algorithm preset. Default value: **medium**. Valid values:
        # 
        # - **veryfast**: ultra-fast
        # 
        # - **fast**: fast
        # 
        # - **medium**: medium
        # 
        # - **slow**: slow
        # 
        # - **slower**: ultra-slow
        # 
        # > This parameter is supported only by H.264.
        self.preset = preset
        # The encoding profile.
        # 
        # - **baseline**: suitable for mobile devices.
        # - **main**: suitable for standard-definition devices.
        # - **high**: suitable for high resolution devices.
        # 
        # - Default value: **high**.
        # 
        # Best Practices: If you have multiple resolutions, set the lowest resolution to baseline to ensure playback on low-end devices. Set other resolutions to main or high.
        # 
        # > This parameter is supported only by H.264.
        self.profile = profile
        # The strength of the independent denoising algorithm.
        self.qscale = qscale
        # Specifies whether to remove the video stream.
        # 
        # - **true**: removes the video stream.
        # - **false**: retains the video stream.
        # 
        # - Default value: **false**.
        self.remove = remove
        # The priority of resolution adjustment.
        self.reso_priority = reso_priority
        # The scan mode. Valid values:
        # 
        # - **interlaced**: interlaced scanning
        # 
        # - **progressive**: progressive scanning
        self.scan_mode = scan_mode
        # The video width.
        # 
        # - Default value: **the original video width**.
        # - Unit: pixels.
        self.width = width

    def validate(self):
        if self.bitrate_bnd:
            self.bitrate_bnd.validate()
        if self.narrow_band:
            self.narrow_band.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.bitrate is not None:
            result['Bitrate'] = self.bitrate

        if self.bitrate_bnd is not None:
            result['BitrateBnd'] = self.bitrate_bnd.to_map()

        if self.bufsize is not None:
            result['Bufsize'] = self.bufsize

        if self.codec is not None:
            result['Codec'] = self.codec

        if self.crf is not None:
            result['Crf'] = self.crf

        if self.crop is not None:
            result['Crop'] = self.crop

        if self.degrain is not None:
            result['Degrain'] = self.degrain

        if self.fps is not None:
            result['Fps'] = self.fps

        if self.gop is not None:
            result['Gop'] = self.gop

        if self.hdr_2sdr is not None:
            result['Hdr2sdr'] = self.hdr_2sdr

        if self.height is not None:
            result['Height'] = self.height

        if self.long_short_mode is not None:
            result['LongShortMode'] = self.long_short_mode

        if self.max_fps is not None:
            result['MaxFps'] = self.max_fps

        if self.maxrate is not None:
            result['Maxrate'] = self.maxrate

        if self.narrow_band is not None:
            result['NarrowBand'] = self.narrow_band.to_map()

        if self.pad is not None:
            result['Pad'] = self.pad

        if self.pix_fmt is not None:
            result['PixFmt'] = self.pix_fmt

        if self.preset is not None:
            result['Preset'] = self.preset

        if self.profile is not None:
            result['Profile'] = self.profile

        if self.qscale is not None:
            result['Qscale'] = self.qscale

        if self.remove is not None:
            result['Remove'] = self.remove

        if self.reso_priority is not None:
            result['ResoPriority'] = self.reso_priority

        if self.scan_mode is not None:
            result['ScanMode'] = self.scan_mode

        if self.width is not None:
            result['Width'] = self.width

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Bitrate') is not None:
            self.bitrate = m.get('Bitrate')

        if m.get('BitrateBnd') is not None:
            temp_model = main_models.AddTemplateResponseBodyTemplateVideoBitrateBnd()
            self.bitrate_bnd = temp_model.from_map(m.get('BitrateBnd'))

        if m.get('Bufsize') is not None:
            self.bufsize = m.get('Bufsize')

        if m.get('Codec') is not None:
            self.codec = m.get('Codec')

        if m.get('Crf') is not None:
            self.crf = m.get('Crf')

        if m.get('Crop') is not None:
            self.crop = m.get('Crop')

        if m.get('Degrain') is not None:
            self.degrain = m.get('Degrain')

        if m.get('Fps') is not None:
            self.fps = m.get('Fps')

        if m.get('Gop') is not None:
            self.gop = m.get('Gop')

        if m.get('Hdr2sdr') is not None:
            self.hdr_2sdr = m.get('Hdr2sdr')

        if m.get('Height') is not None:
            self.height = m.get('Height')

        if m.get('LongShortMode') is not None:
            self.long_short_mode = m.get('LongShortMode')

        if m.get('MaxFps') is not None:
            self.max_fps = m.get('MaxFps')

        if m.get('Maxrate') is not None:
            self.maxrate = m.get('Maxrate')

        if m.get('NarrowBand') is not None:
            temp_model = main_models.AddTemplateResponseBodyTemplateVideoNarrowBand()
            self.narrow_band = temp_model.from_map(m.get('NarrowBand'))

        if m.get('Pad') is not None:
            self.pad = m.get('Pad')

        if m.get('PixFmt') is not None:
            self.pix_fmt = m.get('PixFmt')

        if m.get('Preset') is not None:
            self.preset = m.get('Preset')

        if m.get('Profile') is not None:
            self.profile = m.get('Profile')

        if m.get('Qscale') is not None:
            self.qscale = m.get('Qscale')

        if m.get('Remove') is not None:
            self.remove = m.get('Remove')

        if m.get('ResoPriority') is not None:
            self.reso_priority = m.get('ResoPriority')

        if m.get('ScanMode') is not None:
            self.scan_mode = m.get('ScanMode')

        if m.get('Width') is not None:
            self.width = m.get('Width')

        return self

class AddTemplateResponseBodyTemplateVideoNarrowBand(DaraModel):
    def __init__(
        self,
        abrmax: float = None,
        max_abr_ratio: float = None,
        version: str = None,
    ):
        # The upper limit of the dynamic bitrate. After this parameter is set, the average bitrate falls within the range of (0, 1000000].
        self.abrmax = abrmax
        # The maximum multiplier for the upper bitrate limit. After this parameter is set, abrmax does not exceed x times the bitrate of the source video. Valid values: (0, 1.0].
        self.max_abr_ratio = max_abr_ratio
        # The Narrowband HD version. Valid value: 1.0.
        self.version = version

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.abrmax is not None:
            result['Abrmax'] = self.abrmax

        if self.max_abr_ratio is not None:
            result['MaxAbrRatio'] = self.max_abr_ratio

        if self.version is not None:
            result['Version'] = self.version

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Abrmax') is not None:
            self.abrmax = m.get('Abrmax')

        if m.get('MaxAbrRatio') is not None:
            self.max_abr_ratio = m.get('MaxAbrRatio')

        if m.get('Version') is not None:
            self.version = m.get('Version')

        return self

class AddTemplateResponseBodyTemplateVideoBitrateBnd(DaraModel):
    def __init__(
        self,
        max: str = None,
        min: str = None,
    ):
        # The maximum bitrate.
        self.max = max
        # The minimum bitrate.
        self.min = min

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.max is not None:
            result['Max'] = self.max

        if self.min is not None:
            result['Min'] = self.min

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Max') is not None:
            self.max = m.get('Max')

        if m.get('Min') is not None:
            self.min = m.get('Min')

        return self

class AddTemplateResponseBodyTemplateTransConfig(DaraModel):
    def __init__(
        self,
        adj_dar_method: str = None,
        is_check_audio_bitrate: str = None,
        is_check_audio_bitrate_fail: str = None,
        is_check_reso: str = None,
        is_check_reso_fail: str = None,
        is_check_video_bitrate: str = None,
        is_check_video_bitrate_fail: str = None,
        trans_mode: str = None,
    ):
        # The resolution adjustment method. Default value: **none**. Valid values:
        # 
        # - **rescale**: stretches the video to fit the resolution.
        # 
        # - **crop**: crops the video in batches.
        # 
        # - **none**: makes no changes.
        self.adj_dar_method = adj_dar_method
        # Specifies whether to check the audio bitrate. If the output audio bitrate is greater than the source audio bitrate, the output audio bitrate is considered equal to the source audio bitrate, and the specified audio bitrate parameter does not take effect. The priority of this parameter is lower than that of IsCheckAudioBitrateFail.
        # - **true**: checks the audio bitrate.
        # - **false**: does not check the audio bitrate.
        # - Default value:
        #     - false if the parameter is empty and the codec is different from that of the input source.
        #     - true if the parameter is empty and the codec is the same as that of the input source.
        self.is_check_audio_bitrate = is_check_audio_bitrate
        # Specifies whether to check the audio bitrate. If the output audio bitrate is greater than the source audio bitrate, the priority of this parameter is higher than that of **IsCheckAudioBitrate**.
        # 
        # - **true**: skips transcoding.
        # - **false**: does not check the audio bitrate.
        # 
        # - Default value: **false**.
        self.is_check_audio_bitrate_fail = is_check_audio_bitrate_fail
        # Specifies whether to check the resolution. If the output resolution is greater than the input resolution in width or height, the output resolution is set to the input resolution.
        # 
        # - **true**: checks the resolution.
        # - **false**: does not check the resolution.
        # - Default value: **false**.
        self.is_check_reso = is_check_reso
        # Specifies whether to check the resolution. If the output resolution is greater than the input resolution in width or height, a transcoding failure is returned.
        # 
        # - **true**: checks the resolution.
        # - **false**: does not check the resolution.
        # 
        # - Default value: **false**.
        self.is_check_reso_fail = is_check_reso_fail
        # Specifies whether to check the video bitrate. If the output video bitrate is greater than the input video bitrate, the output video bitrate is set to the input video bitrate.
        # 
        # - **true**: checks the video bitrate.
        # - **false**: does not check the video bitrate.
        # 
        # - Default value: **false**.
        self.is_check_video_bitrate = is_check_video_bitrate
        # Specifies whether to check the video bitrate. If the output video bitrate is greater than the source video bitrate, the priority of this parameter is higher than that of IsCheckVideoBitrate.
        # 
        # - **true**: skips transcoding.
        # - **false**: does not check the video bitrate.
        # 
        # - Default value: **false**.
        self.is_check_video_bitrate_fail = is_check_video_bitrate_fail
        # The transcoding mode. Valid values:
        # 
        # - **onepass**
        # 
        # - **twopass**
        # 
        # - **CBR**
        # 
        # - Default value: **onepass**
        self.trans_mode = trans_mode

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.adj_dar_method is not None:
            result['AdjDarMethod'] = self.adj_dar_method

        if self.is_check_audio_bitrate is not None:
            result['IsCheckAudioBitrate'] = self.is_check_audio_bitrate

        if self.is_check_audio_bitrate_fail is not None:
            result['IsCheckAudioBitrateFail'] = self.is_check_audio_bitrate_fail

        if self.is_check_reso is not None:
            result['IsCheckReso'] = self.is_check_reso

        if self.is_check_reso_fail is not None:
            result['IsCheckResoFail'] = self.is_check_reso_fail

        if self.is_check_video_bitrate is not None:
            result['IsCheckVideoBitrate'] = self.is_check_video_bitrate

        if self.is_check_video_bitrate_fail is not None:
            result['IsCheckVideoBitrateFail'] = self.is_check_video_bitrate_fail

        if self.trans_mode is not None:
            result['TransMode'] = self.trans_mode

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AdjDarMethod') is not None:
            self.adj_dar_method = m.get('AdjDarMethod')

        if m.get('IsCheckAudioBitrate') is not None:
            self.is_check_audio_bitrate = m.get('IsCheckAudioBitrate')

        if m.get('IsCheckAudioBitrateFail') is not None:
            self.is_check_audio_bitrate_fail = m.get('IsCheckAudioBitrateFail')

        if m.get('IsCheckReso') is not None:
            self.is_check_reso = m.get('IsCheckReso')

        if m.get('IsCheckResoFail') is not None:
            self.is_check_reso_fail = m.get('IsCheckResoFail')

        if m.get('IsCheckVideoBitrate') is not None:
            self.is_check_video_bitrate = m.get('IsCheckVideoBitrate')

        if m.get('IsCheckVideoBitrateFail') is not None:
            self.is_check_video_bitrate_fail = m.get('IsCheckVideoBitrateFail')

        if m.get('TransMode') is not None:
            self.trans_mode = m.get('TransMode')

        return self

class AddTemplateResponseBodyTemplateMuxConfig(DaraModel):
    def __init__(
        self,
        gif: main_models.AddTemplateResponseBodyTemplateMuxConfigGif = None,
        segment: main_models.AddTemplateResponseBodyTemplateMuxConfigSegment = None,
        webp: main_models.AddTemplateResponseBodyTemplateMuxConfigWebp = None,
    ):
        # The muxing configuration for GIF.
        self.gif = gif
        # The segment configuration.
        self.segment = segment
        # The muxing configuration for WebP.
        self.webp = webp

    def validate(self):
        if self.gif:
            self.gif.validate()
        if self.segment:
            self.segment.validate()
        if self.webp:
            self.webp.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.gif is not None:
            result['Gif'] = self.gif.to_map()

        if self.segment is not None:
            result['Segment'] = self.segment.to_map()

        if self.webp is not None:
            result['Webp'] = self.webp.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Gif') is not None:
            temp_model = main_models.AddTemplateResponseBodyTemplateMuxConfigGif()
            self.gif = temp_model.from_map(m.get('Gif'))

        if m.get('Segment') is not None:
            temp_model = main_models.AddTemplateResponseBodyTemplateMuxConfigSegment()
            self.segment = temp_model.from_map(m.get('Segment'))

        if m.get('Webp') is not None:
            temp_model = main_models.AddTemplateResponseBodyTemplateMuxConfigWebp()
            self.webp = temp_model.from_map(m.get('Webp'))

        return self

class AddTemplateResponseBodyTemplateMuxConfigWebp(DaraModel):
    def __init__(
        self,
        loop: str = None,
    ):
        # The number of loops.
        self.loop = loop

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.loop is not None:
            result['Loop'] = self.loop

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Loop') is not None:
            self.loop = m.get('Loop')

        return self

class AddTemplateResponseBodyTemplateMuxConfigSegment(DaraModel):
    def __init__(
        self,
        duration: str = None,
    ):
        # The segment duration. Unit: seconds.
        self.duration = duration

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.duration is not None:
            result['Duration'] = self.duration

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Duration') is not None:
            self.duration = m.get('Duration')

        return self

class AddTemplateResponseBodyTemplateMuxConfigGif(DaraModel):
    def __init__(
        self,
        dither_mode: str = None,
        final_delay: str = None,
        is_custom_palette: str = None,
        loop: str = None,
    ):
        # The color dithering method for the palette. Valid values: sierra and bayer.
        self.dither_mode = dither_mode
        # The pause duration of the last frame. Unit: centiseconds.
        self.final_delay = final_delay
        # Specifies whether to use a custom palette.
        self.is_custom_palette = is_custom_palette
        # The number of loops.
        self.loop = loop

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.dither_mode is not None:
            result['DitherMode'] = self.dither_mode

        if self.final_delay is not None:
            result['FinalDelay'] = self.final_delay

        if self.is_custom_palette is not None:
            result['IsCustomPalette'] = self.is_custom_palette

        if self.loop is not None:
            result['Loop'] = self.loop

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DitherMode') is not None:
            self.dither_mode = m.get('DitherMode')

        if m.get('FinalDelay') is not None:
            self.final_delay = m.get('FinalDelay')

        if m.get('IsCustomPalette') is not None:
            self.is_custom_palette = m.get('IsCustomPalette')

        if m.get('Loop') is not None:
            self.loop = m.get('Loop')

        return self

class AddTemplateResponseBodyTemplateContainer(DaraModel):
    def __init__(
        self,
        format: str = None,
    ):
        # The container format.
        self.format = format

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.format is not None:
            result['Format'] = self.format

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Format') is not None:
            self.format = m.get('Format')

        return self

class AddTemplateResponseBodyTemplateAudio(DaraModel):
    def __init__(
        self,
        bitrate: str = None,
        channels: str = None,
        codec: str = None,
        profile: str = None,
        qscale: str = None,
        remove: str = None,
        samplerate: str = None,
        volume: main_models.AddTemplateResponseBodyTemplateAudioVolume = None,
    ):
        # The audio bitrate of the output file.
        # 
        # - Unit: Kbps.
        # - Default value: **128**.
        self.bitrate = bitrate
        # The number of audio channels. Default value: **2**.
        self.channels = channels
        # The audio codec format. Default value: **aac**. Valid values:
        # 
        # - **aac**
        # 
        # - **mp3**
        # 
        # - **vorbis**
        # 
        # - **flac**
        self.codec = codec
        # The audio encoding profile. When **Codec** is set to **aac**, valid values are:
        # 
        # - **aac_low**
        # 
        # - **aac_he**
        # 
        # - **aac_he_v2**
        # 
        # - **aac_ld**
        # 
        # - **aac_eld**
        self.profile = profile
        # The strength of the independent denoising algorithm.
        self.qscale = qscale
        # Specifies whether to remove the audio stream.
        # 
        # - **true**: removes the audio stream.
        # - **false**: retains the audio stream.
        # 
        # - Default value: **false**.
        self.remove = remove
        # The sampling rate.
        # 
        # - Unit: Hz.
        # - Default value: **44100**.
        self.samplerate = samplerate
        # The volume details.
        self.volume = volume

    def validate(self):
        if self.volume:
            self.volume.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.bitrate is not None:
            result['Bitrate'] = self.bitrate

        if self.channels is not None:
            result['Channels'] = self.channels

        if self.codec is not None:
            result['Codec'] = self.codec

        if self.profile is not None:
            result['Profile'] = self.profile

        if self.qscale is not None:
            result['Qscale'] = self.qscale

        if self.remove is not None:
            result['Remove'] = self.remove

        if self.samplerate is not None:
            result['Samplerate'] = self.samplerate

        if self.volume is not None:
            result['Volume'] = self.volume.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Bitrate') is not None:
            self.bitrate = m.get('Bitrate')

        if m.get('Channels') is not None:
            self.channels = m.get('Channels')

        if m.get('Codec') is not None:
            self.codec = m.get('Codec')

        if m.get('Profile') is not None:
            self.profile = m.get('Profile')

        if m.get('Qscale') is not None:
            self.qscale = m.get('Qscale')

        if m.get('Remove') is not None:
            self.remove = m.get('Remove')

        if m.get('Samplerate') is not None:
            self.samplerate = m.get('Samplerate')

        if m.get('Volume') is not None:
            temp_model = main_models.AddTemplateResponseBodyTemplateAudioVolume()
            self.volume = temp_model.from_map(m.get('Volume'))

        return self

class AddTemplateResponseBodyTemplateAudioVolume(DaraModel):
    def __init__(
        self,
        integrated_loudness_target: str = None,
        level: str = None,
        loudness_range_target: str = None,
        method: str = None,
        peak_level: str = None,
        true_peak: str = None,
    ):
        # The target volume. This parameter takes effect only when Method is set to dynamic. Unit: dB. Valid values: [-70, -5]. Default value: -6.
        self.integrated_loudness_target = integrated_loudness_target
        # The volume adjustment level.
        # 
        # - Default value: **-20**.
        # 
        # - Unit: dB.
        self.level = level
        # The fluctuation range relative to the target volume. This parameter takes effect only when Method is set to dynamic. Unit: dB. Valid values: [1, 20]. Default value: 8.
        self.loudness_range_target = loudness_range_target
        # The volume adjustment method. Valid values:
        # 
        # - **auto**: automatic adjustment
        # - **dynamic**: dynamic adjustment
        # - **linear**: linear adjustment
        self.method = method
        # The volume adjustment coefficient. This parameter takes effect only when Method is set to adaptive. Valid values: [0, 1]. Default value: 0.9.
        self.peak_level = peak_level
        # The Peak Volume. This parameter takes effect only when Method is set to dynamic. Unit: dB. Valid values: [-9, 0]. Default value: -1.
        self.true_peak = true_peak

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.integrated_loudness_target is not None:
            result['IntegratedLoudnessTarget'] = self.integrated_loudness_target

        if self.level is not None:
            result['Level'] = self.level

        if self.loudness_range_target is not None:
            result['LoudnessRangeTarget'] = self.loudness_range_target

        if self.method is not None:
            result['Method'] = self.method

        if self.peak_level is not None:
            result['PeakLevel'] = self.peak_level

        if self.true_peak is not None:
            result['TruePeak'] = self.true_peak

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('IntegratedLoudnessTarget') is not None:
            self.integrated_loudness_target = m.get('IntegratedLoudnessTarget')

        if m.get('Level') is not None:
            self.level = m.get('Level')

        if m.get('LoudnessRangeTarget') is not None:
            self.loudness_range_target = m.get('LoudnessRangeTarget')

        if m.get('Method') is not None:
            self.method = m.get('Method')

        if m.get('PeakLevel') is not None:
            self.peak_level = m.get('PeakLevel')

        if m.get('TruePeak') is not None:
            self.true_peak = m.get('TruePeak')

        return self

