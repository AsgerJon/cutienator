"""
QQmlSA::Binding binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlCompiler/qqmlsa.h, Qt 6.12.0. Changes made here are lost, save
#  'Bindings.__iter__', 'Bindings.begin', 'Bindings.constBegin',
#  'Bindings.constEnd', 'Bindings.end', 'Bindings._walkFrom',
#  'Bindings.__doc__', written by hand on 2026-12-12 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ...cute import CuteMixin, MetaCute, WAIT
from ...occult import Rituals
from ...QtCore import QList
from .. import QQmlSA

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Iterator, List


class Binding(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlSA::Binding: a plain Python object standing in
  front of one C++ QQmlSA::Binding.

  C++ hands a QQmlSA::Binding around as a copy, so every C++ QQmlSA::Binding
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQmlSA::Binding that has a ritual and that Python
  can call so far, 18 names in all: 'groupType', 'bindingScope',
  'bindingType', 'stringValue', 'propertyName', 'isAttached', 'attachedType',
  'attachingType', 'sourceLocation', 'numberValue', 'scriptKind',
  'hasObject', 'objectType', 'hasUndefinedScriptValue',
  'hasFunctionScriptValue', '__eq__', '__ne__', 'isLiteralBinding'. It can be
  made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlSA::Binding::Binding(Binding &&a0)': takes a type Python has no
    way to hand over yet.
  - Qt's 'Binding &QQmlSA::Binding::operator=(const Binding &a0)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'Binding &QQmlSA::Binding::operator=(Binding &&a0)': assignment:
    Python binds a name and has no operator for it.
  - Qt's 'QQmlSA::Binding::~Binding()': the destructor: Python removes its
    C++ QQmlSA::Binding by it, and has no other use for it.

  What has no ritual
  ------------------

  3 of the 27 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QQmlSA::Binding is created at the first use, not by
    'QQmlSA::Binding(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlSA::Binding back gives a copy the ritual made for
    Python, in a new cute QQmlSA::Binding.
  """

  #  The classes Qt writes inside QQmlSA::Binding, each a class in here as in
  #  C++.

  class Bindings(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQmlSA::Binding::Bindings: a plain Python object
    standing in front of one C++ QQmlSA::Binding::Bindings.

    C++ hands a QQmlSA::Binding::Bindings around as a copy, so every C++
    QQmlSA::Binding::Bindings behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QQmlSA::Binding::Bindings that has a ritual and
    that Python can call so far, 5 names in all: 'begin', 'constBegin',
    'constEnd', 'end', '__iter__', written by hand. It can be made from
    Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQmlSA::Binding::Bindings::~Bindings()': the destructor: Python
      removes its C++ QQmlSA::Binding::Bindings by it, and has no other use
      for it.

    What has no ritual
    ------------------

    2 of the 9 functions Qt declares: 2 not a gap.

    What to expect
    --------------

    - The C++ QQmlSA::Binding::Bindings is created at the first use, not by
      'QQmlSA::Binding::Bindings(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQmlSA::Binding::Bindings back gives a copy the
      ritual made for Python, in a new cute QQmlSA::Binding::Bindings.
    - 'for binding in bindings' goes through the bindings Qt holds, as C++
      writes 'for (const auto &binding : bindings)', each a copy Python owns:
      Python's way of Qt's iterators of C++, which have no cute class.
      'begin()', 'constBegin()', 'end()' and 'constEnd()' call Qt's and give
      an iterator of Python going from where Qt's stands to the end. Written
      by hand, on rituals written by hand of Qt's public 'value()',
      'operator++()' and 'operator==' of the iterator; see 'constBegin'.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQmlSA::Binding::Bindings'

    #  Qt's '~QQmlSA::Binding::Bindings()'. Naming it makes this a value
    #  class: Python owns every C++ QQmlSA::Binding::Bindings behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN6QQmlSA7Binding8BindingsD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Bindings:
      """
      Gives a new QQmlSA::Binding::Bindings made by Qt's copy constructor: a
      C++ QQmlSA::Binding::Bindings of its own, which Python owns, holding
      what this one holds.
      """
      return Binding.Bindings(self)

    def __deepcopy__(self, memo: dict) -> Bindings:
      """As '__copy__': C++ copies a QQmlSA::Binding::Bindings whole."""
      return Binding.Bindings(self)

    def __iter__(self) -> Iterator[Binding]:
      """
      Gives each binding, as C++ goes through them with 'for (const auto
      &binding : bindings)', from Qt's 'constBegin()' to its 'constEnd()';
      see 'constBegin'. Written by hand.
      """
      return self.constBegin()

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QQmlSA::Binding::Bindings::Bindings()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmlsa-binding-bindings.html#Bindings
      """
      #  QQmlSA::Binding::Bindings::Bindings()
      self._noteCreation(Binding.Bindings, lambda: Rituals.callFrom(
          'QtQmlCompiler', 'ritual_ZN6QQmlSA7Binding8BindingsC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Binding.Bindings) -> None:
      """
      Calls Qt's 'QQmlSA::Binding::Bindings::Bindings(const Bindings &a0)' at
      once, as C++ does: Qt reads what it is handed as it is now.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmlsa-binding-bindings.html#Bindings

      Parameters
      ----------

      other : Binding.Bindings
        Passed on as a value: Qt reads the C++ QQmlSA::Binding::Bindings,
        which stays Python's own.
      """
      #  QQmlSA::Binding::Bindings::Bindings(const Bindings &a0)
      self._noteCreation(Binding.Bindings, lambda: Rituals.callFrom(
          'QtQmlCompiler', 'ritual_ZN6QQmlSA7Binding8BindingsC1ERKS1_',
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

    def begin(self) -> Iterator[Binding]:
      """
      Calls Qt's 'QMultiHash<QString, Binding>::const_iterator
      QQmlSA::Binding::Bindings::begin() const', the same as Qt's
      'constBegin()', and gives the bindings from where its iterator stands
      to the end, as 'constBegin' does. Written by hand.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmlsa-binding-bindings.html#begin

      Returns
      -------

      Iterator[Binding]
        Each binding, a copy Python owns.
      """
      #  QMultiHash<QString, Binding>::const_iterator
      #      QQmlSA::Binding::Bindings::begin() const
      return self._walkFrom('ritual_ZNK6QQmlSA7Binding8Bindings5beginEv')

    def constBegin(self) -> Iterator[Binding]:
      """
      Calls Qt's 'QMultiHash<QString, Binding>::const_iterator
      QQmlSA::Binding::Bindings::constBegin() const', and gives the
      bindings from where its iterator stands, the first, to Qt's
      'constEnd()', in Qt's order. Written by hand.

      Qt's iterator of C++, 'QMultiHash<QString,
      QQmlSA::Binding>::const_iterator', has no cute class, so Python is
      given an iterator of its own in its place, as 'for binding in bindings'
      uses: each binding is read by the iterator's 'value()', a copy made for
      Python to own, and the iterator is stepped by its 'operator++()' until
      its 'operator==' says it stands where 'constEnd()' does, by rituals
      written by hand of those public functions of Qt. The whole walk is done
      at the call, and Qt's two iterators are removed after it, so what is
      given holds nothing of Qt's. Qt keys each binding by the name of its
      property, which 'propertyName()' of the binding gives.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmlsa-binding-bindings.html#constBegin

      Returns
      -------

      Iterator[Binding]
        Each binding, a copy Python owns.
      """
      #  QMultiHash<QString, Binding>::const_iterator
      #      QQmlSA::Binding::Bindings::constBegin() const
      return self._walkFrom(
          'ritual_ZNK6QQmlSA7Binding8Bindings10constBeginEv')

    def constEnd(self) -> Iterator[Binding]:
      """
      Calls Qt's 'QMultiHash<QString, Binding>::const_iterator
      QQmlSA::Binding::Bindings::constEnd() const', and gives the
      bindings from where its iterator stands, past the last, to the end:
      none. An iterator of Python knows its end, so a program has no use
      for it beside 'constBegin'; it is here for a program written as C++
      is. Written by hand; see 'constBegin'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmlsa-binding-bindings.html#constEnd

      Returns
      -------

      Iterator[Binding]
        An iterator giving nothing.
      """
      #  QMultiHash<QString, Binding>::const_iterator
      #      QQmlSA::Binding::Bindings::constEnd() const
      return self._walkFrom('ritual_ZNK6QQmlSA7Binding8Bindings8constEndEv')

    def end(self) -> Iterator[Binding]:
      """
      Calls Qt's 'QMultiHash<QString, Binding>::const_iterator
      QQmlSA::Binding::Bindings::end() const', the same as Qt's
      'constEnd()', and gives the bindings from where its iterator stands
      to the end: none, as 'constEnd' does. Written by hand.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmlsa-binding-bindings.html#end

      Returns
      -------

      Iterator[Binding]
        An iterator giving nothing.
      """
      #  QMultiHash<QString, Binding>::const_iterator
      #      QQmlSA::Binding::Bindings::end() const
      return self._walkFrom('ritual_ZNK6QQmlSA7Binding8Bindings3endEv')

    def _walkFrom(self, ritualName: str) -> Iterator[Binding]:
      """
      Gives the bindings from where the iterator of C++ a ritual of
      'begin', 'constBegin', 'end' or 'constEnd' gives stands to where the
      one of 'constEnd' stands, each a copy Python owns, by the rituals
      written by hand on 2026-12-12 of the iterator's public 'operator==',
      'value()' and 'operator++()'. Both iterators are Python's for the
      walk alone, and removed after it, as it ends or raises. Written by
      hand.
      """
      drop = (
          'ritual_drop_QQmlSA_Binding_Bindings__QMultiHash_'
          'QString_QQmlSA_Binding_const_iterator')
      equal = 'ritual_cute_qml_sa_bindings_iterator_equal'
      value = 'ritual_cute_qml_sa_bindings_iterator_value'
      step = 'ritual_cute_qml_sa_bindings_iterator_step'
      found = []  # type: List[Binding]
      #  QMultiHash<QString, Binding>::const_iterator
      #      QQmlSA::Binding::Bindings::constEnd() const
      end = self.uglySide.call(
          'ritual_ZNK6QQmlSA7Binding8Bindings8constEndEv')
      try:
        at = self.uglySide.call(ritualName)
        try:
          while not Rituals.callFrom('QtQmlCompiler', equal, at, end):
            found.append(Binding._cuteOwning(
                Rituals.callFrom('QtQmlCompiler', value, at)))
            Rituals.callFrom('QtQmlCompiler', step, at)
        finally:
          Rituals.callFrom('QtQmlCompiler', drop, at)
      finally:
        Rituals.callFrom('QtQmlCompiler', drop, end)
      return iter(found)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QQmlSA.BindingType)
  def isLiteralBinding(bindingType: QQmlSA.BindingType) -> bool:
    """
    Calls Qt's 'bool QQmlSA::Binding::isLiteralBinding(BindingType a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlsa-binding.html#isLiteralBinding

    Parameters
    ----------

    bindingType : QQmlSA.BindingType
      Passed on as its number.
    """
    #  bool QQmlSA::Binding::isLiteralBinding(BindingType a0)
    return Rituals.callFrom(
        'QtQmlCompiler',
        'ritual_ZN6QQmlSA7Binding16isLiteralBindingENS_11BindingTypeE',
        bindingType.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlSA::Binding'

  #  Qt's '~QQmlSA::Binding()'. Naming it makes this a value class: Python
  #  owns every C++ QQmlSA::Binding behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN6QQmlSA7BindingD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def groupType(self) -> QQmlSA.Element:
    """
    Calls Qt's 'Element QQmlSA::Binding::groupType() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlsa-binding.html#groupType

    Returns
    -------

    QQmlSA.Element
      A new cute QQmlSA::Element around the copy Qt gave back. Python owns
      it.
    """
    #  Element QQmlSA::Binding::groupType() const
    address = self.uglySide.call('ritual_ZNK6QQmlSA7Binding9groupTypeEv')
    return QQmlSA.Element._cuteOwning(address)

  def bindingScope(self) -> QQmlSA.Element:
    """
    Calls Qt's 'Element QQmlSA::Binding::bindingScope() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlsa-binding.html#bindingScope

    Returns
    -------

    QQmlSA.Element
      A new cute QQmlSA::Element around the copy Qt gave back. Python owns
      it.
    """
    #  Element QQmlSA::Binding::bindingScope() const
    address = self.uglySide.call('ritual_ZNK6QQmlSA7Binding12bindingScopeEv')
    return QQmlSA.Element._cuteOwning(address)

  def bindingType(self) -> QQmlSA.BindingType:
    """
    Calls Qt's 'BindingType QQmlSA::Binding::bindingType() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlsa-binding.html#bindingType

    Returns
    -------

    QQmlSA.BindingType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QQmlSA.BindingType(number)' gives.
    """
    #  BindingType QQmlSA::Binding::bindingType() const
    return QQmlSA.BindingType(self.uglySide.call(
        'ritual_ZNK6QQmlSA7Binding11bindingTypeEv',
    ))

  def stringValue(self) -> str:
    """
    Calls Qt's 'QString QQmlSA::Binding::stringValue() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlsa-binding.html#stringValue

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlSA::Binding::stringValue() const
    return self.uglySide.call('ritual_ZNK6QQmlSA7Binding11stringValueEv')

  def propertyName(self) -> str:
    """
    Calls Qt's 'QString QQmlSA::Binding::propertyName() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlsa-binding.html#propertyName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlSA::Binding::propertyName() const
    return self.uglySide.call('ritual_ZNK6QQmlSA7Binding12propertyNameEv')

  def isAttached(self) -> bool:
    """
    Calls Qt's 'bool QQmlSA::Binding::isAttached() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlsa-binding.html#isAttached
    """
    #  bool QQmlSA::Binding::isAttached() const
    return self.uglySide.call('ritual_ZNK6QQmlSA7Binding10isAttachedEv')

  def attachedType(self) -> QQmlSA.Element:
    """
    Calls Qt's 'Element QQmlSA::Binding::attachedType() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlsa-binding.html#attachedType

    Returns
    -------

    QQmlSA.Element
      A new cute QQmlSA::Element around the copy Qt gave back. Python owns
      it.
    """
    #  Element QQmlSA::Binding::attachedType() const
    address = self.uglySide.call('ritual_ZNK6QQmlSA7Binding12attachedTypeEv')
    return QQmlSA.Element._cuteOwning(address)

  def attachingType(self) -> QQmlSA.Element:
    """
    Calls Qt's 'Element QQmlSA::Binding::attachingType() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlsa-binding.html#attachingType

    Returns
    -------

    QQmlSA.Element
      A new cute QQmlSA::Element around the copy Qt gave back. Python owns
      it.
    """
    #  Element QQmlSA::Binding::attachingType() const
    address = self.uglySide.call(
        'ritual_ZNK6QQmlSA7Binding13attachingTypeEv',
    )
    return QQmlSA.Element._cuteOwning(address)

  def sourceLocation(self) -> QQmlSA.SourceLocation:
    """
    Calls Qt's 'QQmlSA::SourceLocation QQmlSA::Binding::sourceLocation()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlsa-binding.html#sourceLocation

    Returns
    -------

    QQmlSA.SourceLocation
      A new cute QQmlSA::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  QQmlSA::SourceLocation QQmlSA::Binding::sourceLocation() const
    address = self.uglySide.call(
        'ritual_ZNK6QQmlSA7Binding14sourceLocationEv',
    )
    return QQmlSA.SourceLocation._cuteOwning(address)

  def numberValue(self) -> float:
    """
    Calls Qt's 'double QQmlSA::Binding::numberValue() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlsa-binding.html#numberValue
    """
    #  double QQmlSA::Binding::numberValue() const
    return self.uglySide.call('ritual_ZNK6QQmlSA7Binding11numberValueEv')

  def scriptKind(self) -> QQmlSA.ScriptBindingKind:
    """
    Calls Qt's 'ScriptBindingKind QQmlSA::Binding::scriptKind() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlsa-binding.html#scriptKind

    Returns
    -------

    QQmlSA.ScriptBindingKind
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QQmlSA.ScriptBindingKind(number)' gives.
    """
    #  ScriptBindingKind QQmlSA::Binding::scriptKind() const
    return QQmlSA.ScriptBindingKind(self.uglySide.call(
        'ritual_ZNK6QQmlSA7Binding10scriptKindEv',
    ))

  def hasObject(self) -> bool:
    """
    Calls Qt's 'bool QQmlSA::Binding::hasObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlsa-binding.html#hasObject
    """
    #  bool QQmlSA::Binding::hasObject() const
    return self.uglySide.call('ritual_ZNK6QQmlSA7Binding9hasObjectEv')

  def objectType(self) -> QQmlSA.Element:
    """
    Calls Qt's 'Element QQmlSA::Binding::objectType() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlsa-binding.html#objectType

    Returns
    -------

    QQmlSA.Element
      A new cute QQmlSA::Element around the copy Qt gave back. Python owns
      it.
    """
    #  Element QQmlSA::Binding::objectType() const
    address = self.uglySide.call('ritual_ZNK6QQmlSA7Binding10objectTypeEv')
    return QQmlSA.Element._cuteOwning(address)

  def hasUndefinedScriptValue(self) -> bool:
    """
    Calls Qt's 'bool QQmlSA::Binding::hasUndefinedScriptValue() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlsa-binding.html#hasUndefinedScriptValue
    """
    #  bool QQmlSA::Binding::hasUndefinedScriptValue() const
    return self.uglySide.call(
        'ritual_ZNK6QQmlSA7Binding23hasUndefinedScriptValueEv',
    )

  def hasFunctionScriptValue(self) -> bool:
    """
    Calls Qt's 'bool QQmlSA::Binding::hasFunctionScriptValue() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlsa-binding.html#hasFunctionScriptValue
    """
    #  bool QQmlSA::Binding::hasFunctionScriptValue() const
    return self.uglySide.call(
        'ritual_ZNK6QQmlSA7Binding22hasFunctionScriptValueEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> Binding:
    """
    Gives a new QQmlSA::Binding made by Qt's copy constructor: a C++
    QQmlSA::Binding of its own, which Python owns, holding what this one
    holds.
    """
    return Binding(self)

  def __deepcopy__(self, memo: dict) -> Binding:
    """As '__copy__': C++ copies a QQmlSA::Binding whole."""
    return Binding(self)

  @overload(THIS)
  def __eq__(self, rhs: Binding) -> bool:
    """
    Calls Qt's 'bool operator==(const Binding &lhs, const Binding &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlsa-binding.html#operator==

    Parameters
    ----------

    rhs : Binding
      Passed on as a value: Qt reads the C++ QQmlSA::Binding, which stays
      Python's own.
    """
    #  bool operator==(const Binding &lhs, const Binding &rhs)
    return Rituals.callFrom(
        'QtQmlCompiler', 'ritual_ZN6QQmlSAeqERKNS_7BindingES2_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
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
  def __ne__(self, rhs: Binding) -> bool:
    """
    Calls Qt's 'bool operator!=(const Binding &lhs, const Binding &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlsa-binding.html#operator!=

    Parameters
    ----------

    rhs : Binding
      Passed on as a value: Qt reads the C++ QQmlSA::Binding, which stays
      Python's own.
    """
    #  bool operator!=(const Binding &lhs, const Binding &rhs)
    return Rituals.callFrom(
        'QtQmlCompiler', 'ritual_ZN6QQmlSAneERKNS_7BindingES2_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __ne__(self, *args: object) -> object:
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
    Notes what was given, for Qt's 'QQmlSA::Binding::Binding()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qqmlsa-binding.html#Binding
    """
    #  QQmlSA::Binding::Binding()
    self._noteCreation(Binding, lambda: Rituals.callFrom(
        'QtQmlCompiler', 'ritual_ZN6QQmlSA7BindingC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: Binding) -> None:
    """
    Calls Qt's 'QQmlSA::Binding::Binding(const Binding &a0)' at once, as C++
    does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qqmlsa-binding.html#Binding

    Parameters
    ----------

    other : Binding
      Passed on as a value: Qt reads the C++ QQmlSA::Binding, which stays
      Python's own.
    """
    #  QQmlSA::Binding::Binding(const Binding &a0)
    self._noteCreation(Binding, lambda: Rituals.callFrom(
        'QtQmlCompiler', 'ritual_ZN6QQmlSA7BindingC1ERKS0_',
        self._valueOf(other),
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


#  Qt's 'QList<QQmlSA::Binding>': the list of QQmlSA::Binding, which
#  'QList[Binding]' gives. It is made here, so that there is one as soon as
#  there can be a QQmlSA::Binding.
QList.createSpecialization(
    Binding, 'value',
    make='ritual_list_make_QQmlSA__Binding',
    add='ritual_list_add_QQmlSA__Binding',
    size='ritual_list_size_QQmlSA__Binding',
    at='ritual_list_at_QQmlSA__Binding',
    drop='ritual_list_drop_QQmlSA__Binding',
)
