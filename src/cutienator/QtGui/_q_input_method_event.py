"""
QInputMethodEvent binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of QtGui/qevent.h,
#  Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals
from ..QtCore import QEvent, QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QInputMethodEvent(QEvent):
  """
  The cute side of Qt's QInputMethodEvent: a plain Python object standing in
  front of one C++ QInputMethodEvent.

  It is built on the cute 'QEvent', as Qt's QInputMethodEvent is built on
  Qt's QEvent, and has everything that class has.

  C++ hands a QInputMethodEvent around as a copy, so every C++
  QInputMethodEvent behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QInputMethodEvent that has a ritual and that Python
  can call so far, 7 names in all: 'clone', 'setCommitString', 'attributes',
  'preeditString', 'commitString', 'replacementStart', 'replacementLength'.
  It can be made from Python, in 3 ways; see '__init__'. The data members of
  Qt's QInputMethodEvent that Python can read are attributes, 5 in all:
  'm_preedit', 'm_commit', 'm_attributes', 'm_replacementStart',
  'm_replacementLength'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QInputMethodEvent &QInputMethodEvent::operator=(const
    QInputMethodEvent &other)': assignment: Python binds a name and has no
    operator for it.
  - Qt's 'QInputMethodEvent::~QInputMethodEvent()': the destructor: Python
    removes its C++ QInputMethodEvent by it, and has no other use for it.
  - Qt's 'bool operator==(const QInputMethodEvent::Attribute &lhs, const
    QInputMethodEvent::Attribute &rhs)': an operator between other classes,
    written inside this one.
  - Qt's 'bool operator!=(const QInputMethodEvent::Attribute &lhs, const
    QInputMethodEvent::Attribute &rhs)': an operator between other classes,
    written inside this one.

  What has no ritual
  ------------------

  2 of the 16 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QInputMethodEvent is created at the first use, not by
    'QInputMethodEvent(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QInputMethodEvent back gives a copy the ritual made
    for Python, in a new cute QInputMethodEvent.
  """

  #  The enums Qt writes inside QInputMethodEvent, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class AttributeType(CuteNum):
    """
    The enum 'QInputMethodEvent::AttributeType' of Qt, with the 6 names Qt
    gives in it.
    """

    TextFormat = Kee[int](0)
    Cursor = Kee[int](1)
    Language = Kee[int](2)
    Ruby = Kee[int](3)
    Selection = Kee[int](4)
    MimeData = Kee[int](5)

  #  The classes Qt writes inside QInputMethodEvent, each a class in here as
  #  in C++.

  class Attribute(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QInputMethodEvent::Attribute: a plain Python object
    standing in front of one C++ QInputMethodEvent::Attribute.

    C++ hands a QInputMethodEvent::Attribute around as a copy, so every C++
    QInputMethodEvent::Attribute behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QInputMethodEvent::Attribute yet. It can be made from
    Python, in 1 way; see '__init__'. The data members of Qt's
    QInputMethodEvent::Attribute that Python can read are attributes, 3 in
    all: 'start', 'length', 'value'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QInputMethodEvent::Attribute::Attribute(AttributeType typ, int s,
      int l, QVariant val)': names the enum
      'QInputMethodEvent::AttributeType', whose class cannot be named here.
    - Qt's 'QInputMethodEvent::Attribute::Attribute(AttributeType typ, int s,
      int l)': names the enum 'QInputMethodEvent::AttributeType', whose class
      cannot be named here.
    - Qt's 'QInputMethodEvent::Attribute::~Attribute()': the destructor:
      Python removes its C++ QInputMethodEvent::Attribute by it, and has no
      other use for it.
    - Qt's 'reads the data member AttributeType
      QInputMethodEvent::Attribute::type': gives the enum
      'QInputMethodEvent::AttributeType', whose class cannot be named here.

    What to expect
    --------------

    - The C++ QInputMethodEvent::Attribute is created at the first use, not
      by 'QInputMethodEvent::Attribute(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QInputMethodEvent::Attribute back gives a copy the
      ritual made for Python, in a new cute QInputMethodEvent::Attribute.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QInputMethodEvent::Attribute'

    #  Qt's '~QInputMethodEvent::Attribute()'. Naming it makes this a value
    #  class: Python owns every C++ QInputMethodEvent::Attribute behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN17QInputMethodEvent9AttributeD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QInputMethodEvent::Attribute, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    start = Field()
    length = Field()
    value = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @start.GET
    def _getStart(self) -> int:
      """
      Reads Qt's data member 'int QInputMethodEvent::Attribute::start'.
      """
      #  reads the data member int QInputMethodEvent::Attribute::start
      return self.uglySide.call(
          'ritual_get_17QInputMethodEvent9Attribute5start',
      )

    @length.GET
    def _getLength(self) -> int:
      """
      Reads Qt's data member 'int QInputMethodEvent::Attribute::length'.
      """
      #  reads the data member int QInputMethodEvent::Attribute::length
      return self.uglySide.call(
          'ritual_get_17QInputMethodEvent9Attribute6length',
      )

    @value.GET
    def _getValue(self) -> QVariant:
      """
      Reads Qt's data member 'QVariant QInputMethodEvent::Attribute::value'
      in place: what it gives stands for the member itself, and a change made
      through it changes this QInputMethodEvent::Attribute. It keeps this
      object alive while it is held.
      """
      #  reads the data member QVariant QInputMethodEvent::Attribute::value
      address = self.uglySide.call(
          'ritual_get_17QInputMethodEvent9Attribute5value',
      )
      from ..QtCore import QVariant
      return QVariant._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @start.SET
    def _setStart(self, value: int) -> None:
      """
      Writes Qt's data member 'int QInputMethodEvent::Attribute::start'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('start', value, int)
      #  writes the data member int QInputMethodEvent::Attribute::start
      self.uglySide.call(
          'ritual_set_17QInputMethodEvent9Attribute5start', value,
      )

    @length.SET
    def _setLength(self, value: int) -> None:
      """
      Writes Qt's data member 'int QInputMethodEvent::Attribute::length'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('length', value, int)
      #  writes the data member int QInputMethodEvent::Attribute::length
      self.uglySide.call(
          'ritual_set_17QInputMethodEvent9Attribute6length', value,
      )

    @value.SET
    def _setValue(self, value: QVariant) -> None:
      """
      Writes Qt's data member 'QVariant QInputMethodEvent::Attribute::value'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QVariant
      if not isinstance(value, QVariant):
        raise TypeException('value', value, QVariant)
      #  writes the data member QVariant QInputMethodEvent::Attribute::value
      self.uglySide.call(
          'ritual_set_17QInputMethodEvent9Attribute5value',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Attribute:
      """
      Gives a new QInputMethodEvent::Attribute made by Qt's copy constructor:
      a C++ QInputMethodEvent::Attribute of its own, which Python owns,
      holding what this one holds.
      """
      return QInputMethodEvent.Attribute(self)

    def __deepcopy__(self, memo: dict) -> Attribute:
      """As '__copy__': C++ copies a QInputMethodEvent::Attribute whole."""
      return QInputMethodEvent.Attribute(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(THIS)
    def __init__(self, other: QInputMethodEvent.Attribute) -> None:
      """
      Notes what was given, for Qt's
      'QInputMethodEvent::Attribute::Attribute(const
      QInputMethodEvent::Attribute &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qinputmethodevent-attribute.html#Attribute

      Parameters
      ----------

      other : QInputMethodEvent.Attribute
        Passed on as a value: Qt reads the C++ QInputMethodEvent::Attribute,
        which stays Python's own.
      """
      #  QInputMethodEvent::Attribute::Attribute(const
      #      QInputMethodEvent::Attribute &other)
      self._noteCreation(
          QInputMethodEvent.Attribute, lambda: Rituals.callFrom(
              'QtGui', 'ritual_ZN17QInputMethodEvent9AttributeC1ERKS0_',
              self._valueOf(other),
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Qt's 'QList<QInputMethodEvent::Attribute>': the list of
  #  QInputMethodEvent::Attribute, which 'QList[Attribute]' gives. It is made
  #  here, so that there is one as soon as there can be a
  #  QInputMethodEvent::Attribute.
  QList.createSpecialization(
      Attribute, 'value',
      make='ritual_list_make_QInputMethodEvent__Attribute',
      add='ritual_list_add_QInputMethodEvent__Attribute',
      size='ritual_list_size_QInputMethodEvent__Attribute',
      at='ritual_list_at_QInputMethodEvent__Attribute',
      drop='ritual_list_drop_QInputMethodEvent__Attribute',
  )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QInputMethodEvent'

  #  A C++ QInputMethodEvent Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QInputMethodEvent'

  #  Qt's '~QInputMethodEvent()'. Naming it makes this a value class: Python
  #  owns every C++ QInputMethodEvent behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN17QInputMethodEventD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QInputMethodEvent, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_preedit = Field()
  m_commit = Field()
  m_attributes = Field()
  m_replacementStart = Field()
  m_replacementLength = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_preedit.GET
  def _getM_preedit(self) -> str:
    """
    Reads Qt's data member 'QString QInputMethodEvent::m_preedit'.
    """
    #  reads the data member QString QInputMethodEvent::m_preedit
    return self.uglySide.call('ritual_get_17QInputMethodEvent9m_preedit')

  @m_commit.GET
  def _getM_commit(self) -> str:
    """
    Reads Qt's data member 'QString QInputMethodEvent::m_commit'.
    """
    #  reads the data member QString QInputMethodEvent::m_commit
    return self.uglySide.call('ritual_get_17QInputMethodEvent8m_commit')

  @m_attributes.GET
  def _getM_attributes(self) -> QList[Attribute]:
    """
    Reads Qt's data member 'QList<QInputMethodEvent::Attribute>
    QInputMethodEvent::m_attributes' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QInputMethodEvent. It keeps this object alive while it is held.
    """
    #  reads the data member QList<Attribute> QInputMethodEvent::m_attributes
    address = self.uglySide.call(
        'ritual_get_17QInputMethodEvent12m_attributes',
    )
    return QList[QInputMethodEvent.Attribute]._cuteInside(address, self)

  @m_replacementStart.GET
  def _getM_replacementStart(self) -> int:
    """
    Reads Qt's data member 'int QInputMethodEvent::m_replacementStart'.
    """
    #  reads the data member int QInputMethodEvent::m_replacementStart
    return self.uglySide.call(
        'ritual_get_17QInputMethodEvent18m_replacementStart',
    )

  @m_replacementLength.GET
  def _getM_replacementLength(self) -> int:
    """
    Reads Qt's data member 'int QInputMethodEvent::m_replacementLength'.
    """
    #  reads the data member int QInputMethodEvent::m_replacementLength
    return self.uglySide.call(
        'ritual_get_17QInputMethodEvent19m_replacementLength',
    )

  def clone(self) -> Optional[QInputMethodEvent]:
    """
    Calls Qt's 'QInputMethodEvent *QInputMethodEvent::clone() const'.

    Qt's own words: https://doc.qt.io/qt-6/qinputmethodevent.html#clone

    Returns
    -------

    Optional[QInputMethodEvent]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QInputMethodEvent *QInputMethodEvent::clone() const
    ritual = 'ritual_ZNK17QInputMethodEvent5cloneEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK17QInputMethodEvent5cloneEv'
    address = self.uglySide.call(ritual)
    return QInputMethodEvent._cuteAt(address)

  def attributes(self) -> QList[Attribute]:
    """
    Calls Qt's 'const QList<Attribute> &QInputMethodEvent::attributes()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qinputmethodevent.html#attributes

    Returns
    -------

    QList[Attribute]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  const QList<Attribute> &QInputMethodEvent::attributes() const
    address = self.uglySide.call(
        'ritual_ZNK17QInputMethodEvent10attributesEv',
    )
    return QList[QInputMethodEvent.Attribute]._cuteOwning(address)

  def preeditString(self) -> str:
    """
    Calls Qt's 'const QString &QInputMethodEvent::preeditString() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qinputmethodevent.html#preeditString

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  const QString &QInputMethodEvent::preeditString() const
    return self.uglySide.call(
        'ritual_ZNK17QInputMethodEvent13preeditStringEv',
    )

  def commitString(self) -> str:
    """
    Calls Qt's 'const QString &QInputMethodEvent::commitString() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qinputmethodevent.html#commitString

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  const QString &QInputMethodEvent::commitString() const
    return self.uglySide.call(
        'ritual_ZNK17QInputMethodEvent12commitStringEv',
    )

  def replacementStart(self) -> int:
    """
    Calls Qt's 'int QInputMethodEvent::replacementStart() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qinputmethodevent.html#replacementStart
    """
    #  int QInputMethodEvent::replacementStart() const
    return self.uglySide.call(
        'ritual_ZNK17QInputMethodEvent16replacementStartEv',
    )

  def replacementLength(self) -> int:
    """
    Calls Qt's 'int QInputMethodEvent::replacementLength() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qinputmethodevent.html#replacementLength
    """
    #  int QInputMethodEvent::replacementLength() const
    return self.uglySide.call(
        'ritual_ZNK17QInputMethodEvent17replacementLengthEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_preedit.SET
  def _setM_preedit(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QInputMethodEvent::m_preedit'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_preedit', value, str)
    #  writes the data member QString QInputMethodEvent::m_preedit
    self.uglySide.call('ritual_set_17QInputMethodEvent9m_preedit', value)

  @m_commit.SET
  def _setM_commit(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QInputMethodEvent::m_commit'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_commit', value, str)
    #  writes the data member QString QInputMethodEvent::m_commit
    self.uglySide.call('ritual_set_17QInputMethodEvent8m_commit', value)

  @m_attributes.SET
  def _setM_attributes(self, value: QList[Attribute]) -> None:
    """
    Writes Qt's data member 'QList<QInputMethodEvent::Attribute>
    QInputMethodEvent::m_attributes'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QInputMethodEvent.Attribute](value)
    if not isinstance(value, QList[QInputMethodEvent.Attribute]):
      raise TypeException(
          'm_attributes', value, QList[QInputMethodEvent.Attribute])
    #  writes the data member QList<Attribute>
    #      QInputMethodEvent::m_attributes
    self.uglySide.call(
        'ritual_set_17QInputMethodEvent12m_attributes', self._valueOf(value),
    )

  @m_replacementStart.SET
  def _setM_replacementStart(self, value: int) -> None:
    """
    Writes Qt's data member 'int QInputMethodEvent::m_replacementStart'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_replacementStart', value, int)
    #  writes the data member int QInputMethodEvent::m_replacementStart
    self.uglySide.call(
        'ritual_set_17QInputMethodEvent18m_replacementStart', value,
    )

  @m_replacementLength.SET
  def _setM_replacementLength(self, value: int) -> None:
    """
    Writes Qt's data member 'int QInputMethodEvent::m_replacementLength'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_replacementLength', value, int)
    #  writes the data member int QInputMethodEvent::m_replacementLength
    self.uglySide.call(
        'ritual_set_17QInputMethodEvent19m_replacementLength', value,
    )

  @overload(str)
  @overload(str, int)
  @overload(str, int, int)
  def setCommitString(
      self,
      commitString: str,
      replaceFrom: int = 0,
      replaceLength: int = 0,
  ) -> None:
    """
    Calls Qt's 'void QInputMethodEvent::setCommitString(const QString
    &commitString, int replaceFrom, int replaceLength)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qinputmethodevent.html#setCommitString

    Parameters
    ----------

    commitString : str
      Passed on as it is: a QString is made of it for the call.

    replaceFrom : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    replaceLength : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  void QInputMethodEvent::setCommitString(const QString &commitString,
    #      int replaceFrom, int replaceLength)
    self.uglySide.call(
        'ritual_ZN17QInputMethodEvent15setCommitStringERK7QStringii',
        commitString, replaceFrom, replaceLength,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QInputMethodEvent:
    """
    Gives a new QInputMethodEvent made by Qt's copy constructor: a C++
    QInputMethodEvent of its own, which Python owns, holding what this one
    holds.
    """
    return QInputMethodEvent(self)

  def __deepcopy__(self, memo: dict) -> QInputMethodEvent:
    """As '__copy__': C++ copies a QInputMethodEvent whole."""
    return QInputMethodEvent(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, a0: QInputMethodEvent) -> None:
    """
    Notes what was given, for Qt's
    'QInputMethodEvent::QInputMethodEvent(const QInputMethodEvent &a0)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qinputmethodevent.html#QInputMethodEvent

    Parameters
    ----------

    a0 : QInputMethodEvent
      Passed on as a value: Qt reads the C++ QInputMethodEvent, which stays
      Python's own.
    """
    #  QInputMethodEvent::QInputMethodEvent(const QInputMethodEvent &a0)
    self._noteCreation(QInputMethodEvent, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN17QInputMethodEventC1ERKS_', self._valueOf(a0),
    ))

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QInputMethodEvent::QInputMethodEvent()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qinputmethodevent.html#QInputMethodEvent
    """
    #  QInputMethodEvent::QInputMethodEvent()
    self._noteCreation(QInputMethodEvent, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN17QInputMethodEventC1Ev',
    ))

  @overload(str, QList[Attribute])
  def __init__(self, preeditText: str, attributes: QList[Attribute]) -> None:
    """
    Notes what was given, for Qt's
    'QInputMethodEvent::QInputMethodEvent(const QString &preeditText, const
    QList<Attribute> &attributes)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qinputmethodevent.html#QInputMethodEvent

    Parameters
    ----------

    preeditText : str
      Passed on as it is: a QString is made of it for the call.

    attributes : QList[Attribute]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  QInputMethodEvent::QInputMethodEvent(const QString &preeditText, const
    #      QList<Attribute> &attributes)
    self._noteCreation(QInputMethodEvent, lambda: Rituals.callFrom(
        'QtGui',
        'ritual_ZN17QInputMethodEventC1ERK7QStringRK5QListINS_9AttributeEE',
        preeditText, self._valueOf(attributes),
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
