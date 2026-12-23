"""
QInputMethodEvent binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of QtGui/qevent.h,
#  Qt 6.12.0. Changes made here are lost, save 'clone', written by hand on
#  2026-12-22, and 'Attribute.type', 'Attribute.__init__', written by hand on
#  2026-12-22, and 'Attribute.__eq__', 'Attribute.__ne__', written by hand on
#  2026-12-22, and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals
from ..QtCore import QEvent, QList, QVariant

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
  It can be made from Python, in 3 ways; see '__init__'.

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

  - The C++ QInputMethodEvent is created by 'QInputMethodEvent(...)' at once
    where it is handed a cute object, a list, a map or memory, which Qt reads
    as it is then, as C++ does; else at the first use.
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

    '__eq__' and '__ne__', written by hand on 2026-12-22, by Qt's own
    'operator==' of a QInputMethodEvent::Attribute. It can be made from
    Python, in 3 ways; see '__init__'. The data members of Qt's
    QInputMethodEvent::Attribute that Python can read are attributes, 4 in
    all: 'type', 'start', 'length', 'value'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QInputMethodEvent::Attribute::~Attribute()': the destructor:
      Python removes its C++ QInputMethodEvent::Attribute by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QInputMethodEvent::Attribute is created by
      'QInputMethodEvent::Attribute(...)' at once, as C++ creates it: Qt
      reads what it is handed as it is then.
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
    type = Field()
    start = Field()
    length = Field()
    value = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @type.GET
    def _getType(self) -> QInputMethodEvent.AttributeType:
      """
      Reads Qt's data member 'AttributeType
      QInputMethodEvent::Attribute::type'.
      """
      #  reads the data member AttributeType
      #      QInputMethodEvent::Attribute::type
      return QInputMethodEvent.AttributeType(self.uglySide.call(
          'ritual_get_17QInputMethodEvent9Attribute4type',
      ))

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
      return QVariant._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @type.SET
    def _setType(self, value: QInputMethodEvent.AttributeType) -> None:
      """
      Writes Qt's data member 'AttributeType
      QInputMethodEvent::Attribute::type'. Anything but what the member holds
      is refused with 'TypeException'.
      """
      if not isinstance(value, QInputMethodEvent.AttributeType):
        raise TypeException('type', value, QInputMethodEvent.AttributeType)
      #  writes the data member AttributeType
      #      QInputMethodEvent::Attribute::type
      self.uglySide.call(
          'ritual_set_17QInputMethodEvent9Attribute4type', value.value,
      )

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

    @overload(THIS)
    def __eq__(self, other: QInputMethodEvent.Attribute) -> bool:
      """
      Asks Qt's 'bool operator==(const QInputMethodEvent::Attribute &lhs,
      const QInputMethodEvent::Attribute &rhs)', which Qt's meta-type of the
      class knows (QMetaType::equals). Written by hand on 2026-12-22.

      Parameters
      ----------

      other : QInputMethodEvent.Attribute
        Passed on as a value: Qt reads the C++ QInputMethodEvent::Attribute,
        which stays Python's own.
      """
      #  bool operator==(const QInputMethodEvent::Attribute &lhs, const
      #      QInputMethodEvent::Attribute &rhs)
      from ..QtCore import QMetaType
      metaType = QMetaType.fromType(QInputMethodEvent.Attribute)
      return metaType.equals(self._valueOf(self), self._valueOf(other))

    @overload.fallback
    def __eq__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    @overload(THIS)
    def __ne__(self, other: QInputMethodEvent.Attribute) -> bool:
      """
      Qt's 'bool operator!=(const QInputMethodEvent::Attribute &lhs, const
      QInputMethodEvent::Attribute &rhs)', which is the opposite of the
      'operator==' of the two. Written by hand on 2026-12-22.

      Parameters
      ----------

      other : QInputMethodEvent.Attribute
        Passed on as a value: Qt reads the C++ QInputMethodEvent::Attribute,
        which stays Python's own.
      """
      #  bool operator!=(const QInputMethodEvent::Attribute &lhs, const
      #      QInputMethodEvent::Attribute &rhs)
      return not QInputMethodEvent.Attribute.__eq__(self, other)

    @overload.fallback
    def __ne__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(object, int, int)
    def __init__(
        self,
        typ: QInputMethodEvent.AttributeType,
        s: int,
        l: int,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QInputMethodEvent::Attribute::Attribute(AttributeType typ, int s, int
      l)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qinputmethodevent-attribute.html#Attribute-1

      Parameters
      ----------

      typ : QInputMethodEvent.AttributeType
        A member, or its name or number; see '_memberOf'. Passed on as its
        number.

      s : int
        Passed on as it is.

      l : int
        Passed on as it is.

      Raises
      ------

      TypeException
        'typ' stands for no member of 'QInputMethodEvent.AttributeType'.
      """
      member = self._memberOf(QInputMethodEvent.AttributeType, typ, 'typ')
      #  QInputMethodEvent::Attribute::Attribute(AttributeType typ, int s,
      #      int l)
      self._noteCreation(
          QInputMethodEvent.Attribute, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN17QInputMethodEvent9AttributeC1ENS_13AttributeTypeE'
              'ii',
              member.value, s, l,
          ))

    @overload(object, int, int, QVariant)
    def __init__(
        self,
        typ: QInputMethodEvent.AttributeType,
        s: int,
        l: int,
        val: QVariant,
    ) -> None:
      """
      Calls Qt's 'QInputMethodEvent::Attribute::Attribute(AttributeType typ,
      int s, int l, QVariant val)' at once, as C++ does: Qt reads what it is
      handed as it is now.

      Qt's own words:
      https://doc.qt.io/qt-6/qinputmethodevent-attribute.html#Attribute

      Parameters
      ----------

      typ : QInputMethodEvent.AttributeType
        A member, or its name or number; see '_memberOf'. Passed on as its
        number.

      s : int
        Passed on as it is.

      l : int
        Passed on as it is.

      val : QVariant
        Passed on as a value: Qt reads the C++ QVariant, which stays Python's
        own. For a 'TextFormat' it is a QTextCharFormat, for a 'Cursor' the
        colour, for a 'Language' a QLocale.

      Raises
      ------

      TypeException
        'typ' stands for no member of 'QInputMethodEvent.AttributeType'.
      """
      member = self._memberOf(QInputMethodEvent.AttributeType, typ, 'typ')
      #  QInputMethodEvent::Attribute::Attribute(AttributeType typ, int s,
      #      int l, QVariant val)
      self._noteCreation(
          QInputMethodEvent.Attribute, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN17QInputMethodEvent9AttributeC1ENS_13AttributeTypeE'
              'ii8QVariant',
              member.value, s, l, self._valueOf(val),
          ))
      self._getUglySide()

    @overload(THIS)
    def __init__(self, other: QInputMethodEvent.Attribute) -> None:
      """
      Calls Qt's 'QInputMethodEvent::Attribute::Attribute(const
      QInputMethodEvent::Attribute &other)' at once, as C++ does: Qt reads
      what it is handed as it is now.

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
      self._getUglySide()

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

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def clone(self) -> Optional[QInputMethodEvent]:
    """
    Calls Qt's 'QInputMethodEvent *QInputMethodEvent::clone() const'.

    Qt's own words: https://doc.qt.io/qt-6/qinputmethodevent.html#clone

    Returns
    -------

    Optional[QInputMethodEvent]
      A new cute object around the copy Qt made, which Python owns.
    """
    #  QInputMethodEvent *QInputMethodEvent::clone() const
    ritual = 'ritual_ZNK17QInputMethodEvent5cloneEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK17QInputMethodEvent5cloneEv'
    address = self.uglySide.call(ritual)
    return QInputMethodEvent._cuteOwning(address)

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
    Calls Qt's 'QInputMethodEvent::QInputMethodEvent(const QInputMethodEvent
    &a0)' at once, as C++ does: Qt reads what it is handed as it is now.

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
    self._getUglySide()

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
    Calls Qt's 'QInputMethodEvent::QInputMethodEvent(const QString
    &preeditText, const QList<Attribute> &attributes)' at once, as C++ does:
    Qt reads what it is handed as it is now.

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
