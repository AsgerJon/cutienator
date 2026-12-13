"""
QTextLength binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/qtextformat.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QDataStream
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDataStream = WAIT['QDataStream']


class QTextLength(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QTextLength: a plain Python object standing in front
  of one C++ QTextLength.

  C++ hands a QTextLength around as a copy, so every C++ QTextLength behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QTextLength that has a ritual and that Python can
  call so far, 6 names in all: 'type', 'value', 'rawValue', '__eq__',
  '__ne__', '__rlshift__'. It can be made from Python, in 3 ways; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QVariant QTextLength::operator QVariant() const': an operator
    Python has no name for.
  - Qt's 'QDataStream &operator>>(QDataStream &a0, QTextLength &a1)': an
    operator between other classes, written inside this one.
  - Qt's 'QTextLength::~QTextLength()': the destructor: Python removes its
    C++ QTextLength by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QTextLength is created by 'QTextLength(...)' at once where it is
    handed a cute object, a list, a map or memory, which Qt reads as it is
    then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QTextLength back gives a copy the ritual made for
    Python, in a new cute QTextLength.
  """

  #  The enums Qt writes inside QTextLength, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class Type(CuteNum):
    """
    The enum 'QTextLength::Type' of Qt, with the 3 names Qt gives in it.
    """

    VariableLength = Kee[int](0)
    FixedLength = Kee[int](1)
    PercentageLength = Kee[int](2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTextLength'

  #  Qt's '~QTextLength()'. Naming it makes this a value class: Python owns
  #  every C++ QTextLength behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN11QTextLengthD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def type(self) -> Type:
    """
    Calls Qt's 'Type QTextLength::type() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextlength.html#type

    Returns
    -------

    Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Type(number)' gives.
    """
    #  Type QTextLength::type() const
    return QTextLength.Type(self.uglySide.call(
        'ritual_ZNK11QTextLength4typeEv',
    ))

  @overload(float)
  def value(self, maximumLength: float) -> float:
    """
    Calls Qt's 'qreal QTextLength::value(qreal maximumLength) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextlength.html#value

    Parameters
    ----------

    maximumLength : float
      Passed on as it is.
    """
    #  qreal QTextLength::value(qreal maximumLength) const
    return self.uglySide.call(
        'ritual_ZNK11QTextLength5valueEd', maximumLength,
    )

  def rawValue(self) -> float:
    """
    Calls Qt's 'qreal QTextLength::rawValue() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextlength.html#rawValue
    """
    #  qreal QTextLength::rawValue() const
    return self.uglySide.call('ritual_ZNK11QTextLength8rawValueEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QTextLength:
    """
    Gives a new QTextLength made by Qt's copy constructor: a C++ QTextLength
    of its own, which Python owns, holding what this one holds.
    """
    return QTextLength(self)

  def __deepcopy__(self, memo: dict) -> QTextLength:
    """As '__copy__': C++ copies a QTextLength whole."""
    return QTextLength(self)

  @overload(THIS)
  def __eq__(self, other: QTextLength) -> bool:
    """
    Calls Qt's 'bool QTextLength::operator==(const QTextLength &other)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextlength.html#operator==

    Parameters
    ----------

    other : QTextLength
      Passed on as a value: Qt reads the C++ QTextLength, which stays
      Python's own.
    """
    #  bool QTextLength::operator==(const QTextLength &other) const
    return self.uglySide.call(
        'ritual_ZNK11QTextLengtheqERKS_', self._valueOf(other),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __ne__(self, other: QTextLength) -> bool:
    """
    Calls Qt's 'bool QTextLength::operator!=(const QTextLength &other)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextlength.html#operator!=

    Parameters
    ----------

    other : QTextLength
      Passed on as a value: Qt reads the C++ QTextLength, which stays
      Python's own.
    """
    #  bool QTextLength::operator!=(const QTextLength &other) const
    return self.uglySide.call(
        'ritual_ZNK11QTextLengthneERKS_', self._valueOf(other),
    )

  @overload.fallback
  def __ne__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(QDataStream)
  def __rlshift__(self, a0: QDataStream) -> Optional[QDataStream]:
    """
    Calls Qt's 'QDataStream &operator<<(QDataStream &a0, const QTextLength
    &a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextlength.html#operator<<

    Parameters
    ----------

    a0 : QDataStream
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    Optional[QDataStream]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QDataStream &operator<<(QDataStream &a0, const QTextLength &a1)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZlsR11QDataStreamRK11QTextLength',
        CuteMixin._addressOf(a0), CuteMixin._valueOf(self),
    )
    from ..QtCore import QDataStream
    return QDataStream._cuteAt(address)

  @overload.fallback
  def __rlshift__(self, *args: object) -> object:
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
    Notes what was given, for Qt's 'QTextLength::QTextLength()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qtextlength.html#QTextLength
    """
    #  QTextLength::QTextLength()
    self._noteCreation(QTextLength, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11QTextLengthC1Ev',
    ))

  @overload(Type, float)
  def __init__(self, type: Type, value: float) -> None:
    """
    Notes what was given, for Qt's 'QTextLength::QTextLength(Type type, qreal
    value)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qtextlength.html#QTextLength

    Parameters
    ----------

    type : Type
      Passed on as its number.

    value : float
      Passed on as it is.
    """
    #  QTextLength::QTextLength(Type type, qreal value)
    self._noteCreation(QTextLength, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11QTextLengthC1ENS_4TypeEd', type.value, value,
    ))

  @overload(THIS)
  def __init__(self, other: QTextLength) -> None:
    """
    Calls Qt's 'QTextLength::QTextLength(const QTextLength &other)' at once,
    as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qtextlength.html#QTextLength

    Parameters
    ----------

    other : QTextLength
      Passed on as a value: Qt reads the C++ QTextLength, which stays
      Python's own.
    """
    #  QTextLength::QTextLength(const QTextLength &other)
    self._noteCreation(QTextLength, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11QTextLengthC1ERKS_', self._valueOf(other),
    ))
    self._getUglySide()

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


#  Qt's 'QList<QTextLength>': the list of QTextLength, which
#  'QList[QTextLength]' gives. It is made here, so that there is one as soon
#  as there can be a QTextLength.
QList.createSpecialization(
    QTextLength, 'value',
    make='ritual_list_make_QTextLength',
    add='ritual_list_add_QTextLength',
    size='ritual_list_size_QTextLength',
    at='ritual_list_at_QTextLength',
    drop='ritual_list_drop_QTextLength',
)
