"""
QQmlListAccessor binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlModels/6.12.0/QtQmlModels/private/qqmllistaccessor_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQmlListAccessor to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QVariant
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QVariant = WAIT['QVariant']


class QQmlListAccessor(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlListAccessor: a plain Python object standing in
  front of one C++ QQmlListAccessor.

  C++ hands a QQmlListAccessor around as a copy, so every C++
  QQmlListAccessor behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQmlListAccessor that has a ritual and that Python
  can call so far, 7 names in all: 'list', 'setList', 'isValid', 'count',
  'at', 'set', 'type'. It can be made from Python, in 2 ways; see '__init__'.
  The data members of Qt's QQmlListAccessor that Python can read are
  attributes, 3 in all: 'm_type', 'm_metaSequence', 'd'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlListAccessor::~QQmlListAccessor()': the destructor: Python
    removes its C++ QQmlListAccessor by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QQmlListAccessor is created at the first use, not by
    'QQmlListAccessor(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlListAccessor back gives a copy the ritual made
    for Python, in a new cute QQmlListAccessor.
  """

  #  The enums Qt writes inside QQmlListAccessor, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class Type(CuteNum):
    """
    The enum 'QQmlListAccessor::Type' of Qt, with the 10 names Qt gives in
    it.
    """

    Invalid = Kee[int](0)
    StringList = Kee[int](1)
    UrlList = Kee[int](2)
    VariantList = Kee[int](3)
    ObjectList = Kee[int](4)
    ListProperty = Kee[int](5)
    Instance = Kee[int](6)
    Integer = Kee[int](7)
    ObjectSequence = Kee[int](8)
    ValueSequence = Kee[int](9)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlListAccessor'

  #  Qt's '~QQmlListAccessor()'. Naming it makes this a value class: Python
  #  owns every C++ QQmlListAccessor behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN16QQmlListAccessorD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlListAccessor, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_type = Field()
  m_metaSequence = Field()
  d = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_type.GET
  def _getM_type(self) -> Type:
    """
    Reads Qt's data member 'QQmlListAccessor::Type QQmlListAccessor::m_type'.
    """
    #  reads the data member Type QQmlListAccessor::m_type
    return QQmlListAccessor.Type(self.uglySide.call(
        'ritual_get_16QQmlListAccessor6m_type',
    ))

  @m_metaSequence.GET
  def _getM_metaSequence(self) -> QMetaSequence:
    """
    Reads Qt's data member 'QMetaSequence QQmlListAccessor::m_metaSequence'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QQmlListAccessor. It keeps this object alive
    while it is held.
    """
    #  reads the data member QMetaSequence QQmlListAccessor::m_metaSequence
    address = self.uglySide.call(
        'ritual_get_16QQmlListAccessor14m_metaSequence',
    )
    from ..QtCore import QMetaSequence
    return QMetaSequence._cuteInside(address, self)

  @d.GET
  def _getD(self) -> QVariant:
    """
    Reads Qt's data member 'QVariant QQmlListAccessor::d' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QQmlListAccessor. It keeps this object alive while it is held.
    """
    #  reads the data member QVariant QQmlListAccessor::d
    address = self.uglySide.call('ritual_get_16QQmlListAccessor1d')
    from ..QtCore import QVariant
    return QVariant._cuteInside(address, self)

  def list(self) -> QVariant:
    """
    Calls Qt's 'QVariant QQmlListAccessor::list() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmllistaccessor.html#list

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QQmlListAccessor::list() const
    address = self.uglySide.call('ritual_ZNK16QQmlListAccessor4listEv')
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QQmlListAccessor::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmllistaccessor.html#isValid
    """
    #  bool QQmlListAccessor::isValid() const
    return self.uglySide.call('ritual_ZNK16QQmlListAccessor7isValidEv')

  def count(self) -> int:
    """
    Calls Qt's 'qsizetype QQmlListAccessor::count() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmllistaccessor.html#count
    """
    #  qsizetype QQmlListAccessor::count() const
    return self.uglySide.call('ritual_ZNK16QQmlListAccessor5countEv')

  @overload(int)
  def at(self, idx: int) -> QVariant:
    """
    Calls Qt's 'QVariant QQmlListAccessor::at(qsizetype a0) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmllistaccessor.html#at

    Parameters
    ----------

    idx : int
      Passed on as it is.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QQmlListAccessor::at(qsizetype a0) const
    address = self.uglySide.call('ritual_ZNK16QQmlListAccessor2atEx', idx)
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  def type(self) -> Type:
    """
    Calls Qt's 'Type QQmlListAccessor::type() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmllistaccessor.html#type

    Returns
    -------

    Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Type(number)' gives.
    """
    #  Type QQmlListAccessor::type() const
    return QQmlListAccessor.Type(self.uglySide.call(
        'ritual_ZNK16QQmlListAccessor4typeEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_type.SET
  def _setM_type(self, value: Type) -> None:
    """
    Writes Qt's data member 'QQmlListAccessor::Type
    QQmlListAccessor::m_type'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, QQmlListAccessor.Type):
      raise TypeException('m_type', value, QQmlListAccessor.Type)
    #  writes the data member Type QQmlListAccessor::m_type
    self.uglySide.call('ritual_set_16QQmlListAccessor6m_type', value.value)

  @m_metaSequence.SET
  def _setM_metaSequence(self, value: QMetaSequence) -> None:
    """
    Writes Qt's data member 'QMetaSequence QQmlListAccessor::m_metaSequence'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QMetaSequence
    if not isinstance(value, QMetaSequence):
      raise TypeException('m_metaSequence', value, QMetaSequence)
    #  writes the data member QMetaSequence QQmlListAccessor::m_metaSequence
    self.uglySide.call(
        'ritual_set_16QQmlListAccessor14m_metaSequence',
        self._valueOf(value),
    )

  @d.SET
  def _setD(self, value: QVariant) -> None:
    """
    Writes Qt's data member 'QVariant QQmlListAccessor::d'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if not isinstance(value, QVariant):
      raise TypeException('d', value, QVariant)
    #  writes the data member QVariant QQmlListAccessor::d
    self.uglySide.call(
        'ritual_set_16QQmlListAccessor1d', self._valueOf(value),
    )

  @overload(QVariant)
  def setList(self, v: QVariant) -> None:
    """
    Calls Qt's 'void QQmlListAccessor::setList(const QVariant &a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmllistaccessor.html#setList

    Parameters
    ----------

    v : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void QQmlListAccessor::setList(const QVariant &a0)
    self.uglySide.call(
        'ritual_ZN16QQmlListAccessor7setListERK8QVariant', self._valueOf(v),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQmlListAccessor:
    """
    Gives a new QQmlListAccessor made by Qt's copy constructor: a C++
    QQmlListAccessor of its own, which Python owns, holding what this one
    holds.
    """
    return QQmlListAccessor(self)

  def __deepcopy__(self, memo: dict) -> QQmlListAccessor:
    """As '__copy__': C++ copies a QQmlListAccessor whole."""
    return QQmlListAccessor(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QQmlListAccessor::QQmlListAccessor()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmllistaccessor.html#QQmlListAccessor
    """
    #  QQmlListAccessor::QQmlListAccessor()
    self._noteCreation(QQmlListAccessor, lambda: Rituals.callFrom(
        'QtQmlModels', 'ritual_ZN16QQmlListAccessorC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QQmlListAccessor) -> None:
    """
    Notes what was given, for Qt's 'QQmlListAccessor::QQmlListAccessor(const
    QQmlListAccessor &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmllistaccessor.html#QQmlListAccessor

    Parameters
    ----------

    other : QQmlListAccessor
      Passed on as a value: Qt reads the C++ QQmlListAccessor, which stays
      Python's own.
    """
    #  QQmlListAccessor::QQmlListAccessor(const QQmlListAccessor &other)
    self._noteCreation(QQmlListAccessor, lambda: Rituals.callFrom(
        'QtQmlModels', 'ritual_ZN16QQmlListAccessorC1ERKS_',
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

  @overload(int, QVariant)
  def set(self, idx: int, value: QVariant) -> None:
    """
    Calls Qt's 'void QQmlListAccessor::set(qsizetype a0, const QVariant
    &a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmllistaccessor.html#set

    Parameters
    ----------

    idx : int
      Passed on as it is.

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void QQmlListAccessor::set(qsizetype a0, const QVariant &a1)
    self.uglySide.call(
        'ritual_ZN16QQmlListAccessor3setExRK8QVariant',
        idx, self._valueOf(value),
    )
