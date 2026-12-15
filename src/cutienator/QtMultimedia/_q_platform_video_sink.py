"""
QPlatformVideoSink binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-15, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QPlatformVideoSink in
#  'QtMultimedia/private/qplatformvideosink_p.h', a header ClassGenerator
#  writes no class file for.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import WAIT
from ..QtCore import Qt, QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QRect, QSize
  from ..QtGui import QRhi
  from . import QVideoFrame, QVideoSink
else:
  #  The cute classes the signatures below name, each brought in by the
  #  program that uses it; see 'WAIT'.
  QRect = WAIT['QRect']
  QRhi = WAIT['QRhi']
  QSize = WAIT['QSize']
  QVideoFrame = WAIT['QVideoFrame']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QPlatformVideoSink(QObject):
  """
  The cute side of Qt's QPlatformVideoSink: what Qt has behind a QVideoSink,
  made by the plugin of Qt that plays video on the system. It holds the
  frame, the size and the subtitle the QVideoSink gives, and
  'QVideoSink.platformVideoSink()' gives it. It tells what the QVideoSink
  has no signal for, that the rendering layer changed, and takes a size
  before the first frame is there:

    platform = sink.platformVideoSink()
    platform.rhiChanged.connect(self.makeTextures)
    platform.setNativeSize(QSize(1920, 1080))

  It is built on the cute 'QObject', as Qt's QPlatformVideoSink is built on
  Qt's QObject, and has everything that class has.

  An eldritch class: a program cannot make one, and Qt hands them out, by
  its public 'QVideoSink.platformVideoSink()'.

  What exists
  -----------

  Every function Qt's QPlatformVideoSink offers a program, 17 names in all:
  'videoSink', 'nativeSize', 'currentVideoFrame', 'subtitleText',
  'setNativeSize', 'setVideoFrame', 'setSubtitleText', 'setRhi', 'setWinId',
  'setDisplayRect', 'setFullScreen', 'setAspectRatioMode', 'setBrightness',
  'setContrast', 'setHue', 'setSaturation' and the signal 'rhiChanged'.

  What is left out, and why
  -------------------------

  - 'onVideoFrameChanged': protected in Qt. The plugin writes it, and Qt
    calls it with each new frame. 'QVideoSink.videoFrameChanged' is the
    signal a program connects to.

  What to expect
  --------------

  - A frame, a size or a subtitle set here is the one of the QVideoSink, and
    the QVideoSink sends its signal for it.
  - 'setWinId', 'setDisplayRect', 'setFullScreen', 'setAspectRatioMode',
    'setBrightness', 'setContrast', 'setHue' and 'setSaturation' do nothing
    with the plugin Qt plays video with by default, which is made on FFmpeg:
    they are for a plugin that draws into a window itself, as the one of Qt
    named 'windows' does.
  - Qt removes it together with its QVideoSink. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++. A program does not remove it: 'deleteLater'
    raises 'RuntimeError'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPlatformVideoSink'
  #  The signals Qt declares in QPlatformVideoSink, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = ('rhiChanged',)

  #  A program may use a QPlatformVideoSink and may not make one: Qt's
  #  plugin for video alone makes them. So calling the class raises
  #  'EldritchError'; see 'MetaCute.isEldritch'.
  __eldritch_class__ = True

  #  Qt goes on using the C++ object and removes it itself: 'deleteLater'
  #  is refused. See 'CuteMixin.__removed_with__'.
  __removed_with__ = 'its QVideoSink'

  #  Fallback Variables

  #  Private Variables
  #  The cute QRhi the C++ object reads; see 'setRhi'.
  __kept_rhi__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def videoSink(self) -> QVideoSink:
    """
    Calls Qt's 'QVideoSink *QPlatformVideoSink::videoSink()': the QVideoSink
    this stands behind, which is its 'parent()' as well.

    Returns
    -------

    QVideoSink
      The cute object standing for what Qt gave back.
    """
    #  QVideoSink *QPlatformVideoSink::videoSink()
    address = self.uglySide.call(
        'ritual_cute_platform_video_sink_video_sink')
    from . import QVideoSink
    return QVideoSink._cuteAt(address)

  def nativeSize(self) -> QSize:
    """
    Calls Qt's 'QSize QPlatformVideoSink::nativeSize() const': how large the
    video is, in pixels, as 'QVideoSink.videoSize' gives it.

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it. Not
      valid, with -1 by -1, where there was no frame and no
      'setNativeSize'.
    """
    #  QSize QPlatformVideoSink::nativeSize() const
    address = self.uglySide.call(
        'ritual_cute_platform_video_sink_native_size')
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  def currentVideoFrame(self) -> QVideoFrame:
    """
    Calls Qt's 'QVideoFrame QPlatformVideoSink::currentVideoFrame() const':
    the last frame set, as 'QVideoSink.videoFrame' gives it.

    Returns
    -------

    QVideoFrame
      A new cute QVideoFrame around the copy Qt gave back. Python owns it.
      Not valid where there was no frame.
    """
    #  QVideoFrame QPlatformVideoSink::currentVideoFrame() const
    address = self.uglySide.call(
        'ritual_cute_platform_video_sink_current_video_frame')
    from . import QVideoFrame
    return QVideoFrame._cuteOwning(address)

  def subtitleText(self) -> str:
    """
    Calls Qt's 'QString QPlatformVideoSink::subtitleText() const': the
    subtitle that is to be shown now, as 'QVideoSink.subtitleText' gives it.
    """
    #  QString QPlatformVideoSink::subtitleText() const
    return self.uglySide.call(
        'ritual_cute_platform_video_sink_subtitle_text')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QSize)
  def setNativeSize(self, size: QSize) -> None:
    """
    Calls Qt's 'void QPlatformVideoSink::setNativeSize(QSize s)': has the
    QVideoSink say that its video is this large. Where that is new it sends
    'videoSizeChanged'. The next frame sets its own size.

    Parameters
    ----------

    size : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.
      In pixels.
    """
    #  void QPlatformVideoSink::setNativeSize(QSize s)
    self.uglySide.call(
        'ritual_cute_platform_video_sink_set_native_size',
        self._valueOf(size),
    )

  @overload(QVideoFrame)
  def setVideoFrame(self, frame: QVideoFrame) -> None:
    """
    Calls Qt's 'void QPlatformVideoSink::setVideoFrame(const QVideoFrame
    &frame)', as 'QVideoSink.setVideoFrame' does. The QVideoSink sends
    'videoFrameChanged', after 'videoSizeChanged' where the size is a new
    one. The frame that is there already sends nothing.

    Parameters
    ----------

    frame : QVideoFrame
      Passed on as a value: Qt reads the C++ QVideoFrame, which stays
      Python's own. Qt gives it the subtitle of the sink.
    """
    #  void QPlatformVideoSink::setVideoFrame(const QVideoFrame &frame)
    self.uglySide.call(
        'ritual_cute_platform_video_sink_set_video_frame',
        self._valueOf(frame),
    )

  @overload(str)
  def setSubtitleText(self, subtitleText: str) -> None:
    """
    Calls Qt's 'void QPlatformVideoSink::setSubtitleText(const QString
    &subtitleText)', as 'QVideoSink.setSubtitleText' does. Where the text is
    new the QVideoSink sends 'subtitleTextChanged'.

    Parameters
    ----------

    subtitleText : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QPlatformVideoSink::setSubtitleText(const QString
    #      &subtitleText)
    self.uglySide.call(
        'ritual_cute_platform_video_sink_set_subtitle_text', subtitleText)

  @overload(QRhi)
  @overload(NoneType)
  def setRhi(self, rhi: Optional[QRhi]) -> None:
    """
    Calls Qt's 'void QPlatformVideoSink::setRhi(QRhi *rhi)': the rendering
    layer the textures of the video frames are made with. Where it is new,
    'rhiChanged' is sent. 'QVideoSink.setRhi' is what a program calls: it
    calls this as well. Set here alone, 'QVideoSink.rhi' goes on giving the
    one it had.

    Parameters
    ----------

    rhi : Optional[QRhi]
      Passed on as the address of its C++ object. None is passed on as no
      object. Qt reads it at each frame: the QRhi lives until another one or
      None is set here, or until the QVideoSink is gone.
    """
    #  void QPlatformVideoSink::setRhi(QRhi *rhi)
    self.uglySide.call(
        'ritual_cute_platform_video_sink_set_rhi', self._lentAddressOf(rhi))
    self.__kept_rhi__ = rhi
    #  Qt made the C++ object, so the program need not hold the cute one.
    self.uglySide.keepCuteSide()

  @overload(int)
  def setWinId(self, id: int) -> None:
    """
    Calls Qt's 'void QPlatformVideoSink::setWinId(WId)': the window of the
    system a plugin draws the video into. Does nothing by default, see
    above.

    Parameters
    ----------

    id : int
      Passed on as it is, from 0 to 2 ** 64 - 1, as 'QWindow.winId' gives
      it.
    """
    #  void QPlatformVideoSink::setWinId(WId)
    self.uglySide.call('ritual_cute_platform_video_sink_set_win_id', id)

  @overload(QRect)
  def setDisplayRect(self, rect: QRect) -> None:
    """
    Calls Qt's 'void QPlatformVideoSink::setDisplayRect(const QRect &)':
    where in that window the video is drawn. Does nothing by default, see
    above.

    Parameters
    ----------

    rect : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.
    """
    #  void QPlatformVideoSink::setDisplayRect(const QRect &)
    self.uglySide.call(
        'ritual_cute_platform_video_sink_set_display_rect',
        self._valueOf(rect),
    )

  @overload(bool)
  def setFullScreen(self, fullScreen: bool) -> None:
    """
    Calls Qt's 'void QPlatformVideoSink::setFullScreen(bool)': whether that
    window fills the screen. Does nothing by default, see above.

    Parameters
    ----------

    fullScreen : bool
      Passed on as it is.
    """
    #  void QPlatformVideoSink::setFullScreen(bool)
    self.uglySide.call(
        'ritual_cute_platform_video_sink_set_full_screen', fullScreen)

  @overload(Qt.AspectRatioMode)
  def setAspectRatioMode(self, mode: Qt.AspectRatioMode) -> None:
    """
    Calls Qt's 'void
    QPlatformVideoSink::setAspectRatioMode(Qt::AspectRatioMode)': how the
    video is fitted into its place. Does nothing by default, see above.

    Parameters
    ----------

    mode : Qt.AspectRatioMode
      Passed on as its number.
    """
    #  void QPlatformVideoSink::setAspectRatioMode(Qt::AspectRatioMode)
    self.uglySide.call(
        'ritual_cute_platform_video_sink_set_aspect_ratio_mode', mode.value)

  @overload(float)
  def setBrightness(self, brightness: float) -> None:
    """
    Calls Qt's 'void QPlatformVideoSink::setBrightness(float brightness)'.
    Does nothing by default, see above.

    Parameters
    ----------

    brightness : float
      Passed on as it is. Qt's plugin 'windows' reads -1 to 1, with 0 for
      the video as it is.
    """
    #  void QPlatformVideoSink::setBrightness(float brightness)
    self.uglySide.call(
        'ritual_cute_platform_video_sink_set_brightness', brightness)

  @overload(float)
  def setContrast(self, contrast: float) -> None:
    """
    Calls Qt's 'void QPlatformVideoSink::setContrast(float contrast)'. Does
    nothing by default, see above.

    Parameters
    ----------

    contrast : float
      Passed on as it is; see 'setBrightness'.
    """
    #  void QPlatformVideoSink::setContrast(float contrast)
    self.uglySide.call(
        'ritual_cute_platform_video_sink_set_contrast', contrast)

  @overload(float)
  def setHue(self, hue: float) -> None:
    """
    Calls Qt's 'void QPlatformVideoSink::setHue(float hue)'. Does nothing by
    default, see above.

    Parameters
    ----------

    hue : float
      Passed on as it is; see 'setBrightness'.
    """
    #  void QPlatformVideoSink::setHue(float hue)
    self.uglySide.call('ritual_cute_platform_video_sink_set_hue', hue)

  @overload(float)
  def setSaturation(self, saturation: float) -> None:
    """
    Calls Qt's 'void QPlatformVideoSink::setSaturation(float saturation)'.
    Does nothing by default, see above.

    Parameters
    ----------

    saturation : float
      Passed on as it is; see 'setBrightness'.
    """
    #  void QPlatformVideoSink::setSaturation(float saturation)
    self.uglySide.call(
        'ritual_cute_platform_video_sink_set_saturation', saturation)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def rhiChanged(self) -> None:
    """
    Calls Qt's 'void QPlatformVideoSink::rhiChanged()': the signal sent as
    another QRhi is set, by 'setRhi' here or by 'QVideoSink.setRhi'.
    """
    #  void QPlatformVideoSink::rhiChanged()
    self.uglySide.call('ritual_cute_platform_video_sink_rhi_changed')
