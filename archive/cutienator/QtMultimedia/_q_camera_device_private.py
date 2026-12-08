"""
QCameraDevicePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMultimedia/6.12.0/QtMultimedia/private/qcameradevice_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QCameraDevicePrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin
from ..occult import Rituals
from ..QtCore import QList, QSharedData
from . import QCameraDevice

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QCameraDevicePrivate(QSharedData):
  """
  The cute side of Qt's QCameraDevicePrivate: a plain Python object standing
  in front of one C++ QCameraDevicePrivate.

  It is built on the cute 'QSharedData', as Qt's QCameraDevicePrivate is
  built on Qt's QSharedData, and has everything that class has.

  C++ hands a QCameraDevicePrivate around as a copy, so every C++
  QCameraDevicePrivate behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QCameraDevicePrivate that has a ritual and that
  Python can call so far, 3 names in all: 'handle', '__eq__', 'create'. It
  can be made from Python, in 2 ways; see '__init__'. The data members of
  Qt's QCameraDevicePrivate that Python can read are attributes, 7 in all:
  'id', 'description', 'isDefault', 'position', 'orientation',
  'photoResolutions', 'videoFormats'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCameraDevicePrivate *QCameraDevicePrivate::handle(QCameraDevice
    &device)': takes in Python what 'const QCameraDevicePrivate
    *QCameraDevicePrivate::handle(const QCameraDevice &device)' takes.
  - Qt's 'QCameraDevicePrivate::~QCameraDevicePrivate()': the destructor:
    Python removes its C++ QCameraDevicePrivate by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QCameraDevicePrivate is created at the first use, not by
    'QCameraDevicePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QCameraDevicePrivate back gives a copy the ritual
    made for Python, in a new cute QCameraDevicePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QCameraDevice)
  def handle(device: QCameraDevice) -> Optional[QCameraDevicePrivate]:
    """
    Calls Qt's 'const QCameraDevicePrivate
    *QCameraDevicePrivate::handle(const QCameraDevice &device)'.

    Qt's own words: https://doc.qt.io/qt-6/qcameradeviceprivate.html#handle

    Parameters
    ----------

    device : QCameraDevice
      Passed on as a value: Qt reads the C++ QCameraDevice, which stays
      Python's own.

    Returns
    -------

    Optional[QCameraDevicePrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QCameraDevicePrivate *QCameraDevicePrivate::handle(const
    #      QCameraDevice &device)
    address = Rituals.callFrom(
        'QtMultimedia',
        'ritual_ZN20QCameraDevicePrivate6handleERK13QCameraDevice',
        CuteMixin._valueOf(device),
    )
    return QCameraDevicePrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCameraDevicePrivate'

  #  Qt's '~QCameraDevicePrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QCameraDevicePrivate behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN20QCameraDevicePrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCameraDevicePrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  id = Field()
  description = Field()
  isDefault = Field()
  position = Field()
  orientation = Field()
  photoResolutions = Field()
  videoFormats = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @id.GET
  def _getId(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QCameraDevicePrivate::id' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QCameraDevicePrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QByteArray QCameraDevicePrivate::id
    address = self.uglySide.call('ritual_get_20QCameraDevicePrivate2id')
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @description.GET
  def _getDescription(self) -> str:
    """
    Reads Qt's data member 'QString QCameraDevicePrivate::description'.
    """
    #  reads the data member QString QCameraDevicePrivate::description
    return self.uglySide.call(
        'ritual_get_20QCameraDevicePrivate11description',
    )

  @isDefault.GET
  def _getIsDefault(self) -> bool:
    """
    Reads Qt's data member 'bool QCameraDevicePrivate::isDefault'.
    """
    #  reads the data member bool QCameraDevicePrivate::isDefault
    return self.uglySide.call('ritual_get_20QCameraDevicePrivate9isDefault')

  @position.GET
  def _getPosition(self) -> QCameraDevice.Position:
    """
    Reads Qt's data member 'QCameraDevice::Position
    QCameraDevicePrivate::position'.
    """
    #  reads the data member QCameraDevice::Position
    #      QCameraDevicePrivate::position
    return QCameraDevice.Position(self.uglySide.call(
        'ritual_get_20QCameraDevicePrivate8position',
    ))

  @orientation.GET
  def _getOrientation(self) -> int:
    """
    Reads Qt's data member 'int QCameraDevicePrivate::orientation'.
    """
    #  reads the data member int QCameraDevicePrivate::orientation
    return self.uglySide.call(
        'ritual_get_20QCameraDevicePrivate11orientation',
    )

  @photoResolutions.GET
  def _getPhotoResolutions(self) -> QList[QSize]:
    """
    Reads Qt's data member 'QList<QSize>
    QCameraDevicePrivate::photoResolutions' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QCameraDevicePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QSize>
    #      QCameraDevicePrivate::photoResolutions
    address = self.uglySide.call(
        'ritual_get_20QCameraDevicePrivate16photoResolutions',
    )
    from ..QtCore import QSize
    return QList[QSize]._cuteInside(address, self)

  @videoFormats.GET
  def _getVideoFormats(self) -> QList[QCameraFormat]:
    """
    Reads Qt's data member 'QList<QCameraFormat>
    QCameraDevicePrivate::videoFormats' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QCameraDevicePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QCameraFormat>
    #      QCameraDevicePrivate::videoFormats
    address = self.uglySide.call(
        'ritual_get_20QCameraDevicePrivate12videoFormats',
    )
    from . import QCameraFormat
    return QList[QCameraFormat]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @id.SET
  def _setId(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QCameraDevicePrivate::id'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('id', value, QByteArray)
    #  writes the data member QByteArray QCameraDevicePrivate::id
    self.uglySide.call(
        'ritual_set_20QCameraDevicePrivate2id', self._valueOf(value),
    )

  @description.SET
  def _setDescription(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QCameraDevicePrivate::description'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('description', value, str)
    #  writes the data member QString QCameraDevicePrivate::description
    self.uglySide.call(
        'ritual_set_20QCameraDevicePrivate11description', value,
    )

  @isDefault.SET
  def _setIsDefault(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QCameraDevicePrivate::isDefault'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isDefault', value, bool)
    #  writes the data member bool QCameraDevicePrivate::isDefault
    self.uglySide.call('ritual_set_20QCameraDevicePrivate9isDefault', value)

  @position.SET
  def _setPosition(self, value: QCameraDevice.Position) -> None:
    """
    Writes Qt's data member 'QCameraDevice::Position
    QCameraDevicePrivate::position'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QCameraDevice.Position):
      raise TypeException('position', value, QCameraDevice.Position)
    #  writes the data member QCameraDevice::Position
    #      QCameraDevicePrivate::position
    self.uglySide.call(
        'ritual_set_20QCameraDevicePrivate8position', value.value,
    )

  @orientation.SET
  def _setOrientation(self, value: int) -> None:
    """
    Writes Qt's data member 'int QCameraDevicePrivate::orientation'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('orientation', value, int)
    #  writes the data member int QCameraDevicePrivate::orientation
    self.uglySide.call(
        'ritual_set_20QCameraDevicePrivate11orientation', value,
    )

  @photoResolutions.SET
  def _setPhotoResolutions(self, value: QList[QSize]) -> None:
    """
    Writes Qt's data member 'QList<QSize>
    QCameraDevicePrivate::photoResolutions'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if isinstance(value, (list, tuple)):
      value = QList[QSize](value)
    if not isinstance(value, QList[QSize]):
      raise TypeException('photoResolutions', value, QList[QSize])
    #  writes the data member QList<QSize>
    #      QCameraDevicePrivate::photoResolutions
    self.uglySide.call(
        'ritual_set_20QCameraDevicePrivate16photoResolutions',
        self._valueOf(value),
    )

  @videoFormats.SET
  def _setVideoFormats(self, value: QList[QCameraFormat]) -> None:
    """
    Writes Qt's data member 'QList<QCameraFormat>
    QCameraDevicePrivate::videoFormats'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QCameraFormat
    if isinstance(value, (list, tuple)):
      value = QList[QCameraFormat](value)
    if not isinstance(value, QList[QCameraFormat]):
      raise TypeException('videoFormats', value, QList[QCameraFormat])
    #  writes the data member QList<QCameraFormat>
    #      QCameraDevicePrivate::videoFormats
    self.uglySide.call(
        'ritual_set_20QCameraDevicePrivate12videoFormats',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QCameraDevicePrivate:
    """
    Gives a new QCameraDevicePrivate made by Qt's copy constructor: a C++
    QCameraDevicePrivate of its own, which Python owns, holding what this one
    holds.
    """
    return QCameraDevicePrivate(self)

  def __deepcopy__(self, memo: dict) -> QCameraDevicePrivate:
    """As '__copy__': C++ copies a QCameraDevicePrivate whole."""
    return QCameraDevicePrivate(self)

  @overload(THIS)
  def __eq__(self, other: QCameraDevicePrivate) -> bool:
    """
    Calls Qt's 'bool QCameraDevicePrivate::operator==(const
    QCameraDevicePrivate &other) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcameradeviceprivate.html#operator==

    Parameters
    ----------

    other : QCameraDevicePrivate
      Passed on as a value: Qt reads the C++ QCameraDevicePrivate, which
      stays Python's own.
    """
    #  bool QCameraDevicePrivate::operator==(const QCameraDevicePrivate
    #      &other) const
    return self.uglySide.call(
        'ritual_ZNK20QCameraDevicePrivateeqERKS_', self._valueOf(other),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QCameraDevicePrivate::QCameraDevicePrivate()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcameradeviceprivate.html#QCameraDevicePrivate
    """
    #  QCameraDevicePrivate::QCameraDevicePrivate()
    self._noteCreation(QCameraDevicePrivate, lambda: Rituals.callFrom(
        'QtMultimedia', 'ritual_ZN20QCameraDevicePrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QCameraDevicePrivate) -> None:
    """
    Notes what was given, for Qt's
    'QCameraDevicePrivate::QCameraDevicePrivate(const QCameraDevicePrivate
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcameradeviceprivate.html#QCameraDevicePrivate

    Parameters
    ----------

    other : QCameraDevicePrivate
      Passed on as a value: Qt reads the C++ QCameraDevicePrivate, which
      stays Python's own.
    """
    #  QCameraDevicePrivate::QCameraDevicePrivate(const QCameraDevicePrivate
    #      &other)
    self._noteCreation(QCameraDevicePrivate, lambda: Rituals.callFrom(
        'QtMultimedia', 'ritual_ZN20QCameraDevicePrivateC1ERKS_',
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

  def create(self) -> QCameraDevice:
    """
    Calls Qt's 'QCameraDevice QCameraDevicePrivate::create()'.

    Qt's own words: https://doc.qt.io/qt-6/qcameradeviceprivate.html#create

    Returns
    -------

    QCameraDevice
      A new cute QCameraDevice around the copy Qt gave back. Python owns it.
    """
    #  QCameraDevice QCameraDevicePrivate::create()
    address = self.uglySide.call('ritual_ZN20QCameraDevicePrivate6createEv')
    return QCameraDevice._cuteOwning(address)
