"""
QCameraPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMultimedia/6.12.0/QtMultimedia/private/qcamera_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QCameraPrivate to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QObjectPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QCamera, QCameraDevice
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QCameraDevice = WAIT['QCameraDevice']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QCameraPrivate(QObjectPrivate):
  """
  The cute side of Qt's QCameraPrivate: a plain Python object standing in
  front of one C++ QCameraPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QCameraPrivate is built
  on Qt's QObjectPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QCameraPrivate that has a ritual and that Python can
  call so far, 2 names in all: 'q_func', 'init'. It can be made from Python,
  in 1 way; see '__init__'. The data members of Qt's QCameraPrivate that
  Python can read are attributes, 4 in all: 'captureSession', 'control',
  'cameraDevice', 'cameraFormat'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QCamera *QCameraPrivate::q_func() const': takes in Python
    what 'QCamera *QCameraPrivate::q_func()' takes.
  - Qt's 'writes the data member QPlatformCamera * QCameraPrivate::control':
    a data member of a type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QCameraPrivate is created at the first use, not by
    'QCameraPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QCameraPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCameraPrivate'

  #  A C++ QCameraPrivate Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QCameraPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCameraPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  captureSession = Field()
  control = Field()
  cameraDevice = Field()
  cameraFormat = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @captureSession.GET
  def _getCaptureSession(self) -> Optional[QMediaCaptureSession]:
    """
    Reads Qt's data member 'QMediaCaptureSession *
    QCameraPrivate::captureSession'.
    """
    #  reads the data member QMediaCaptureSession *
    #      QCameraPrivate::captureSession
    address = self.uglySide.call(
        'ritual_get_14QCameraPrivate14captureSession',
    )
    from . import QMediaCaptureSession
    return QMediaCaptureSession._cuteAt(address)

  @control.GET
  def _getControl(self) -> Optional[int]:
    """
    Reads Qt's data member 'QPlatformCamera * QCameraPrivate::control'.
    """
    #  reads the data member QPlatformCamera * QCameraPrivate::control
    return self.uglySide.call('ritual_get_14QCameraPrivate7control')

  @cameraDevice.GET
  def _getCameraDevice(self) -> QCameraDevice:
    """
    Reads Qt's data member 'QCameraDevice QCameraPrivate::cameraDevice' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QCameraPrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QCameraDevice QCameraPrivate::cameraDevice
    address = self.uglySide.call('ritual_get_14QCameraPrivate12cameraDevice')
    from . import QCameraDevice
    return QCameraDevice._cuteInside(address, self)

  @cameraFormat.GET
  def _getCameraFormat(self) -> QCameraFormat:
    """
    Reads Qt's data member 'QCameraFormat QCameraPrivate::cameraFormat' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QCameraPrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QCameraFormat QCameraPrivate::cameraFormat
    address = self.uglySide.call('ritual_get_14QCameraPrivate12cameraFormat')
    from . import QCameraFormat
    return QCameraFormat._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @captureSession.SET
  def _setCaptureSession(self, value: QMediaCaptureSession) -> None:
    """
    Writes Qt's data member 'QMediaCaptureSession *
    QCameraPrivate::captureSession'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QMediaCaptureSession
    if not isinstance(value, (QMediaCaptureSession, NoneType)):
      raise TypeException(
          'captureSession', value, QMediaCaptureSession, NoneType)
    #  writes the data member QMediaCaptureSession *
    #      QCameraPrivate::captureSession
    self.uglySide.call(
        'ritual_set_14QCameraPrivate14captureSession',
        self._addressOf(value),
    )

  @cameraDevice.SET
  def _setCameraDevice(self, value: QCameraDevice) -> None:
    """
    Writes Qt's data member 'QCameraDevice QCameraPrivate::cameraDevice'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QCameraDevice
    if not isinstance(value, QCameraDevice):
      raise TypeException('cameraDevice', value, QCameraDevice)
    #  writes the data member QCameraDevice QCameraPrivate::cameraDevice
    self.uglySide.call(
        'ritual_set_14QCameraPrivate12cameraDevice', self._valueOf(value),
    )

  @cameraFormat.SET
  def _setCameraFormat(self, value: QCameraFormat) -> None:
    """
    Writes Qt's data member 'QCameraFormat QCameraPrivate::cameraFormat'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QCameraFormat
    if not isinstance(value, QCameraFormat):
      raise TypeException('cameraFormat', value, QCameraFormat)
    #  writes the data member QCameraFormat QCameraPrivate::cameraFormat
    self.uglySide.call(
        'ritual_set_14QCameraPrivate12cameraFormat', self._valueOf(value),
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

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QCameraPrivate::QCameraPrivate()', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qcameraprivate.html#QCameraPrivate
    """
    #  QCameraPrivate::QCameraPrivate()
    self._noteCreation(QCameraPrivate, lambda: Rituals.callFrom(
        'QtMultimedia', 'ritual_ZN14QCameraPrivateC1Ev',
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

  def q_func(self) -> Optional[QCamera]:
    """
    Calls Qt's 'QCamera *QCameraPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qcameraprivate.html#q_func

    Returns
    -------

    Optional[QCamera]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QCamera *QCameraPrivate::q_func()
    address = self.uglySide.call('ritual_ZN14QCameraPrivate6q_funcEv')
    from . import QCamera
    return QCamera._cuteAt(address)

  @overload(QCameraDevice)
  def init(self, device: QCameraDevice) -> None:
    """
    Calls Qt's 'void QCameraPrivate::init(const QCameraDevice &device)'.

    Qt's own words: https://doc.qt.io/qt-6/qcameraprivate.html#init

    Parameters
    ----------

    device : QCameraDevice
      Passed on as a value: Qt reads the C++ QCameraDevice, which stays
      Python's own.
    """
    #  void QCameraPrivate::init(const QCameraDevice &device)
    self.uglySide.call(
        'ritual_ZN14QCameraPrivate4initERK13QCameraDevice',
        self._valueOf(device),
    )
