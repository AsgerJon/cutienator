"""
QNonContiguousByteDeviceThreadForwardImpl binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/6.12.0/QtNetwork/private/qhttpthreaddelegate_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QNonContiguousByteDeviceThreadForwardImpl to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..QtCore import QNonContiguousByteDevice

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

  from ..QtCore import QByteArray, QMetaObject
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']


class QNonContiguousByteDeviceThreadForwardImpl(QNonContiguousByteDevice):
  """
  The cute side of Qt's QNonContiguousByteDeviceThreadForwardImpl: a plain
  Python object standing in front of one C++
  QNonContiguousByteDeviceThreadForwardImpl.

  It is built on the cute 'QNonContiguousByteDevice', as Qt's
  QNonContiguousByteDeviceThreadForwardImpl is built on Qt's
  QNonContiguousByteDevice, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QNonContiguousByteDeviceThreadForwardImpl that has a
  ritual and that Python can call so far, 11 names in all: 'metaObject',
  'pos', 'readPointer', 'advanceReadPointer', 'atEnd', 'reset', 'size',
  'haveDataSlot', 'wantData', 'processedData', 'resetData'. None can be made
  from Python: one comes out of a function of another class that gives one
  back. The data members of Qt's QNonContiguousByteDeviceThreadForwardImpl
  that Python can read are attributes, 7 in all: 'wantDataPending',
  'm_amount', 'm_data', 'm_dataArray', 'm_atEnd', 'm_size', 'm_pos'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QNonContiguousByteDeviceThreadForwardImpl::qt_metacast(const
    char *a0)': one of Qt's own inner workings.
  - Qt's 'int
    QNonContiguousByteDeviceThreadForwardImpl::qt_metacall(QMetaObject::Call
    a0, int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QNonContiguousByteDeviceThreadForwardImpl::
    ~QNonContiguousByteDeviceThreadForwardImpl()': the destructor: Python
    never removes a C++ QNonContiguousByteDeviceThreadForwardImpl.
  - Qt's 'writes the data member char *
    QNonContiguousByteDeviceThreadForwardImpl::m_data': a data member of a
    type Python has no way to hand over yet.

  What has no ritual
  ------------------

  4 of the 18 functions Qt declares: 2 not a gap; 2 leans on
  'QNonContiguousByteDeviceThreadForwardImpl.

  What to expect
  --------------

  - The C++ QNonContiguousByteDeviceThreadForwardImpl is created at the first
    use, not by 'QNonContiguousByteDeviceThreadForwardImpl(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QNonContiguousByteDeviceThreadForwardImpl.
  - Qt tells when it has removed the C++
    QNonContiguousByteDeviceThreadForwardImpl. Every call on the cute object,
    and every use of it as an argument, then raises 'RuntimeError', and
    nothing reaches C++.
  - Each name of Qt's QNonContiguousByteDeviceThreadForwardImpl that has no
    cute function yet, '__init__', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QNonContiguousByteDeviceThreadForwardImpl'
  #  The signals Qt declares in QNonContiguousByteDeviceThreadForwardImpl, by
  #  name; 'MetaCute' makes each a 'Signal'.
  __qt_signals__ = ('wantData', 'processedData', 'resetData')

  #  A C++ QNonContiguousByteDeviceThreadForwardImpl Python makes is of a C++
  #  class of ours, in which Python can take functions over. This ritual
  #  hands one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QNonContiguousByteDeviceThreadForwardImpl'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QNonContiguousByteDeviceThreadForwardImpl, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  wantDataPending = Field()
  m_amount = Field()
  m_data = Field()
  m_dataArray = Field()
  m_atEnd = Field()
  m_size = Field()
  m_pos = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @wantDataPending.GET
  def _getWantDataPending(self) -> bool:
    """
    Reads Qt's data member 'bool
    QNonContiguousByteDeviceThreadForwardImpl::wantDataPending'.
    """
    #  reads the data member bool
    #      QNonContiguousByteDeviceThreadForwardImpl::wantDataPending
    return self.uglySide.call(
        'ritual_get_41QNonContiguousByteDeviceThreadForwardImpl15wantDataPe'
        'nding',
    )

  @m_amount.GET
  def _getM_amount(self) -> int:
    """
    Reads Qt's data member 'qint64
    QNonContiguousByteDeviceThreadForwardImpl::m_amount'.
    """
    #  reads the data member qint64
    #      QNonContiguousByteDeviceThreadForwardImpl::m_amount
    return self.uglySide.call(
        'ritual_get_41QNonContiguousByteDeviceThreadForwardImpl8m_amount',
    )

  @m_data.GET
  def _getM_data(self) -> Optional[int]:
    """
    Reads Qt's data member 'char *
    QNonContiguousByteDeviceThreadForwardImpl::m_data'.
    """
    #  reads the data member char *
    #      QNonContiguousByteDeviceThreadForwardImpl::m_data
    return self.uglySide.call(
        'ritual_get_41QNonContiguousByteDeviceThreadForwardImpl6m_data',
    )

  @m_dataArray.GET
  def _getM_dataArray(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    QNonContiguousByteDeviceThreadForwardImpl::m_dataArray' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QNonContiguousByteDeviceThreadForwardImpl. It keeps this object
    alive while it is held.
    """
    #  reads the data member QByteArray
    #      QNonContiguousByteDeviceThreadForwardImpl::m_dataArray
    address = self.uglySide.call(
        'ritual_get_41QNonContiguousByteDeviceThreadForwardImpl11m_dataArra'
        'y',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @m_atEnd.GET
  def _getM_atEnd(self) -> bool:
    """
    Reads Qt's data member 'bool
    QNonContiguousByteDeviceThreadForwardImpl::m_atEnd'.
    """
    #  reads the data member bool
    #      QNonContiguousByteDeviceThreadForwardImpl::m_atEnd
    return self.uglySide.call(
        'ritual_get_41QNonContiguousByteDeviceThreadForwardImpl7m_atEnd',
    )

  @m_size.GET
  def _getM_size(self) -> int:
    """
    Reads Qt's data member 'qint64
    QNonContiguousByteDeviceThreadForwardImpl::m_size'.
    """
    #  reads the data member qint64
    #      QNonContiguousByteDeviceThreadForwardImpl::m_size
    return self.uglySide.call(
        'ritual_get_41QNonContiguousByteDeviceThreadForwardImpl6m_size',
    )

  @m_pos.GET
  def _getM_pos(self) -> int:
    """
    Reads Qt's data member 'qint64
    QNonContiguousByteDeviceThreadForwardImpl::m_pos'.
    """
    #  reads the data member qint64
    #      QNonContiguousByteDeviceThreadForwardImpl::m_pos
    return self.uglySide.call(
        'ritual_get_41QNonContiguousByteDeviceThreadForwardImpl5m_pos',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject
    *QNonContiguousByteDeviceThreadForwardImpl::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnoncontiguousbytedevicethreadforwardimpl.html

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject
    #      *QNonContiguousByteDeviceThreadForwardImpl::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK41QNonContiguousByteDeviceThreadForwardImpl10metaObjectE'
        'v',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def pos(self) -> int:
    """
    Calls Qt's 'qint64 QNonContiguousByteDeviceThreadForwardImpl::pos()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnoncontiguousbytedevicethreadforwardimpl.html#pos
    """
    #  qint64 QNonContiguousByteDeviceThreadForwardImpl::pos() const
    ritual = 'ritual_ZNK41QNonContiguousByteDeviceThreadForwardImpl3posEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK41QNonContiguousByteDeviceThreadForwardImpl3posEv')
    return self.uglySide.call(ritual)

  def atEnd(self) -> bool:
    """
    Calls Qt's 'bool QNonContiguousByteDeviceThreadForwardImpl::atEnd()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnoncontiguousbytedevicethreadforwardimpl.html
    """
    #  bool QNonContiguousByteDeviceThreadForwardImpl::atEnd() const
    ritual = 'ritual_ZNK41QNonContiguousByteDeviceThreadForwardImpl5atEndEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK41QNonContiguousByteDeviceThreadForwardImpl5atEndE'
          'v')
    return self.uglySide.call(ritual)

  def size(self) -> int:
    """
    Calls Qt's 'qint64 QNonContiguousByteDeviceThreadForwardImpl::size()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnoncontiguousbytedevicethreadforwardimpl.html
    """
    #  qint64 QNonContiguousByteDeviceThreadForwardImpl::size() const
    ritual = 'ritual_ZNK41QNonContiguousByteDeviceThreadForwardImpl4sizeEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK41QNonContiguousByteDeviceThreadForwardImpl4sizeEv')
    return self.uglySide.call(ritual)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @wantDataPending.SET
  def _setWantDataPending(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QNonContiguousByteDeviceThreadForwardImpl::wantDataPending'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('wantDataPending', value, bool)
    #  writes the data member bool
    #      QNonContiguousByteDeviceThreadForwardImpl::wantDataPending
    self.uglySide.call(
        'ritual_set_41QNonContiguousByteDeviceThreadForwardImpl15wantDataPe'
        'nding',
        value,
    )

  @m_amount.SET
  def _setM_amount(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64
    QNonContiguousByteDeviceThreadForwardImpl::m_amount'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_amount', value, int)
    #  writes the data member qint64
    #      QNonContiguousByteDeviceThreadForwardImpl::m_amount
    self.uglySide.call(
        'ritual_set_41QNonContiguousByteDeviceThreadForwardImpl8m_amount',
        value,
    )

  @m_dataArray.SET
  def _setM_dataArray(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QNonContiguousByteDeviceThreadForwardImpl::m_dataArray'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('m_dataArray', value, QByteArray)
    #  writes the data member QByteArray
    #      QNonContiguousByteDeviceThreadForwardImpl::m_dataArray
    self.uglySide.call(
        'ritual_set_41QNonContiguousByteDeviceThreadForwardImpl11m_dataArra'
        'y',
        self._valueOf(value),
    )

  @m_atEnd.SET
  def _setM_atEnd(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QNonContiguousByteDeviceThreadForwardImpl::m_atEnd'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_atEnd', value, bool)
    #  writes the data member bool
    #      QNonContiguousByteDeviceThreadForwardImpl::m_atEnd
    self.uglySide.call(
        'ritual_set_41QNonContiguousByteDeviceThreadForwardImpl7m_atEnd',
        value,
    )

  @m_size.SET
  def _setM_size(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64
    QNonContiguousByteDeviceThreadForwardImpl::m_size'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_size', value, int)
    #  writes the data member qint64
    #      QNonContiguousByteDeviceThreadForwardImpl::m_size
    self.uglySide.call(
        'ritual_set_41QNonContiguousByteDeviceThreadForwardImpl6m_size',
        value,
    )

  @m_pos.SET
  def _setM_pos(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64
    QNonContiguousByteDeviceThreadForwardImpl::m_pos'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_pos', value, int)
    #  writes the data member qint64
    #      QNonContiguousByteDeviceThreadForwardImpl::m_pos
    self.uglySide.call(
        'ritual_set_41QNonContiguousByteDeviceThreadForwardImpl5m_pos',
        value,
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QNonContiguousByteDeviceThreadForwardImpl::
    QNonContiguousByteDeviceThreadForwardImpl(bool aE, qint64 s)': leans on
    'QNonContiguousByteDeviceThreadForwardImpl::qt_metacall(QMetaObject::
    Call, int, void**)', which Qt's source does not mark for use from outside
    Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QNonContiguousByteDeviceThreadForwardImpl.__init__' has no cute "
        "function yet. Qt's "
        "'QNonContiguousByteDeviceThreadForwardImpl::QNonContiguousByteDevic"
        "eThreadForwardImpl(bool aE, qint64 s)': leans on "
        "'QNonContiguousByteDeviceThreadForwardImpl::qt_metacall(QMetaObject"
        "::Call, int, void**)', which Qt's source does not mark for use "
        "from outside Qt and has no code for that could be taken.")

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

  @overload(int, int)
  def readPointer(
      self,
      maximumLength: int,
      len: int,
  ) -> Tuple[Optional[str], int]:
    """
    Calls Qt's 'const char
    *QNonContiguousByteDeviceThreadForwardImpl::readPointer(qint64
    maximumLength, qint64 &len)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnoncontiguousbytedevicethreadforwardimpl.html

    Parameters
    ----------

    maximumLength : int
      Passed on as it is.

    len : int
      Qt reads it and may change it: the number as Qt left it is given back
      after the result.

    Returns
    -------

    Tuple[Optional[str], int]
      The text Qt gave back. None when Qt gave back no text. Then what Qt
      left in 'len'.
    """
    #  const char
    #      *QNonContiguousByteDeviceThreadForwardImpl::readPointer(qint64
    #      maximumLength, qint64 &len)
    len = ctypes.c_longlong(len)
    chars = self.uglySide.call(
        'ritual_ZN41QNonContiguousByteDeviceThreadForwardImpl11readPointerE'
        'xRx',
        maximumLength, ctypes.addressof(len),
    )
    given = None if not chars else ctypes.string_at(chars).decode()
    return given, len.value

  @overload(int)
  def advanceReadPointer(self, a: int) -> bool:
    """
    Calls Qt's 'bool
    QNonContiguousByteDeviceThreadForwardImpl::advanceReadPointer(qint64 a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnoncontiguousbytedevicethreadforwardimpl.html

    Parameters
    ----------

    a : int
      Passed on as it is.
    """
    #  bool QNonContiguousByteDeviceThreadForwardImpl::advanceReadPointer(
    #      qint64 a)
    return self.uglySide.call(
        'ritual_ZN41QNonContiguousByteDeviceThreadForwardImpl18advanceReadP'
        'ointerEx',
        a,
    )

  def reset(self) -> bool:
    """
    Calls Qt's 'bool QNonContiguousByteDeviceThreadForwardImpl::reset()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnoncontiguousbytedevicethreadforwardimpl.html
    """
    #  bool QNonContiguousByteDeviceThreadForwardImpl::reset()
    return self.uglySide.call(
        'ritual_ZN41QNonContiguousByteDeviceThreadForwardImpl5resetEv',
    )

  @overload(int, QByteArray, bool, int)
  def haveDataSlot(
      self,
      pos: int,
      dataArray: QByteArray,
      dataAtEnd: bool,
      dataSize: int,
  ) -> None:
    """
    Calls Qt's 'void
    QNonContiguousByteDeviceThreadForwardImpl::haveDataSlot(qint64 pos, const
    QByteArray &dataArray, bool dataAtEnd, qint64 dataSize)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnoncontiguousbytedevicethreadforwardimpl.html

    Parameters
    ----------

    pos : int
      Passed on as it is.

    dataArray : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    dataAtEnd : bool
      Passed on as it is.

    dataSize : int
      Passed on as it is.
    """
    #  void QNonContiguousByteDeviceThreadForwardImpl::haveDataSlot(qint64
    #      pos, const QByteArray &dataArray, bool dataAtEnd, qint64 dataSize)
    self.uglySide.call(
        'ritual_ZN41QNonContiguousByteDeviceThreadForwardImpl12haveDataSlot'
        'ExRK10QByteArraybx',
        pos, self._valueOf(dataArray), dataAtEnd, dataSize,
    )

  @overload(int)
  def wantData(self, a0: int) -> None:
    """
    Calls Qt's 'void
    QNonContiguousByteDeviceThreadForwardImpl::wantData(qint64 a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnoncontiguousbytedevicethreadforwardimpl.html

    Parameters
    ----------

    a0 : int
      Passed on as it is.
    """
    #  void QNonContiguousByteDeviceThreadForwardImpl::wantData(qint64 a0)
    self.uglySide.call(
        'ritual_ZN41QNonContiguousByteDeviceThreadForwardImpl8wantDataEx',
        a0,
    )

  @overload(int, int)
  def processedData(self, pos: int, amount: int) -> None:
    """
    Calls Qt's 'void
    QNonContiguousByteDeviceThreadForwardImpl::processedData(qint64 pos,
    qint64 amount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnoncontiguousbytedevicethreadforwardimpl.html

    Parameters
    ----------

    pos : int
      Passed on as it is.

    amount : int
      Passed on as it is.
    """
    #  void QNonContiguousByteDeviceThreadForwardImpl::processedData(qint64
    #      pos, qint64 amount)
    self.uglySide.call(
        'ritual_ZN41QNonContiguousByteDeviceThreadForwardImpl13processedDat'
        'aExx',
        pos, amount,
    )

  def resetData(self) -> bool:
    """
    Calls Qt's 'void
    QNonContiguousByteDeviceThreadForwardImpl::resetData(bool *b)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnoncontiguousbytedevicethreadforwardimpl.html

    Returns
    -------

    bool
      What Qt left in 'b', in that order.
    """
    #  void QNonContiguousByteDeviceThreadForwardImpl::resetData(bool *b)
    b = ctypes.c_bool()
    self.uglySide.call(
        'ritual_ZN41QNonContiguousByteDeviceThreadForwardImpl9resetDataEPb',
        ctypes.addressof(b),
    )
    return b.value
