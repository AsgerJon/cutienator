"""
QPlatformMediaRecorder binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-15, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QPlatformMediaRecorder in
#  'QtMultimedia/private/qplatformmediarecorder_p.h', a header
#  ClassGenerator writes no class file for.
from __future__ import annotations

import weakref
from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from . import QMediaFormat, QMediaRecorder

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Optional

  from ..QtCore import QIODevice, QUrl
  from . import QMediaEncoderSettings, QMediaMetaData
else:
  #  The cute classes the signatures below name, each brought in by the
  #  program that uses it; see 'WAIT'.
  QIODevice = WAIT['QIODevice']
  QMediaEncoderSettings = WAIT['QMediaEncoderSettings']
  QMediaMetaData = WAIT['QMediaMetaData']
  QUrl = WAIT['QUrl']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QPlatformMediaRecorder(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QPlatformMediaRecorder: what Qt has behind a
  QMediaRecorder, made by the plugin of Qt that records on the system, and
  given by 'QMediaRecorder.platformRecoder()', spelled as Qt spells it.

  A QMediaRecorder has a function for nearly all of it, which a program uses
  in the first place. What only this has is 'record' with settings of the
  program's own, which Qt takes as they are, where 'QMediaRecorder.record()'
  puts a file format of Qt's choice in the place of one it does not know this
  machine to write:

    settings = QMediaEncoderSettings()
    media = QMediaFormat(QMediaFormat.FileFormat.WMA)
    media.setAudioCodec(QMediaFormat.AudioCodec.AAC)
    settings.setMediaFormat(media)
    recorder.platformRecoder().record(settings)

  An eldritch class: a program cannot make one, and Qt hands them out, by its
  public 'QMediaRecorder.platformRecoder()'.

  What exists
  -----------

  Every function Qt's QPlatformMediaRecorder offers a program, 19 in all:
  'isLocationWritable', 'state', 'record', 'pause', 'resume', 'stop',
  'duration', 'setMetaData', 'metaData', 'error', 'errorString',
  'outputLocation', 'setOutputLocation', 'actualLocation',
  'clearActualLocation', 'clearError', 'outputDevice', 'setOutputDevice' and
  'updateAutoStop'.

  What is left out, and why
  -------------------------

  - 'stateChanged', 'durationChanged', 'actualLocationChanged',
    'updateError', 'metaDataChanged', 'mediaRecorder' and
    'findActualLocation': protected in Qt. The plugin calls them, and the
    signals of the QMediaRecorder are what a program connects to.

  What to expect
  --------------

  - It has no signals of its own: its QMediaRecorder emits
    'recorderStateChanged', 'durationChanged', 'errorOccurred' and the others
    for what is done here too.
  - With Qt's plugin for FFmpeg, 'record', 'pause', 'resume', 'stop' and
    'setMetaData' do nothing for a QMediaRecorder that is in no
    QMediaCaptureSession.
  - Qt removes it with its QMediaRecorder and says nothing of it. The cute
    object holds the cute QMediaRecorder, which tells: every call on the cute
    object then raises 'RuntimeError', and nothing reaches C++.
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
  __qt_class__ = 'QPlatformMediaRecorder'

  #  A program may use a QPlatformMediaRecorder and may not make one of its
  #  own: the class is abstract in C++, and each plugin of Qt has its own
  #  built on it. So calling the class raises 'EldritchError'; see
  #  'MetaCute.isEldritch'.
  __eldritch_class__ = True

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QUrl)
  def isLocationWritable(self, location: QUrl) -> bool:
    """
    Calls Qt's 'bool QPlatformMediaRecorder::isLocationWritable(const QUrl
    &location) const': whether a recording can be written there. Qt's plugin
    for FFmpeg says True of every location, without a look.

    Parameters
    ----------

    location : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  bool QPlatformMediaRecorder::isLocationWritable(const QUrl &location)
    #      const
    return self.uglySide.call(
        'ritual_cute_platform_media_recorder_is_location_writable',
        self._valueOf(location))

  def state(self) -> QMediaRecorder.RecorderState:
    """
    Calls Qt's 'QMediaRecorder::RecorderState QPlatformMediaRecorder::state()
    const', as 'QMediaRecorder.recorderState()' does.

    Returns
    -------

    QMediaRecorder.RecorderState
      The member standing for the number Qt gave back.
    """
    #  QMediaRecorder::RecorderState QPlatformMediaRecorder::state() const
    return QMediaRecorder.RecorderState(self.uglySide.call(
        'ritual_cute_platform_media_recorder_state'))

  def duration(self) -> int:
    """
    Calls Qt's 'qint64 QPlatformMediaRecorder::duration() const': how much is
    recorded, in milliseconds.
    """
    #  qint64 QPlatformMediaRecorder::duration() const
    return self.uglySide.call('ritual_cute_platform_media_recorder_duration')

  def metaData(self) -> QMediaMetaData:
    """
    Calls Qt's 'QMediaMetaData QPlatformMediaRecorder::metaData() const'.

    Returns
    -------

    QMediaMetaData
      A new cute QMediaMetaData around the copy Qt gave back. Python owns it.
    """
    #  QMediaMetaData QPlatformMediaRecorder::metaData() const
    address = self.uglySide.call(
        'ritual_cute_platform_media_recorder_meta_data')
    from . import QMediaMetaData
    return QMediaMetaData._cuteOwning(address)

  def error(self) -> QMediaRecorder.Error:
    """
    Calls Qt's 'QMediaRecorder::Error QPlatformMediaRecorder::error() const'.

    Returns
    -------

    QMediaRecorder.Error
      The member standing for the number Qt gave back, 'Error.NoError' where
      there is none.
    """
    #  QMediaRecorder::Error QPlatformMediaRecorder::error() const
    return QMediaRecorder.Error(self.uglySide.call(
        'ritual_cute_platform_media_recorder_error'))

  def errorString(self) -> str:
    """
    Calls Qt's 'QString QPlatformMediaRecorder::errorString() const': the
    error in words, an empty text where there is none.
    """
    #  QString QPlatformMediaRecorder::errorString() const
    return self.uglySide.call(
        'ritual_cute_platform_media_recorder_error_string')

  def outputLocation(self) -> QUrl:
    """
    Calls Qt's 'QUrl QPlatformMediaRecorder::outputLocation() const': where
    the program wants the recording to go.

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QPlatformMediaRecorder::outputLocation() const
    address = self.uglySide.call(
        'ritual_cute_platform_media_recorder_output_location')
    from ..QtCore import QUrl
    return QUrl._cuteOwning(address)

  def actualLocation(self) -> QUrl:
    """
    Calls Qt's 'QUrl QPlatformMediaRecorder::actualLocation() const': the
    file the recording went to, which Qt names as 'record' is called. An
    empty QUrl before that, and for a recording into a QIODevice.

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QPlatformMediaRecorder::actualLocation() const
    address = self.uglySide.call(
        'ritual_cute_platform_media_recorder_actual_location')
    from ..QtCore import QUrl
    return QUrl._cuteOwning(address)

  def outputDevice(self) -> Optional[QIODevice]:
    """
    Calls Qt's 'QIODevice *QPlatformMediaRecorder::outputDevice() const'.

    Returns
    -------

    Optional[QIODevice]
      The cute object standing for what Qt gave back. None where none is set,
      and where the one that was is gone.
    """
    #  QIODevice *QPlatformMediaRecorder::outputDevice() const
    address = self.uglySide.call(
        'ritual_cute_platform_media_recorder_output_device')
    from ..QtCore import QIODevice
    return QIODevice._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QMediaMetaData)
  def setMetaData(self, metaData: QMediaMetaData) -> None:
    """
    Calls Qt's 'void QPlatformMediaRecorder::setMetaData(const QMediaMetaData
    &)': the title, the author and the like, written into the next recording.

    Parameters
    ----------

    metaData : QMediaMetaData
      Passed on as a value: Qt reads the C++ QMediaMetaData, which stays
      Python's own.
    """
    #  void QPlatformMediaRecorder::setMetaData(const QMediaMetaData &)
    self.uglySide.call(
        'ritual_cute_platform_media_recorder_set_meta_data',
        self._valueOf(metaData))

  @overload(QUrl)
  def setOutputLocation(self, location: QUrl) -> None:
    """
    Calls Qt's 'void QPlatformMediaRecorder::setOutputLocation(const QUrl
    &location)'. 'QMediaRecorder.setOutputLocation' also forgets the file of
    the last recording and tells of a location that cannot be written.

    Parameters
    ----------

    location : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  void QPlatformMediaRecorder::setOutputLocation(const QUrl &location)
    self.uglySide.call(
        'ritual_cute_platform_media_recorder_set_output_location',
        self._valueOf(location))

  @overload(QIODevice)
  @overload(NoneType)
  def setOutputDevice(self, device: Optional[QIODevice]) -> None:
    """
    Calls Qt's 'void QPlatformMediaRecorder::setOutputDevice(QIODevice
    *device)': what a recording is written into in the place of a file.

    Parameters
    ----------

    device : Optional[QIODevice]
      Passed on as the address of its C++ object, open for writing as
      'record' is called. None is passed on as no object. Qt does not take it
      over: the cute QMediaRecorder holds it, as after its own
      'setOutputDevice'.
    """
    #  void QPlatformMediaRecorder::setOutputDevice(QIODevice *device)
    self.uglySide.call(
        'ritual_cute_platform_media_recorder_set_output_device',
        self._lentAddressOf(device))
    recorder = self.__held_inside__
    recorder.__kept_device__ = device
    if not recorder.uglySide.isOurs():
      recorder.uglySide.keepCuteSide()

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

  @classmethod
  def _cuteOf(
      cls,
      address: Optional[int],
      recorder: QMediaRecorder,
  ) -> Optional[QPlatformMediaRecorder]:
    """
    Gives the cute object standing for what is behind a QMediaRecorder. It is
    found by that, which notes the one made for it, and never by its address
    alone: Qt says nothing when it removes one, and may have another object
    at the same address soon after.

    Parameters
    ----------

    address : Optional[int]
      What 'platformRecoder' of the QMediaRecorder gave back: an address, or
      None.

    recorder : QMediaRecorder
      The QMediaRecorder asked, which the cute object holds.

    Returns
    -------

    Optional[QPlatformMediaRecorder]
      The cute object, or None.
    """
    if address is None:
      return None
    noted = recorder.__platform_side__
    cuteSide = None if noted is None else noted()
    if cuteSide is not None:
      return cuteSide
    cuteSide = cls._cuteInside(address, recorder)
    recorder.__platform_side__ = weakref.ref(cuteSide)
    return cuteSide

  def _getUglySide(self, **kwargs) -> Any:
    """
    Gives the Ugly, as 'CuteMixin._getUglySide', which every call asks for,
    once the QMediaRecorder has said that it is still there. A QMediaRecorder
    has one and the same for its whole life.

    Raises
    ------

    RuntimeError
      Qt has removed the QMediaRecorder, and this with it.
    """
    self.__held_inside__.uglySide.getAddress()
    return super()._getUglySide(**kwargs)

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

  @overload(QMediaEncoderSettings)
  def record(self, settings: QMediaEncoderSettings) -> None:
    """
    Calls Qt's 'void QPlatformMediaRecorder::record(QMediaEncoderSettings
    &settings)': begins a recording. It does nothing while one is running or
    paused; 'resume' goes on with a paused one. The format, the quality and
    the numbers set on the QMediaRecorder count for nothing here; the
    location, the device and the metadata set there do.

    Parameters
    ----------

    settings : QMediaEncoderSettings
      Passed on as a value. Qt copies it, and the plugin for Windows writes
      back into it what it picked for what was not set.

    Raises
    ------

    ValueError
      'settings' names no file format: Qt's plugin for FFmpeg would end the
      program. 'settings.resolveFormat()' picks one.
    """
    #  void QPlatformMediaRecorder::record(QMediaEncoderSettings &settings)
    last = QMediaFormat.FileFormat.LastFileFormat.value
    if not 0 <= settings.fileFormat().value <= last:
      infoSpec = """The settings name no file format Qt knows, but '%s'.
      'settings.resolveFormat()' picks one for sound, and with
      'QMediaFormat.ResolveFlags.RequiresVideo' one for a picture."""
      info = infoSpec % settings.fileFormat().name
      raise ValueError(' '.join(info.split()))
    self.__held_inside__._recordInto(lambda: self.uglySide.call(
        'ritual_cute_platform_media_recorder_record',
        self._valueOf(settings)))

  def pause(self) -> None:
    """
    Calls Qt's 'void QPlatformMediaRecorder::pause()'. A plugin that cannot
    pause gives 'Error.FormatError'.
    """
    #  void QPlatformMediaRecorder::pause()
    self.uglySide.call('ritual_cute_platform_media_recorder_pause')

  def resume(self) -> None:
    """
    Calls Qt's 'void QPlatformMediaRecorder::resume()': goes on with a paused
    recording, as 'QMediaRecorder.record()' does while one is paused.
    """
    #  void QPlatformMediaRecorder::resume()
    self.uglySide.call('ritual_cute_platform_media_recorder_resume')

  def stop(self) -> None:
    """
    Calls Qt's 'void QPlatformMediaRecorder::stop()'. The rest is written
    after it returns: 'recorderStateChanged' of the QMediaRecorder tells when
    the recording is whole.
    """
    #  void QPlatformMediaRecorder::stop()
    self.uglySide.call('ritual_cute_platform_media_recorder_stop')

  def clearActualLocation(self) -> None:
    """
    Calls Qt's 'void QPlatformMediaRecorder::clearActualLocation()': forgets
    the file of the last recording. The QMediaRecorder emits no signal.
    """
    #  void QPlatformMediaRecorder::clearActualLocation()
    self.uglySide.call(
        'ritual_cute_platform_media_recorder_clear_actual_location')

  def clearError(self) -> None:
    """
    Calls Qt's 'void QPlatformMediaRecorder::clearError()': forgets the last
    error. The QMediaRecorder emits 'errorChanged' where there was one.
    """
    #  void QPlatformMediaRecorder::clearError()
    self.uglySide.call('ritual_cute_platform_media_recorder_clear_error')

  def updateAutoStop(self) -> None:
    """
    Calls Qt's 'void QPlatformMediaRecorder::updateAutoStop()': has the
    running recording take 'QMediaRecorder.autoStop()' as it is now.
    'QMediaRecorder.setAutoStop' calls it by itself.
    """
    #  void QPlatformMediaRecorder::updateAutoStop()
    self.uglySide.call(
        'ritual_cute_platform_media_recorder_update_auto_stop')
