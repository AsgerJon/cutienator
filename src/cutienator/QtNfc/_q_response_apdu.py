"""
QResponseApdu binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNfc/6.12.0/QtNfc/private/qapduutils_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QResponseApdu to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']


class QResponseApdu(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QResponseApdu: a plain Python object standing in
  front of one C++ QResponseApdu.

  C++ hands a QResponseApdu around as a copy, so every C++ QResponseApdu
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QResponseApdu that has a ritual and that Python can
  call so far, 3 names in all: 'data', 'status', 'isOk'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's QResponseApdu
  that Python can read are attributes, 2 in all: 'm_data', 'm_status'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QResponseApdu::~QResponseApdu()': the destructor: Python removes
    its C++ QResponseApdu by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QResponseApdu is created at the first use, not by
    'QResponseApdu(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QResponseApdu back gives a copy the ritual made for
    Python, in a new cute QResponseApdu.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QResponseApdu'

  #  Qt's '~QResponseApdu()'. Naming it makes this a value class: Python owns
  #  every C++ QResponseApdu behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN13QResponseApduD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QResponseApdu, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_data = Field()
  m_status = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_data.GET
  def _getM_data(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QResponseApdu::m_data' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QResponseApdu. It keeps this object alive while it is held.
    """
    #  reads the data member QByteArray QResponseApdu::m_data
    address = self.uglySide.call('ritual_get_13QResponseApdu6m_data')
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @m_status.GET
  def _getM_status(self) -> int:
    """
    Reads Qt's data member 'uint16_t QResponseApdu::m_status'.
    """
    #  reads the data member uint16_t QResponseApdu::m_status
    return self.uglySide.call('ritual_get_13QResponseApdu8m_status')

  def data(self) -> QByteArray:
    """
    Calls Qt's 'const QByteArray &QResponseApdu::data() const'.

    Qt's own words: https://doc.qt.io/qt-6/qresponseapdu.html#data

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  const QByteArray &QResponseApdu::data() const
    address = self.uglySide.call('ritual_ZNK13QResponseApdu4dataEv')
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  def status(self) -> int:
    """
    Calls Qt's 'uint16_t QResponseApdu::status() const'.

    Qt's own words: https://doc.qt.io/qt-6/qresponseapdu.html#status
    """
    #  uint16_t QResponseApdu::status() const
    return self.uglySide.call('ritual_ZNK13QResponseApdu6statusEv')

  def isOk(self) -> bool:
    """
    Calls Qt's 'bool QResponseApdu::isOk() const'.

    Qt's own words: https://doc.qt.io/qt-6/qresponseapdu.html#isOk
    """
    #  bool QResponseApdu::isOk() const
    return self.uglySide.call('ritual_ZNK13QResponseApdu4isOkEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_data.SET
  def _setM_data(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QResponseApdu::m_data'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('m_data', value, QByteArray)
    #  writes the data member QByteArray QResponseApdu::m_data
    self.uglySide.call(
        'ritual_set_13QResponseApdu6m_data', self._valueOf(value),
    )

  @m_status.SET
  def _setM_status(self, value: int) -> None:
    """
    Writes Qt's data member 'uint16_t QResponseApdu::m_status'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_status', value, int)
    #  writes the data member uint16_t QResponseApdu::m_status
    self.uglySide.call('ritual_set_13QResponseApdu8m_status', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QResponseApdu:
    """
    Gives a new QResponseApdu made by Qt's copy constructor: a C++
    QResponseApdu of its own, which Python owns, holding what this one holds.
    """
    return QResponseApdu(self)

  def __deepcopy__(self, memo: dict) -> QResponseApdu:
    """As '__copy__': C++ copies a QResponseApdu whole."""
    return QResponseApdu(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  @overload(QByteArray)
  def __init__(self, response: Optional[QByteArray] = None) -> None:
    """
    Notes what was given, for Qt's 'QResponseApdu::QResponseApdu(const
    QByteArray &response)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qresponseapdu.html#QResponseApdu

    Parameters
    ----------

    response : Optional[QByteArray]
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own. May be left out, as in Qt: a new 'QByteArray()' is then passed on.
    """
    #  QResponseApdu::QResponseApdu(const QByteArray &response)
    if response is None:
      from ..QtCore import QByteArray
      response = QByteArray()
    self._noteCreation(QResponseApdu, lambda: Rituals.callFrom(
        'QtNfc', 'ritual_ZN13QResponseApduC1ERK10QByteArray',
        self._valueOf(response),
    ))

  @overload(THIS)
  def __init__(self, other: QResponseApdu) -> None:
    """
    Notes what was given, for Qt's 'QResponseApdu::QResponseApdu(const
    QResponseApdu &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qresponseapdu.html#QResponseApdu

    Parameters
    ----------

    other : QResponseApdu
      Passed on as a value: Qt reads the C++ QResponseApdu, which stays
      Python's own.
    """
    #  QResponseApdu::QResponseApdu(const QResponseApdu &other)
    self._noteCreation(QResponseApdu, lambda: Rituals.callFrom(
        'QtNfc', 'ritual_ZN13QResponseApduC1ERKS_', self._valueOf(other),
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
