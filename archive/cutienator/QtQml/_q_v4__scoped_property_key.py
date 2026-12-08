"""
QV4::ScopedPropertyKey binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4scopedvalue_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QV4::ScopedPropertyKey to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QV4

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class ScopedPropertyKey(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::ScopedPropertyKey: a plain Python object
  standing in front of one C++ QV4::ScopedPropertyKey.

  C++ hands a QV4::ScopedPropertyKey around as a copy, so every C++
  QV4::ScopedPropertyKey behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QV4::ScopedPropertyKey that has a ritual and that
  Python can call so far, 2 names in all: '__eq__', '__ne__'. It can be made
  from Python, in 3 ways; see '__init__'. The data members of Qt's
  QV4::ScopedPropertyKey that Python can read are attributes, 1 in all:
  'ptr'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'ScopedPropertyKey &QV4::ScopedPropertyKey::operator=(const
    PropertyKey &other)': assignment: Python binds a name and has no operator
    for it.
  - Qt's 'PropertyKey *QV4::ScopedPropertyKey::operator->()': an operator
    Python has no name for.
  - Qt's 'PropertyKey QV4::ScopedPropertyKey::operator PropertyKey() const':
    an operator Python has no name for.
  - Qt's 'QV4::ScopedPropertyKey::~ScopedPropertyKey()': the destructor:
    Python removes its C++ QV4::ScopedPropertyKey by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QV4::ScopedPropertyKey is created at the first use, not by
    'QV4::ScopedPropertyKey(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::ScopedPropertyKey back gives a copy the ritual
    made for Python, in a new cute QV4::ScopedPropertyKey.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::ScopedPropertyKey'

  #  What C++ makes a QV4::ScopedPropertyKey of, unasked, where a
  #  QV4::ScopedPropertyKey is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QV4::ScopedPropertyKey is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QV4.Scope',)

  #  Qt's '~QV4::ScopedPropertyKey()'. Naming it makes this a value class:
  #  Python owns every C++ QV4::ScopedPropertyKey behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN3QV417ScopedPropertyKeyD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::ScopedPropertyKey, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  ptr = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @ptr.GET
  def _getPtr(self) -> Optional[QV4.PropertyKey]:
    """
    Reads Qt's data member 'QV4::PropertyKey * QV4::ScopedPropertyKey::ptr'.
    """
    #  reads the data member PropertyKey * QV4::ScopedPropertyKey::ptr
    address = self.uglySide.call('ritual_get_3QV417ScopedPropertyKey3ptr')
    return QV4.PropertyKey._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @ptr.SET
  def _setPtr(self, value: QV4.PropertyKey) -> None:
    """
    Writes Qt's data member 'QV4::PropertyKey * QV4::ScopedPropertyKey::ptr'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.PropertyKey, NoneType)):
      raise TypeException('ptr', value, QV4.PropertyKey, NoneType)
    #  writes the data member PropertyKey * QV4::ScopedPropertyKey::ptr
    self.uglySide.call(
        'ritual_set_3QV417ScopedPropertyKey3ptr', self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> ScopedPropertyKey:
    """
    Gives a new QV4::ScopedPropertyKey made by Qt's copy constructor: a C++
    QV4::ScopedPropertyKey of its own, which Python owns, holding what this
    one holds.
    """
    return ScopedPropertyKey(self)

  def __deepcopy__(self, memo: dict) -> ScopedPropertyKey:
    """As '__copy__': C++ copies a QV4::ScopedPropertyKey whole."""
    return ScopedPropertyKey(self)

  @overload(WAIT['QV4.PropertyKey'])
  def __eq__(self, other: QV4.PropertyKey) -> bool:
    """
    Calls Qt's 'bool QV4::ScopedPropertyKey::operator==(const PropertyKey
    &other) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-scopedpropertykey.html#operator==

    Parameters
    ----------

    other : QV4.PropertyKey
      Passed on as a value: Qt reads the C++ QV4::PropertyKey, which stays
      Python's own.
    """
    #  bool QV4::ScopedPropertyKey::operator==(const PropertyKey &other)
    #      const
    return self.uglySide.call(
        'ritual_ZNK3QV417ScopedPropertyKeyeqERKNS_11PropertyKeyE',
        self._valueOf(other),
    )

  @overload(THIS)
  def __eq__(self, other: ScopedPropertyKey) -> bool:
    """
    Calls Qt's 'bool QV4::ScopedPropertyKey::operator==(const
    ScopedPropertyKey &other) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-scopedpropertykey.html#operator==

    Parameters
    ----------

    other : ScopedPropertyKey
      Passed on as a value: Qt reads the C++ QV4::ScopedPropertyKey, which
      stays Python's own.
    """
    #  bool QV4::ScopedPropertyKey::operator==(const ScopedPropertyKey
    #      &other) const
    return self.uglySide.call(
        'ritual_ZNK3QV417ScopedPropertyKeyeqERKS0_', self._valueOf(other),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(WAIT['QV4.PropertyKey'])
  def __ne__(self, other: QV4.PropertyKey) -> bool:
    """
    Calls Qt's 'bool QV4::ScopedPropertyKey::operator!=(const PropertyKey
    &other) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-scopedpropertykey.html#operator!=

    Parameters
    ----------

    other : QV4.PropertyKey
      Passed on as a value: Qt reads the C++ QV4::PropertyKey, which stays
      Python's own.
    """
    #  bool QV4::ScopedPropertyKey::operator!=(const PropertyKey &other)
    #      const
    return self.uglySide.call(
        'ritual_ZNK3QV417ScopedPropertyKeyneERKNS_11PropertyKeyE',
        self._valueOf(other),
    )

  @overload(THIS)
  def __ne__(self, other: ScopedPropertyKey) -> bool:
    """
    Calls Qt's 'bool QV4::ScopedPropertyKey::operator!=(const
    ScopedPropertyKey &other) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-scopedpropertykey.html#operator!=

    Parameters
    ----------

    other : ScopedPropertyKey
      Passed on as a value: Qt reads the C++ QV4::ScopedPropertyKey, which
      stays Python's own.
    """
    #  bool QV4::ScopedPropertyKey::operator!=(const ScopedPropertyKey
    #      &other) const
    return self.uglySide.call(
        'ritual_ZNK3QV417ScopedPropertyKeyneERKS0_', self._valueOf(other),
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

  @overload(WAIT['QV4.Scope'])
  def __init__(self, scope: QV4.Scope) -> None:
    """
    Notes what was given, for Qt's
    'QV4::ScopedPropertyKey::ScopedPropertyKey(const Scope &scope)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-scopedpropertykey.html#ScopedPropertyKey

    Parameters
    ----------

    scope : QV4.Scope
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  QV4::ScopedPropertyKey::ScopedPropertyKey(const Scope &scope)
    self._noteCreation(ScopedPropertyKey, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV417ScopedPropertyKeyC1ERKNS_5ScopeE',
        self._addressOf(scope),
    ))

  @overload(WAIT['QV4.Scope'], WAIT['QV4.PropertyKey'])
  def __init__(self, scope: QV4.Scope, v: QV4.PropertyKey) -> None:
    """
    Notes what was given, for Qt's
    'QV4::ScopedPropertyKey::ScopedPropertyKey(const Scope &scope, const
    PropertyKey &v)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-scopedpropertykey.html#ScopedPropertyKey

    Parameters
    ----------

    scope : QV4.Scope
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    v : QV4.PropertyKey
      Passed on as a value: Qt reads the C++ QV4::PropertyKey, which stays
      Python's own.
    """
    #  QV4::ScopedPropertyKey::ScopedPropertyKey(const Scope &scope, const
    #      PropertyKey &v)
    self._noteCreation(ScopedPropertyKey, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN3QV417ScopedPropertyKeyC1ERKNS_5ScopeERKNS_11PropertyKeyE',
        self._addressOf(scope), self._valueOf(v),
    ))

  @overload(THIS)
  def __init__(self, other: ScopedPropertyKey) -> None:
    """
    Notes what was given, for Qt's
    'QV4::ScopedPropertyKey::ScopedPropertyKey(const QV4::ScopedPropertyKey
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-scopedpropertykey.html#ScopedPropertyKey

    Parameters
    ----------

    other : ScopedPropertyKey
      Passed on as a value: Qt reads the C++ QV4::ScopedPropertyKey, which
      stays Python's own.
    """
    #  QV4::ScopedPropertyKey::ScopedPropertyKey(const QV4::ScopedPropertyKey
    #      &other)
    self._noteCreation(ScopedPropertyKey, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV417ScopedPropertyKeyC1ERKS0_',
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
