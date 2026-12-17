"""
QPlatformImageCapture binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-17, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QPlatformImageCapture in
#  'QtMultimedia/private/qplatformimagecapture_p.h', a header
#  ClassGenerator writes no class file for.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtGui import QImage
  from . import (
      QImageCapture, QImageEncoderSettings, QMediaMetaData,
      QVideoFrame
  )
else:
  #  The cute classes the signatures below name, each brought in by the
  #  program that uses it; see 'WAIT'.
  QImage = WAIT['QImage']
  QImageEncoderSettings = WAIT['QImageEncoderSettings']
  QMediaMetaData = WAIT['QMediaMetaData']
  QVideoFrame = WAIT['QVideoFrame']


class QPlatformImageCapture(QObject):
  """
  The cute side of Qt's QPlatformImageCapture: what Qt has behind a
  QImageCapture, made by the plugin of Qt that records on the system.
  'QPlatformMediaCaptureSession.imageCapture()' gives it. A QImageCapture has
  a function for nearly all of it, which a program uses in the first place.
  What only this has is the format, the size and the quality in one:

    source = session.platformSession().imageCapture()
    settings = source.imageSettings()
    settings.setResolution(640, 480)
    settings.setFormat(QImageCapture.FileFormat.PNG)
    source.setImageSettings(settings)

  It is built on the cute 'QObject', as Qt's QPlatformImageCapture is built
  on Qt's QObject, and has everything that class has.

  An eldritch class: a program cannot make one, and Qt hands them out, by
  'QPlatformMediaCaptureSession.imageCapture()'.

  What exists
  -----------

  Every function Qt's QPlatformImageCapture offers a program, 17 names in
  all: 'isReadyForCapture', 'capture', 'captureToBuffer', 'imageSettings',
  'setImageSettings', 'setMetaData', 'metaData', 'imageCapture',
  'msgCameraNotReady', 'msgImageCaptureNotSet' and the signals
  'readyForCaptureChanged', 'imageExposed', 'imageCaptured',
  'imageMetadataAvailable', 'imageAvailable', 'imageSaved' and 'error'.

  What to expect
  --------------

  - The signals are those of the QImageCapture, sent here first. Its
    'errorOccurred' stands for 'error' here.
  - Qt removes it together with its QImageCapture. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++. A program does not remove it: 'deleteLater'
    raises 'RuntimeError'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def msgCameraNotReady() -> str:
    """
    Calls Qt's 'static QString QPlatformImageCapture::msgCameraNotReady()':
    what the signal 'error' says where the camera is not ready, in the
    language of the program.
    """
    #  static QString QPlatformImageCapture::msgCameraNotReady()
    return Rituals.callFrom(
        'QtMultimedia',
        'ritual_cute_platform_image_capture_msg_camera_not_ready')

  @staticmethod
  def msgImageCaptureNotSet() -> str:
    """
    Calls Qt's 'static QString
    QPlatformImageCapture::msgImageCaptureNotSet()': what the signal 'error'
    says where the QImageCapture is in no QMediaCaptureSession, in the
    language of the program.
    """
    #  static QString QPlatformImageCapture::msgImageCaptureNotSet()
    return Rituals.callFrom(
        'QtMultimedia',
        'ritual_cute_platform_image_capture_msg_image_capture_not_set')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPlatformImageCapture'
  #  The signals Qt declares in QPlatformImageCapture, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = (
      'readyForCaptureChanged', 'imageExposed', 'imageCaptured',
      'imageMetadataAvailable', 'imageAvailable', 'imageSaved', 'error',
  )

  #  A program may use a QPlatformImageCapture and may not make one: a
  #  QImageCapture alone makes them. So calling the class raises
  #  'EldritchError'; see 'MetaCute.isEldritch'.
  __eldritch_class__ = True

  #  Qt goes on using the C++ object and removes it itself: 'deleteLater'
  #  is refused. See 'CuteMixin.__removed_with__'.
  __removed_with__ = 'its QImageCapture'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def isReadyForCapture(self) -> bool:
    """
    Calls Qt's 'bool QPlatformImageCapture::isReadyForCapture() const':
    whether a picture can be taken now, as 'QImageCapture.isReadyForCapture'
    gives it.
    """
    #  bool QPlatformImageCapture::isReadyForCapture() const
    return self.uglySide.call(
        'ritual_cute_platform_image_capture_is_ready_for_capture')

  def imageSettings(self) -> QImageEncoderSettings:
    """
    Calls Qt's 'QImageEncoderSettings QPlatformImageCapture::imageSettings()
    const': the format, the size and the quality of the pictures.

    Returns
    -------

    QImageEncoderSettings
      A new cute object around the copy Qt gave back. Python owns it.
    """
    #  QImageEncoderSettings QPlatformImageCapture::imageSettings() const
    address = self.uglySide.call(
        'ritual_cute_platform_image_capture_image_settings')
    from . import QImageEncoderSettings
    return QImageEncoderSettings._cuteOwning(address)

  def metaData(self) -> QMediaMetaData:
    """
    Calls Qt's 'QMediaMetaData QPlatformImageCapture::metaData() const': what
    is written into the pictures beside them, as 'QImageCapture.metaData'
    gives it.

    Returns
    -------

    QMediaMetaData
      A new cute object around the copy Qt gave back. Python owns it.
    """
    #  QMediaMetaData QPlatformImageCapture::metaData() const
    address = self.uglySide.call(
        'ritual_cute_platform_image_capture_meta_data')
    from . import QMediaMetaData
    return QMediaMetaData._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QImageEncoderSettings)
  def setImageSettings(self, settings: QImageEncoderSettings) -> None:
    """
    Calls Qt's 'void QPlatformImageCapture::setImageSettings(const
    QImageEncoderSettings &settings)': all three at once, where QImageCapture
    has a function for each, 'setFileFormat', 'setResolution' and
    'setQuality', which say the new ones too. A format this machine cannot
    write is refused by the signal 'error'.

    Parameters
    ----------

    settings : QImageEncoderSettings
      Passed on as a value: Qt reads the C++ object, which stays Python's
      own.
    """
    #  void QPlatformImageCapture::setImageSettings(const
    #      QImageEncoderSettings &settings)
    self.uglySide.call(
        'ritual_cute_platform_image_capture_set_image_settings',
        self._valueOf(settings),
    )

  @overload(QMediaMetaData)
  def setMetaData(self, metaData: QMediaMetaData) -> None:
    """
    Calls Qt's 'void QPlatformImageCapture::setMetaData(const QMediaMetaData
    &metaData)', as 'QImageCapture.setMetaData' does.

    Parameters
    ----------

    metaData : QMediaMetaData
      Passed on as a value: Qt reads the C++ object, which stays Python's
      own.
    """
    #  void QPlatformImageCapture::setMetaData(const QMediaMetaData
    #      &metaData)
    self.uglySide.call(
        'ritual_cute_platform_image_capture_set_meta_data',
        self._valueOf(metaData),
    )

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

  def imageCapture(self) -> Optional[QImageCapture]:
    """
    Calls Qt's 'QImageCapture *QPlatformImageCapture::imageCapture()': the
    QImageCapture this stands behind, which is its 'parent()' as well.

    Returns
    -------

    Optional[QImageCapture]
      The cute object standing for what Qt gave back.
    """
    #  QImageCapture *QPlatformImageCapture::imageCapture()
    address = self.uglySide.call(
        'ritual_cute_platform_image_capture_image_capture')
    from . import QImageCapture
    return QImageCapture._cuteAt(address)

  @overload(str)
  def capture(self, fileName: str) -> int:
    """
    Calls Qt's 'int QPlatformImageCapture::capture(const QString &fileName)':
    takes a picture and writes it into a file, as
    'QImageCapture.captureToFile' does.

    Parameters
    ----------

    fileName : str
      Passed on as it is. An empty text has Qt choose a name in the folder of
      the user's pictures.

    Returns
    -------

    int
      The number of the picture, which the signals name. -1 where none is
      taken: the signal 'error' then says why.
    """
    #  int QPlatformImageCapture::capture(const QString &fileName)
    return self.uglySide.call(
        'ritual_cute_platform_image_capture_capture',
        fileName,
    )

  def captureToBuffer(self) -> int:
    """
    Calls Qt's 'int QPlatformImageCapture::captureToBuffer()': takes a
    picture and hands it over by the signals alone, as
    'QImageCapture.capture' does.

    Returns
    -------

    int
      The number of the picture, which the signals name. -1 where none is
      taken: the signal 'error' then says why.
    """
    #  int QPlatformImageCapture::captureToBuffer()
    return self.uglySide.call(
        'ritual_cute_platform_image_capture_capture_to_buffer')

  @overload(bool)
  def readyForCaptureChanged(self, ready: bool) -> None:
    """
    Calls Qt's 'void QPlatformImageCapture::readyForCaptureChanged(bool
    ready)': the signal sent as 'isReadyForCapture' gives another answer.

    Parameters
    ----------

    ready : bool
      Passed on as it is.
    """
    #  void QPlatformImageCapture::readyForCaptureChanged(bool ready)
    self.uglySide.call(
        'ritual_cute_platform_image_capture_ready_for_capture_changed',
        ready,
    )

  @overload(int)
  def imageExposed(self, requestId: int) -> None:
    """
    Calls Qt's 'void QPlatformImageCapture::imageExposed(int requestId)': the
    signal sent as the camera took the picture.

    Parameters
    ----------

    requestId : int
      Passed on as it is: the number of the picture.
    """
    #  void QPlatformImageCapture::imageExposed(int requestId)
    self.uglySide.call(
        'ritual_cute_platform_image_capture_image_exposed',
        requestId,
    )

  @overload(int, QImage)
  def imageCaptured(self, requestId: int, preview: QImage) -> None:
    """
    Calls Qt's 'void QPlatformImageCapture::imageCaptured(int requestId,
    const QImage &preview)': the signal sent with the picture, before it is
    written.

    Parameters
    ----------

    requestId : int
      Passed on as it is: the number of the picture.

    preview : QImage
      Passed on as a value: Qt reads the C++ object, which stays Python's
      own.
    """
    #  void QPlatformImageCapture::imageCaptured(int requestId, const QImage
    #      &preview)
    self.uglySide.call(
        'ritual_cute_platform_image_capture_image_captured',
        requestId, self._valueOf(preview),
    )

  @overload(int, QMediaMetaData)
  def imageMetadataAvailable(
      self,
      id: int,
      metaData: QMediaMetaData,
  ) -> None:
    """
    Calls Qt's 'void QPlatformImageCapture::imageMetadataAvailable(int id,
    const QMediaMetaData &metaData)': the signal sent with what is written
    beside the picture.

    Parameters
    ----------

    id : int
      Passed on as it is: the number of the picture.

    metaData : QMediaMetaData
      Passed on as a value: Qt reads the C++ object, which stays Python's
      own.
    """
    #  void QPlatformImageCapture::imageMetadataAvailable(int id, const
    #      QMediaMetaData &metaData)
    self.uglySide.call(
        'ritual_cute_platform_image_capture_image_metadata_available',
        id, self._valueOf(metaData),
    )

  @overload(int, QVideoFrame)
  def imageAvailable(self, requestId: int, buffer: QVideoFrame) -> None:
    """
    Calls Qt's 'void QPlatformImageCapture::imageAvailable(int requestId,
    const QVideoFrame &buffer)': the signal sent with the picture as the
    camera gave it.

    Parameters
    ----------

    requestId : int
      Passed on as it is: the number of the picture.

    buffer : QVideoFrame
      Passed on as a value: Qt reads the C++ object, which stays Python's
      own.
    """
    #  void QPlatformImageCapture::imageAvailable(int requestId, const
    #      QVideoFrame &buffer)
    self.uglySide.call(
        'ritual_cute_platform_image_capture_image_available',
        requestId, self._valueOf(buffer),
    )

  @overload(int, str)
  def imageSaved(self, requestId: int, fileName: str) -> None:
    """
    Calls Qt's 'void QPlatformImageCapture::imageSaved(int requestId, const
    QString &fileName)': the signal sent as the file is written.

    Parameters
    ----------

    requestId : int
      Passed on as it is: the number of the picture.

    fileName : str
      Passed on as it is.
    """
    #  void QPlatformImageCapture::imageSaved(int requestId, const QString
    #      &fileName)
    self.uglySide.call(
        'ritual_cute_platform_image_capture_image_saved',
        requestId, fileName,
    )

  @overload(int, int, str)
  def error(self, id: int, error: int, errorString: str) -> None:
    """
    Calls Qt's 'void QPlatformImageCapture::error(int id, int error, const
    QString &errorString)': the signal sent as a picture could not be taken
    or written.

    Parameters
    ----------

    id : int
      Passed on as it is: the number of the picture.

    error : int
      Passed on as it is: the number of a member of 'QImageCapture.Error'.

    errorString : str
      Passed on as it is.
    """
    #  void QPlatformImageCapture::error(int id, int error, const QString
    #      &errorString)
    self.uglySide.call(
        'ritual_cute_platform_image_capture_error',
        id, error, errorString,
    )
