"""
QColorTrcLut binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qcolortrclut_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QColorTrcLut to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QColorTransferFunction, QColorTransferGenericFunction
  from . import QColorTransferTable, QColorTrc, QRgba64
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QColorTransferFunction = WAIT['QColorTransferFunction']
  QColorTransferGenericFunction = WAIT['QColorTransferGenericFunction']
  QColorTransferTable = WAIT['QColorTransferTable']
  QColorTrc = WAIT['QColorTrc']
  QRgba64 = WAIT['QRgba64']


class QColorTrcLut(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QColorTrcLut: a plain Python object standing in front
  of one C++ QColorTrcLut.

  What exists
  -----------

  Every function of Qt's QColorTrcLut that has a ritual and that Python can
  call so far, 17 names in all: 'fromGamma', 'fromTrc', 'setFromGamma',
  'setFromTransferFunction', 'setFromTransferTable',
  'setFromTransferGenericFunction', 'setFromTrc', 'toLinear64', 'toLinear',
  'u8ToLinearF32', 'u16ToLinearF32', 'fromLinear64', 'fromLinear',
  'u8FromLinearF32', 'u16FromLinearF32', 'create', 'convertWithTable'. It can
  be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QColorTrcLut that Python can read are attributes, 1 in all:
  'm_unclampedToLinear'; see the section 'NAMESPACE'.

  What has no ritual
  ------------------

  1 of the 24 functions Qt declares: 1 forbidden.

  What to expect
  --------------

  - The C++ QColorTrcLut is created at the first use, not by
    'QColorTrcLut(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QColorTrcLut.
  """

  #  The enums Qt writes inside QColorTrcLut, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class Direction(CuteNum):
    """
    The enum 'QColorTrcLut::Direction' of Qt, with the 3 names Qt gives in
    it.
    """

    ToLinear = Kee[int](1)
    FromLinear = Kee[int](2)
    BiLinear = Kee[int](3)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(float)
  @overload(float, Direction)
  def fromGamma(
      gamma: float,
      dir: Direction = Direction.BiLinear,
  ) -> Optional[QColorTrcLut]:
    """
    Calls Qt's 'std::shared_ptr<QColorTrcLut> QColorTrcLut::fromGamma(float
    gamma, Direction dir)'.

    Qt's own words: https://doc.qt.io/qt-6/qcolortrclut.html#fromGamma

    Parameters
    ----------

    gamma : float
      Passed on as it is.

    dir : Direction
      Passed on as its number. May be left out, as in Qt: it is then
      Direction.BiLinear.

    Returns
    -------

    Optional[QColorTrcLut]
      The cute object the std::shared_ptr<QColorTrcLut> Qt gave back points
      at, which holds a copy of it, so the object lives as long as Python
      holds it; None when it points at none.
    """
    #  std::shared_ptr<QColorTrcLut> QColorTrcLut::fromGamma(float gamma,
    #      Direction dir)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN12QColorTrcLut9fromGammaEfNS_9DirectionE',
        gamma, dir.value,
    )
    return QColorTrcLut._cuteShared(
        address,
        'QtGui',
        'QColorTrcLut__ssp_QColorTrcLut')

  @staticmethod
  @overload(QColorTrc)
  @overload(QColorTrc, Direction)
  def fromTrc(
      trc: QColorTrc,
      dir: Direction = Direction.BiLinear,
  ) -> Optional[QColorTrcLut]:
    """
    Calls Qt's 'std::shared_ptr<QColorTrcLut> QColorTrcLut::fromTrc(const
    QColorTrc &trc, Direction dir)'.

    Qt's own words: https://doc.qt.io/qt-6/qcolortrclut.html#fromTrc

    Parameters
    ----------

    trc : QColorTrc
      Passed on as a value: Qt reads the C++ QColorTrc, which stays Python's
      own.

    dir : Direction
      Passed on as its number. May be left out, as in Qt: it is then
      Direction.BiLinear.

    Returns
    -------

    Optional[QColorTrcLut]
      The cute object the std::shared_ptr<QColorTrcLut> Qt gave back points
      at, which holds a copy of it, so the object lives as long as Python
      holds it; None when it points at none.
    """
    #  std::shared_ptr<QColorTrcLut> QColorTrcLut::fromTrc(const QColorTrc
    #      &trc, Direction dir)
    address = Rituals.callFrom(
        'QtGui',
        'ritual_ZN12QColorTrcLut7fromTrcERK9QColorTrcNS_9DirectionE',
        CuteMixin._valueOf(trc), dir.value,
    )
    return QColorTrcLut._cuteShared(
        address,
        'QtGui',
        'QColorTrcLut__ssp_QColorTrcLut')

  @staticmethod
  def create() -> Optional[QColorTrcLut]:
    """
    Calls Qt's 'std::shared_ptr<QColorTrcLut> QColorTrcLut::create()'.

    Qt's own words: https://doc.qt.io/qt-6/qcolortrclut.html#create

    Returns
    -------

    Optional[QColorTrcLut]
      The cute object the std::shared_ptr<QColorTrcLut> Qt gave back points
      at, which holds a copy of it, so the object lives as long as Python
      holds it; None when it points at none.
    """
    #  std::shared_ptr<QColorTrcLut> QColorTrcLut::create()
    address = Rituals.callFrom('QtGui', 'ritual_ZN12QColorTrcLut6createEv')
    return QColorTrcLut._cuteShared(
        address,
        'QtGui',
        'QColorTrcLut__ssp_QColorTrcLut')

  @staticmethod
  @overload(int, object)
  def convertWithTable(rgb32: int, table: object) -> int:
    """
    Calls Qt's 'QRgb QColorTrcLut::convertWithTable(QRgb rgb32, const ushort
    *table)'.

    Qt's own words: https://doc.qt.io/qt-6/qcolortrclut.html#convertWithTable

    Parameters
    ----------

    rgb32 : int
      Passed on as it is.

    table : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  QRgb QColorTrcLut::convertWithTable(QRgb rgb32, const ushort *table)
    table = CuteMixin._memoryOf(table, ctypes.c_ushort, False)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZN12QColorTrcLut16convertWithTableEjPKt',
        rgb32, table[0],
    )

  @staticmethod
  @overload(QRgba64, object)
  def convertWithTable(rgb64: QRgba64, table: object) -> QRgba64:
    """
    Calls Qt's 'QRgba64 QColorTrcLut::convertWithTable(QRgba64 rgb64, const
    ushort *table)'.

    Qt's own words: https://doc.qt.io/qt-6/qcolortrclut.html#convertWithTable

    Parameters
    ----------

    rgb64 : QRgba64
      Passed on as a value: Qt reads the C++ QRgba64, which stays Python's
      own.

    table : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.

    Returns
    -------

    QRgba64
      A new cute QRgba64 around the copy Qt gave back. Python owns it.
    """
    #  QRgba64 QColorTrcLut::convertWithTable(QRgba64 rgb64, const ushort
    #      *table)
    table = CuteMixin._memoryOf(table, ctypes.c_ushort, False)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN12QColorTrcLut16convertWithTableE7QRgba64PKt',
        CuteMixin._valueOf(rgb64), table[0],
    )
    from . import QRgba64
    return QRgba64._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QColorTrcLut'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QColorTrcLut, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_unclampedToLinear = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_unclampedToLinear.GET
  def _getM_unclampedToLinear(self) -> int:
    """
    Reads Qt's data member 'ushort QColorTrcLut::m_unclampedToLinear'.
    """
    #  reads the data member ushort QColorTrcLut::m_unclampedToLinear
    return self.uglySide.call(
        'ritual_get_12QColorTrcLut19m_unclampedToLinear',
    )

  @overload(int)
  def toLinear64(self, rgb32: int) -> QRgba64:
    """
    Calls Qt's 'QRgba64 QColorTrcLut::toLinear64(QRgb rgb32) const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolortrclut.html#toLinear64

    Parameters
    ----------

    rgb32 : int
      Passed on as it is.

    Returns
    -------

    QRgba64
      A new cute QRgba64 around the copy Qt gave back. Python owns it.
    """
    #  QRgba64 QColorTrcLut::toLinear64(QRgb rgb32) const
    address = self.uglySide.call(
        'ritual_ZNK12QColorTrcLut10toLinear64Ej', rgb32,
    )
    from . import QRgba64
    return QRgba64._cuteOwning(address)

  @overload(int)
  def toLinear(self, rgb32: int) -> int:
    """
    Calls Qt's 'QRgb QColorTrcLut::toLinear(QRgb rgb32) const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolortrclut.html#toLinear

    Parameters
    ----------

    rgb32 : int
      Passed on as it is.
    """
    #  QRgb QColorTrcLut::toLinear(QRgb rgb32) const
    return self.uglySide.call('ritual_ZNK12QColorTrcLut8toLinearEj', rgb32)

  @overload(QRgba64)
  def toLinear(self, rgb64: QRgba64) -> QRgba64:
    """
    Calls Qt's 'QRgba64 QColorTrcLut::toLinear(QRgba64 rgb64) const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolortrclut.html#toLinear

    Parameters
    ----------

    rgb64 : QRgba64
      Passed on as a value: Qt reads the C++ QRgba64, which stays Python's
      own.

    Returns
    -------

    QRgba64
      A new cute QRgba64 around the copy Qt gave back. Python owns it.
    """
    #  QRgba64 QColorTrcLut::toLinear(QRgba64 rgb64) const
    address = self.uglySide.call(
        'ritual_ZNK12QColorTrcLut8toLinearE7QRgba64', self._valueOf(rgb64),
    )
    from . import QRgba64
    return QRgba64._cuteOwning(address)

  @overload(float)
  def toLinear(self, f: float) -> float:
    """
    Calls Qt's 'float QColorTrcLut::toLinear(float f) const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolortrclut.html#toLinear

    Parameters
    ----------

    f : float
      Passed on as it is.
    """
    #  float QColorTrcLut::toLinear(float f) const
    return self.uglySide.call('ritual_ZNK12QColorTrcLut8toLinearEf', f)

  @overload(int)
  def u8ToLinearF32(self, c: int) -> float:
    """
    Calls Qt's 'float QColorTrcLut::u8ToLinearF32(int c) const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolortrclut.html#u8ToLinearF32

    Parameters
    ----------

    c : int
      Passed on as it is.
    """
    #  float QColorTrcLut::u8ToLinearF32(int c) const
    return self.uglySide.call('ritual_ZNK12QColorTrcLut13u8ToLinearF32Ei', c)

  @overload(int)
  def u16ToLinearF32(self, c: int) -> float:
    """
    Calls Qt's 'float QColorTrcLut::u16ToLinearF32(int c) const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolortrclut.html#u16ToLinearF32

    Parameters
    ----------

    c : int
      Passed on as it is.
    """
    #  float QColorTrcLut::u16ToLinearF32(int c) const
    return self.uglySide.call(
        'ritual_ZNK12QColorTrcLut14u16ToLinearF32Ei', c,
    )

  @overload(QRgba64)
  def fromLinear64(self, rgb64: QRgba64) -> int:
    """
    Calls Qt's 'QRgb QColorTrcLut::fromLinear64(QRgba64 rgb64) const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolortrclut.html#fromLinear64

    Parameters
    ----------

    rgb64 : QRgba64
      Passed on as a value: Qt reads the C++ QRgba64, which stays Python's
      own.
    """
    #  QRgb QColorTrcLut::fromLinear64(QRgba64 rgb64) const
    return self.uglySide.call(
        'ritual_ZNK12QColorTrcLut12fromLinear64E7QRgba64',
        self._valueOf(rgb64),
    )

  @overload(int)
  def fromLinear(self, rgb32: int) -> int:
    """
    Calls Qt's 'QRgb QColorTrcLut::fromLinear(QRgb rgb32) const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolortrclut.html#fromLinear

    Parameters
    ----------

    rgb32 : int
      Passed on as it is.
    """
    #  QRgb QColorTrcLut::fromLinear(QRgb rgb32) const
    return self.uglySide.call(
        'ritual_ZNK12QColorTrcLut10fromLinearEj', rgb32,
    )

  @overload(QRgba64)
  def fromLinear(self, rgb64: QRgba64) -> QRgba64:
    """
    Calls Qt's 'QRgba64 QColorTrcLut::fromLinear(QRgba64 rgb64) const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolortrclut.html#fromLinear

    Parameters
    ----------

    rgb64 : QRgba64
      Passed on as a value: Qt reads the C++ QRgba64, which stays Python's
      own.

    Returns
    -------

    QRgba64
      A new cute QRgba64 around the copy Qt gave back. Python owns it.
    """
    #  QRgba64 QColorTrcLut::fromLinear(QRgba64 rgb64) const
    address = self.uglySide.call(
        'ritual_ZNK12QColorTrcLut10fromLinearE7QRgba64',
        self._valueOf(rgb64),
    )
    from . import QRgba64
    return QRgba64._cuteOwning(address)

  @overload(float)
  def fromLinear(self, f: float) -> float:
    """
    Calls Qt's 'float QColorTrcLut::fromLinear(float f) const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolortrclut.html#fromLinear

    Parameters
    ----------

    f : float
      Passed on as it is.
    """
    #  float QColorTrcLut::fromLinear(float f) const
    return self.uglySide.call('ritual_ZNK12QColorTrcLut10fromLinearEf', f)

  @overload(float)
  def u8FromLinearF32(self, f: float) -> int:
    """
    Calls Qt's 'int QColorTrcLut::u8FromLinearF32(float f) const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolortrclut.html#u8FromLinearF32

    Parameters
    ----------

    f : float
      Passed on as it is.
    """
    #  int QColorTrcLut::u8FromLinearF32(float f) const
    return self.uglySide.call(
        'ritual_ZNK12QColorTrcLut15u8FromLinearF32Ef', f,
    )

  @overload(float)
  def u16FromLinearF32(self, f: float) -> int:
    """
    Calls Qt's 'int QColorTrcLut::u16FromLinearF32(float f) const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolortrclut.html#u16FromLinearF32

    Parameters
    ----------

    f : float
      Passed on as it is.
    """
    #  int QColorTrcLut::u16FromLinearF32(float f) const
    return self.uglySide.call(
        'ritual_ZNK12QColorTrcLut16u16FromLinearF32Ef', f,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_unclampedToLinear.SET
  def _setM_unclampedToLinear(self, value: int) -> None:
    """
    Writes Qt's data member 'ushort QColorTrcLut::m_unclampedToLinear'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_unclampedToLinear', value, int)
    #  writes the data member ushort QColorTrcLut::m_unclampedToLinear
    self.uglySide.call(
        'ritual_set_12QColorTrcLut19m_unclampedToLinear', value,
    )

  @overload(float)
  @overload(float, Direction)
  def setFromGamma(
      self,
      gamma: float,
      dir: Direction = Direction.BiLinear,
  ) -> None:
    """
    Calls Qt's 'void QColorTrcLut::setFromGamma(float gamma, Direction dir)'.

    Qt's own words: https://doc.qt.io/qt-6/qcolortrclut.html#setFromGamma

    Parameters
    ----------

    gamma : float
      Passed on as it is.

    dir : Direction
      Passed on as its number. May be left out, as in Qt: it is then
      Direction.BiLinear.
    """
    #  void QColorTrcLut::setFromGamma(float gamma, Direction dir)
    self.uglySide.call(
        'ritual_ZN12QColorTrcLut12setFromGammaEfNS_9DirectionE',
        gamma, dir.value,
    )

  @overload(QColorTransferFunction)
  @overload(QColorTransferFunction, Direction)
  def setFromTransferFunction(
      self,
      transFn: QColorTransferFunction,
      dir: Direction = Direction.BiLinear,
  ) -> None:
    """
    Calls Qt's 'void QColorTrcLut::setFromTransferFunction(const
    QColorTransferFunction &transFn, Direction dir)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolortrclut.html#setFromTransferFunction

    Parameters
    ----------

    transFn : QColorTransferFunction
      Passed on as a value: Qt reads the C++ QColorTransferFunction, which
      stays Python's own.

    dir : Direction
      Passed on as its number. May be left out, as in Qt: it is then
      Direction.BiLinear.
    """
    #  void QColorTrcLut::setFromTransferFunction(const
    #      QColorTransferFunction &transFn, Direction dir)
    self.uglySide.call(
        'ritual_ZN12QColorTrcLut23setFromTransferFunctionERK22QColorTransfe'
        'rFunctionNS_9DirectionE',
        self._valueOf(transFn), dir.value,
    )

  @overload(QColorTransferTable)
  @overload(QColorTransferTable, Direction)
  def setFromTransferTable(
      self,
      transTable: QColorTransferTable,
      dir: Direction = Direction.BiLinear,
  ) -> None:
    """
    Calls Qt's 'void QColorTrcLut::setFromTransferTable(const
    QColorTransferTable &transTable, Direction dir)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolortrclut.html#setFromTransferTable

    Parameters
    ----------

    transTable : QColorTransferTable
      Passed on as a value: Qt reads the C++ QColorTransferTable, which stays
      Python's own.

    dir : Direction
      Passed on as its number. May be left out, as in Qt: it is then
      Direction.BiLinear.
    """
    #  void QColorTrcLut::setFromTransferTable(const QColorTransferTable
    #      &transTable, Direction dir)
    self.uglySide.call(
        'ritual_ZN12QColorTrcLut20setFromTransferTableERK19QColorTransferTa'
        'bleNS_9DirectionE',
        self._valueOf(transTable), dir.value,
    )

  @overload(QColorTransferGenericFunction, Direction)
  def setFromTransferGenericFunction(
      self,
      transfn: QColorTransferGenericFunction,
      dir: Direction,
  ) -> None:
    """
    Calls Qt's 'void QColorTrcLut::setFromTransferGenericFunction(const
    QColorTransferGenericFunction &transfn, Direction dir)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolortrclut.html#setFromTransferGenericFunction

    Parameters
    ----------

    transfn : QColorTransferGenericFunction
      Passed on as a value: Qt reads the C++ QColorTransferGenericFunction,
      which stays Python's own.

    dir : Direction
      Passed on as its number.
    """
    #  void QColorTrcLut::setFromTransferGenericFunction(const
    #      QColorTransferGenericFunction &transfn, Direction dir)
    self.uglySide.call(
        'ritual_ZN12QColorTrcLut30setFromTransferGenericFunctionERK29QColor'
        'TransferGenericFunctionNS_9DirectionE',
        self._valueOf(transfn), dir.value,
    )

  @overload(QColorTrc, Direction)
  def setFromTrc(self, trc: QColorTrc, dir: Direction) -> None:
    """
    Calls Qt's 'void QColorTrcLut::setFromTrc(const QColorTrc &trc, Direction
    dir)'.

    Qt's own words: https://doc.qt.io/qt-6/qcolortrclut.html#setFromTrc

    Parameters
    ----------

    trc : QColorTrc
      Passed on as a value: Qt reads the C++ QColorTrc, which stays Python's
      own.

    dir : Direction
      Passed on as its number.
    """
    #  void QColorTrcLut::setFromTrc(const QColorTrc &trc, Direction dir)
    self.uglySide.call(
        'ritual_ZN12QColorTrcLut10setFromTrcERK9QColorTrcNS_9DirectionE',
        self._valueOf(trc), dir.value,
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
    Notes what was given, for Qt's 'QColorTrcLut::QColorTrcLut()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qcolortrclut.html#QColorTrcLut
    """
    #  QColorTrcLut::QColorTrcLut()
    self._noteCreation(QColorTrcLut, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN12QColorTrcLutC1Ev',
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
