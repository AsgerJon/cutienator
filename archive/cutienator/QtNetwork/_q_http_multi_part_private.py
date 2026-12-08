"""
QHttpMultiPartPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/6.12.0/QtNetwork/private/qhttpmultipart_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QHttpMultiPartPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin
from ..occult import Rituals
from ..QtCore import QList, QObjectPrivate
from . import QHttpMultiPart

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QHttpMultiPartPrivate(QObjectPrivate):
  """
  The cute side of Qt's QHttpMultiPartPrivate: a plain Python object standing
  in front of one C++ QHttpMultiPartPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QHttpMultiPartPrivate is
  built on Qt's QObjectPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QHttpMultiPartPrivate that has a ritual and that
  Python can call so far, 1 name in all: 'get'. It can be made from Python,
  in 1 way; see '__init__'. The data members of Qt's QHttpMultiPartPrivate
  that Python can read are attributes, 4 in all: 'parts', 'boundary',
  'contentType', 'device'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QHttpMultiPartPrivate::~QHttpMultiPartPrivate()': the destructor:
    Python never removes a C++ QHttpMultiPartPrivate.
  - Qt's 'const QHttpMultiPartPrivate *QHttpMultiPartPrivate::get(const
    QHttpMultiPart *message)': takes in Python what 'QHttpMultiPartPrivate
    *QHttpMultiPartPrivate::get(QHttpMultiPart *message)' takes.

  What to expect
  --------------

  - The C++ QHttpMultiPartPrivate is created at the first use, not by
    'QHttpMultiPartPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QHttpMultiPartPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QHttpMultiPart)
  @overload(NoneType)
  def get(
      message: Optional[QHttpMultiPart],
  ) -> Optional[QHttpMultiPartPrivate]:
    """
    Calls Qt's 'QHttpMultiPartPrivate
    *QHttpMultiPartPrivate::get(QHttpMultiPart *message)'.

    Qt's own words: https://doc.qt.io/qt-6/qhttpmultipartprivate.html#get

    Parameters
    ----------

    message : Optional[QHttpMultiPart]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QHttpMultiPartPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QHttpMultiPartPrivate *QHttpMultiPartPrivate::get(QHttpMultiPart
    #      *message)
    address = Rituals.callFrom(
        'QtNetwork',
        'ritual_ZN21QHttpMultiPartPrivate3getEP14QHttpMultiPart',
        CuteMixin._addressOf(message),
    )
    return QHttpMultiPartPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QHttpMultiPartPrivate'

  #  A C++ QHttpMultiPartPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QHttpMultiPartPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QHttpMultiPartPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  parts = Field()
  boundary = Field()
  contentType = Field()
  device = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @parts.GET
  def _getParts(self) -> QList[QHttpPart]:
    """
    Reads Qt's data member 'QList<QHttpPart> QHttpMultiPartPrivate::parts' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QHttpMultiPartPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QList<QHttpPart> QHttpMultiPartPrivate::parts
    address = self.uglySide.call('ritual_get_21QHttpMultiPartPrivate5parts')
    from . import QHttpPart
    return QList[QHttpPart]._cuteInside(address, self)

  @boundary.GET
  def _getBoundary(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QHttpMultiPartPrivate::boundary' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QHttpMultiPartPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QByteArray QHttpMultiPartPrivate::boundary
    address = self.uglySide.call(
        'ritual_get_21QHttpMultiPartPrivate8boundary',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @contentType.GET
  def _getContentType(self) -> QHttpMultiPart.ContentType:
    """
    Reads Qt's data member 'QHttpMultiPart::ContentType
    QHttpMultiPartPrivate::contentType'.
    """
    #  reads the data member QHttpMultiPart::ContentType
    #      QHttpMultiPartPrivate::contentType
    return QHttpMultiPart.ContentType(self.uglySide.call(
        'ritual_get_21QHttpMultiPartPrivate11contentType',
    ))

  @device.GET
  def _getDevice(self) -> Optional[QHttpMultiPartIODevice]:
    """
    Reads Qt's data member 'QHttpMultiPartIODevice *
    QHttpMultiPartPrivate::device'.
    """
    #  reads the data member QHttpMultiPartIODevice *
    #      QHttpMultiPartPrivate::device
    address = self.uglySide.call('ritual_get_21QHttpMultiPartPrivate6device')
    from . import QHttpMultiPartIODevice
    return QHttpMultiPartIODevice._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @parts.SET
  def _setParts(self, value: QList[QHttpPart]) -> None:
    """
    Writes Qt's data member 'QList<QHttpPart> QHttpMultiPartPrivate::parts'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QHttpPart
    if isinstance(value, (list, tuple)):
      value = QList[QHttpPart](value)
    if not isinstance(value, QList[QHttpPart]):
      raise TypeException('parts', value, QList[QHttpPart])
    #  writes the data member QList<QHttpPart> QHttpMultiPartPrivate::parts
    self.uglySide.call(
        'ritual_set_21QHttpMultiPartPrivate5parts', self._valueOf(value),
    )

  @boundary.SET
  def _setBoundary(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QHttpMultiPartPrivate::boundary'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('boundary', value, QByteArray)
    #  writes the data member QByteArray QHttpMultiPartPrivate::boundary
    self.uglySide.call(
        'ritual_set_21QHttpMultiPartPrivate8boundary', self._valueOf(value),
    )

  @contentType.SET
  def _setContentType(self, value: QHttpMultiPart.ContentType) -> None:
    """
    Writes Qt's data member 'QHttpMultiPart::ContentType
    QHttpMultiPartPrivate::contentType'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QHttpMultiPart.ContentType):
      raise TypeException('contentType', value, QHttpMultiPart.ContentType)
    #  writes the data member QHttpMultiPart::ContentType
    #      QHttpMultiPartPrivate::contentType
    self.uglySide.call(
        'ritual_set_21QHttpMultiPartPrivate11contentType', value.value,
    )

  @device.SET
  def _setDevice(self, value: QHttpMultiPartIODevice) -> None:
    """
    Writes Qt's data member 'QHttpMultiPartIODevice *
    QHttpMultiPartPrivate::device'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QHttpMultiPartIODevice
    if not isinstance(value, (QHttpMultiPartIODevice, NoneType)):
      raise TypeException('device', value, QHttpMultiPartIODevice, NoneType)
    #  writes the data member QHttpMultiPartIODevice *
    #      QHttpMultiPartPrivate::device
    self.uglySide.call(
        'ritual_set_21QHttpMultiPartPrivate6device', self._addressOf(value),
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
    Notes what was given, for Qt's
    'QHttpMultiPartPrivate::QHttpMultiPartPrivate()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpmultipartprivate.html#QHttpMultiPartPrivate
    """
    #  QHttpMultiPartPrivate::QHttpMultiPartPrivate()
    self._noteCreation(QHttpMultiPartPrivate, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN21QHttpMultiPartPrivateC1Ev',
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
