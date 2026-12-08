"""
QMediaRecorderPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMultimedia/6.12.0/QtMultimedia/private/qmediarecorder_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QMediaRecorderPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QMediaRecorder

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QMediaRecorderPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QMediaRecorderPrivate: a plain Python object standing
  in front of one C++ QMediaRecorderPrivate.

  C++ hands a QMediaRecorderPrivate around as a copy, so every C++
  QMediaRecorderPrivate behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QMediaRecorderPrivate that has a ritual and that
  Python can call so far, 2 names in all: 'q_func',
  'msgFailedStartRecording'. It can be made from Python, in 2 ways; see
  '__init__'. The data members of Qt's QMediaRecorderPrivate that Python can
  read are attributes, 7 in all: 'captureSession', 'control',
  'initErrorMessage', 'autoStop', 'settingsChanged', 'encoderSettings',
  'q_ptr'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QMediaRecorder *QMediaRecorderPrivate::q_func() const': takes
    in Python what 'QMediaRecorder *QMediaRecorderPrivate::q_func()' takes.
  - Qt's 'QMediaRecorderPrivate::~QMediaRecorderPrivate()': the destructor:
    Python removes its C++ QMediaRecorderPrivate by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QMediaRecorderPrivate is created at the first use, not by
    'QMediaRecorderPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QMediaRecorderPrivate back gives a copy the ritual
    made for Python, in a new cute QMediaRecorderPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def msgFailedStartRecording() -> str:
    """
    Calls Qt's 'QString QMediaRecorderPrivate::msgFailedStartRecording()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmediarecorderprivate.html#msgFailedStartRecording

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QMediaRecorderPrivate::msgFailedStartRecording()
    return Rituals.callFrom(
        'QtMultimedia',
        'ritual_ZN21QMediaRecorderPrivate23msgFailedStartRecordingEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QMediaRecorderPrivate'

  #  Qt's '~QMediaRecorderPrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QMediaRecorderPrivate behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN21QMediaRecorderPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QMediaRecorderPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  captureSession = Field()
  control = Field()
  initErrorMessage = Field()
  autoStop = Field()
  settingsChanged = Field()
  encoderSettings = Field()
  q_ptr = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @captureSession.GET
  def _getCaptureSession(self) -> Optional[QMediaCaptureSession]:
    """
    Reads Qt's data member 'QMediaCaptureSession *
    QMediaRecorderPrivate::captureSession'.
    """
    #  reads the data member QMediaCaptureSession *
    #      QMediaRecorderPrivate::captureSession
    address = self.uglySide.call(
        'ritual_get_21QMediaRecorderPrivate14captureSession',
    )
    from . import QMediaCaptureSession
    return QMediaCaptureSession._cuteAt(address)

  @control.GET
  def _getControl(self) -> Optional[QPlatformMediaRecorder]:
    """
    Reads Qt's data member 'QPlatformMediaRecorder *
    QMediaRecorderPrivate::control'.
    """
    #  reads the data member QPlatformMediaRecorder *
    #      QMediaRecorderPrivate::control
    address = self.uglySide.call(
        'ritual_get_21QMediaRecorderPrivate7control',
    )
    from . import QPlatformMediaRecorder
    return QPlatformMediaRecorder._cuteAt(address)

  @initErrorMessage.GET
  def _getInitErrorMessage(self) -> str:
    """
    Reads Qt's data member 'QString QMediaRecorderPrivate::initErrorMessage'.
    """
    #  reads the data member QString QMediaRecorderPrivate::initErrorMessage
    return self.uglySide.call(
        'ritual_get_21QMediaRecorderPrivate16initErrorMessage',
    )

  @autoStop.GET
  def _getAutoStop(self) -> bool:
    """
    Reads Qt's data member 'bool QMediaRecorderPrivate::autoStop'.
    """
    #  reads the data member bool QMediaRecorderPrivate::autoStop
    return self.uglySide.call('ritual_get_21QMediaRecorderPrivate8autoStop')

  @settingsChanged.GET
  def _getSettingsChanged(self) -> bool:
    """
    Reads Qt's data member 'bool QMediaRecorderPrivate::settingsChanged'.
    """
    #  reads the data member bool QMediaRecorderPrivate::settingsChanged
    return self.uglySide.call(
        'ritual_get_21QMediaRecorderPrivate15settingsChanged',
    )

  @encoderSettings.GET
  def _getEncoderSettings(self) -> QMediaEncoderSettings:
    """
    Reads Qt's data member 'QMediaEncoderSettings
    QMediaRecorderPrivate::encoderSettings' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QMediaRecorderPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QMediaEncoderSettings
    #      QMediaRecorderPrivate::encoderSettings
    address = self.uglySide.call(
        'ritual_get_21QMediaRecorderPrivate15encoderSettings',
    )
    from . import QMediaEncoderSettings
    return QMediaEncoderSettings._cuteInside(address, self)

  @q_ptr.GET
  def _getQ_ptr(self) -> Optional[QMediaRecorder]:
    """
    Reads Qt's data member 'QMediaRecorder * QMediaRecorderPrivate::q_ptr'.
    """
    #  reads the data member QMediaRecorder * QMediaRecorderPrivate::q_ptr
    address = self.uglySide.call('ritual_get_21QMediaRecorderPrivate5q_ptr')
    from . import QMediaRecorder
    return QMediaRecorder._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @captureSession.SET
  def _setCaptureSession(self, value: QMediaCaptureSession) -> None:
    """
    Writes Qt's data member 'QMediaCaptureSession *
    QMediaRecorderPrivate::captureSession'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QMediaCaptureSession
    if not isinstance(value, (QMediaCaptureSession, NoneType)):
      raise TypeException(
          'captureSession', value, QMediaCaptureSession, NoneType)
    #  writes the data member QMediaCaptureSession *
    #      QMediaRecorderPrivate::captureSession
    self.uglySide.call(
        'ritual_set_21QMediaRecorderPrivate14captureSession',
        self._addressOf(value),
    )

  @control.SET
  def _setControl(self, value: QPlatformMediaRecorder) -> None:
    """
    Writes Qt's data member 'QPlatformMediaRecorder *
    QMediaRecorderPrivate::control'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QPlatformMediaRecorder
    if not isinstance(value, (QPlatformMediaRecorder, NoneType)):
      raise TypeException('control', value, QPlatformMediaRecorder, NoneType)
    #  writes the data member QPlatformMediaRecorder *
    #      QMediaRecorderPrivate::control
    self.uglySide.call(
        'ritual_set_21QMediaRecorderPrivate7control', self._addressOf(value),
    )

  @initErrorMessage.SET
  def _setInitErrorMessage(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QMediaRecorderPrivate::initErrorMessage'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('initErrorMessage', value, str)
    #  writes the data member QString QMediaRecorderPrivate::initErrorMessage
    self.uglySide.call(
        'ritual_set_21QMediaRecorderPrivate16initErrorMessage', value,
    )

  @autoStop.SET
  def _setAutoStop(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QMediaRecorderPrivate::autoStop'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('autoStop', value, bool)
    #  writes the data member bool QMediaRecorderPrivate::autoStop
    self.uglySide.call('ritual_set_21QMediaRecorderPrivate8autoStop', value)

  @settingsChanged.SET
  def _setSettingsChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QMediaRecorderPrivate::settingsChanged'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('settingsChanged', value, bool)
    #  writes the data member bool QMediaRecorderPrivate::settingsChanged
    self.uglySide.call(
        'ritual_set_21QMediaRecorderPrivate15settingsChanged', value,
    )

  @encoderSettings.SET
  def _setEncoderSettings(self, value: QMediaEncoderSettings) -> None:
    """
    Writes Qt's data member 'QMediaEncoderSettings
    QMediaRecorderPrivate::encoderSettings'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QMediaEncoderSettings
    if not isinstance(value, QMediaEncoderSettings):
      raise TypeException('encoderSettings', value, QMediaEncoderSettings)
    #  writes the data member QMediaEncoderSettings
    #      QMediaRecorderPrivate::encoderSettings
    self.uglySide.call(
        'ritual_set_21QMediaRecorderPrivate15encoderSettings',
        self._valueOf(value),
    )

  @q_ptr.SET
  def _setQ_ptr(self, value: QMediaRecorder) -> None:
    """
    Writes Qt's data member 'QMediaRecorder * QMediaRecorderPrivate::q_ptr'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QMediaRecorder
    if not isinstance(value, (QMediaRecorder, NoneType)):
      raise TypeException('q_ptr', value, QMediaRecorder, NoneType)
    #  writes the data member QMediaRecorder * QMediaRecorderPrivate::q_ptr
    self.uglySide.call(
        'ritual_set_21QMediaRecorderPrivate5q_ptr', self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QMediaRecorderPrivate:
    """
    Gives a new QMediaRecorderPrivate made by Qt's copy constructor: a C++
    QMediaRecorderPrivate of its own, which Python owns, holding what this
    one holds.
    """
    return QMediaRecorderPrivate(self)

  def __deepcopy__(self, memo: dict) -> QMediaRecorderPrivate:
    """As '__copy__': C++ copies a QMediaRecorderPrivate whole."""
    return QMediaRecorderPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QMediaRecorderPrivate::QMediaRecorderPrivate()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmediarecorderprivate.html#QMediaRecorderPrivate
    """
    #  QMediaRecorderPrivate::QMediaRecorderPrivate()
    self._noteCreation(QMediaRecorderPrivate, lambda: Rituals.callFrom(
        'QtMultimedia', 'ritual_ZN21QMediaRecorderPrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QMediaRecorderPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QMediaRecorderPrivate::QMediaRecorderPrivate(const QMediaRecorderPrivate
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmediarecorderprivate.html#QMediaRecorderPrivate

    Parameters
    ----------

    other : QMediaRecorderPrivate
      Passed on as a value: Qt reads the C++ QMediaRecorderPrivate, which
      stays Python's own.
    """
    #  QMediaRecorderPrivate::QMediaRecorderPrivate(const
    #      QMediaRecorderPrivate &other)
    self._noteCreation(QMediaRecorderPrivate, lambda: Rituals.callFrom(
        'QtMultimedia', 'ritual_ZN21QMediaRecorderPrivateC1ERKS_',
        self._valueOf(other),
    ))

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

  def q_func(self) -> Optional[QMediaRecorder]:
    """
    Calls Qt's 'QMediaRecorder *QMediaRecorderPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qmediarecorderprivate.html#q_func

    Returns
    -------

    Optional[QMediaRecorder]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QMediaRecorder *QMediaRecorderPrivate::q_func()
    address = self.uglySide.call('ritual_ZN21QMediaRecorderPrivate6q_funcEv')
    from . import QMediaRecorder
    return QMediaRecorder._cuteAt(address)
