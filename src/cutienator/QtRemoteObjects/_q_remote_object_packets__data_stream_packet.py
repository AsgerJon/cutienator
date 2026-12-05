"""
QRemoteObjectPackets::DataStreamPacket binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtRemoteObjects/6.12.0/QtRemoteObjects/private/qremoteobjectpacket_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QRemoteObjectPackets::DataStreamPacket to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtCore import QDataStream

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QByteArray


class DataStreamPacket(QDataStream):
  """
  The cute side of Qt's QRemoteObjectPackets::DataStreamPacket: a plain
  Python object standing in front of one C++
  QRemoteObjectPackets::DataStreamPacket.

  It is built on the cute 'QDataStream', as Qt's
  QRemoteObjectPackets::DataStreamPacket is built on Qt's QDataStream, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's QRemoteObjectPackets::DataStreamPacket that has a
  ritual and that Python can call so far, 4 names in all: 'setId',
  'finishPacket', 'payload', 'reset'. It can be made from Python, in 1 way;
  see '__init__'. The data members of Qt's
  QRemoteObjectPackets::DataStreamPacket that Python can read are attributes,
  3 in all: 'array', 'baseAddress', 'size'; see the section 'NAMESPACE'.

  What has no ritual
  ------------------

  2 of the 7 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QRemoteObjectPackets::DataStreamPacket is created at the first
    use, not by 'QRemoteObjectPackets::DataStreamPacket(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QRemoteObjectPackets::DataStreamPacket.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRemoteObjectPackets::DataStreamPacket'

  #  What C++ makes a QRemoteObjectPackets::DataStreamPacket of, unasked,
  #  where a QRemoteObjectPackets::DataStreamPacket is taken: the one
  #  argument of each constructor Qt does not declare 'explicit'. A call
  #  given one of these where a QRemoteObjectPackets::DataStreamPacket is
  #  taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('int',)

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QRemoteObjectPackets::DataStreamPacket, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  array = Field()
  baseAddress = Field()
  size = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @array.GET
  def _getArray(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    QRemoteObjectPackets::DataStreamPacket::array' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QRemoteObjectPackets::DataStreamPacket. It keeps this object alive while
    it is held.
    """
    #  reads the data member QByteArray
    #      QRemoteObjectPackets::DataStreamPacket::array
    address = self.uglySide.call(
        'ritual_get_20QRemoteObjectPackets16DataStreamPacket5array',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @baseAddress.GET
  def _getBaseAddress(self) -> int:
    """
    Reads Qt's data member 'int
    QRemoteObjectPackets::DataStreamPacket::baseAddress'.
    """
    #  reads the data member int
    #      QRemoteObjectPackets::DataStreamPacket::baseAddress
    return self.uglySide.call(
        'ritual_get_20QRemoteObjectPackets16DataStreamPacket11baseAddress',
    )

  @size.GET
  def _getSize(self) -> int:
    """
    Reads Qt's data member 'int
    QRemoteObjectPackets::DataStreamPacket::size'.
    """
    #  reads the data member int QRemoteObjectPackets::DataStreamPacket::size
    return self.uglySide.call(
        'ritual_get_20QRemoteObjectPackets16DataStreamPacket4size',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @array.SET
  def _setArray(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QRemoteObjectPackets::DataStreamPacket::array'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('array', value, QByteArray)
    #  writes the data member QByteArray
    #      QRemoteObjectPackets::DataStreamPacket::array
    self.uglySide.call(
        'ritual_set_20QRemoteObjectPackets16DataStreamPacket5array',
        self._valueOf(value),
    )

  @baseAddress.SET
  def _setBaseAddress(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QRemoteObjectPackets::DataStreamPacket::baseAddress'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('baseAddress', value, int)
    #  writes the data member int
    #      QRemoteObjectPackets::DataStreamPacket::baseAddress
    self.uglySide.call(
        'ritual_set_20QRemoteObjectPackets16DataStreamPacket11baseAddress',
        value,
    )

  @size.SET
  def _setSize(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QRemoteObjectPackets::DataStreamPacket::size'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('size', value, int)
    #  writes the data member int
    #      QRemoteObjectPackets::DataStreamPacket::size
    self.uglySide.call(
        'ritual_set_20QRemoteObjectPackets16DataStreamPacket4size', value,
    )

  @overload(int)
  def setId(self, id: int) -> None:
    """
    Calls Qt's 'void QRemoteObjectPackets::DataStreamPacket::setId(quint16
    id)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectpackets-datastreampacket.html#setId

    Parameters
    ----------

    id : int
      Passed on as it is.
    """
    #  void QRemoteObjectPackets::DataStreamPacket::setId(quint16 id)
    self.uglySide.call(
        'ritual_ZN20QRemoteObjectPackets16DataStreamPacket5setIdEt', id,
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
  @overload(int)
  def __init__(self, id: int = 6) -> None:
    """
    Notes what was given, for Qt's
    'QRemoteObjectPackets::DataStreamPacket::DataStreamPacket(quint16 id)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectpackets-datastreampacket.html

    Parameters
    ----------

    id : int
      Passed on as it is. May be left out, as in Qt: it is then 6.
    """
    #  QRemoteObjectPackets::DataStreamPacket::DataStreamPacket(quint16 id)
    self._noteCreation(DataStreamPacket, lambda: Rituals.callFrom(
        'QtRemoteObjects',
        'ritual_ZN20QRemoteObjectPackets16DataStreamPacketC1Et',
        id,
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

  def finishPacket(self) -> None:
    """
    Calls Qt's 'void QRemoteObjectPackets::DataStreamPacket::finishPacket()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectpackets-datastreampacket.html
    """
    #  void QRemoteObjectPackets::DataStreamPacket::finishPacket()
    self.uglySide.call(
        'ritual_ZN20QRemoteObjectPackets16DataStreamPacket12finishPacketEv',
    )

  def payload(self) -> QByteArray:
    """
    Calls Qt's 'const QByteArray
    &QRemoteObjectPackets::DataStreamPacket::payload()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectpackets-datastreampacket.html#payload

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  const QByteArray &QRemoteObjectPackets::DataStreamPacket::payload()
    address = self.uglySide.call(
        'ritual_ZN20QRemoteObjectPackets16DataStreamPacket7payloadEv',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  def reset(self) -> None:
    """
    Calls Qt's 'void QRemoteObjectPackets::DataStreamPacket::reset()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectpackets-datastreampacket.html#reset
    """
    #  void QRemoteObjectPackets::DataStreamPacket::reset()
    self.uglySide.call(
        'ritual_ZN20QRemoteObjectPackets16DataStreamPacket5resetEv',
    )
