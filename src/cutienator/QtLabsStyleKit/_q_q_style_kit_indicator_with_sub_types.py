"""
QQStyleKitIndicatorWithSubTypes binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtLabsStyleKit/6.12.0/QtLabsStyleKit/private/qqstylekitcontrolproperties_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQStyleKitIndicatorWithSubTypes to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteNum
from . import QQStyleKitDelegateProperties

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQStyleKitIndicatorWithSubTypes(QQStyleKitDelegateProperties):
  """
  The cute side of Qt's QQStyleKitIndicatorWithSubTypes: a plain Python
  object standing in front of one C++ QQStyleKitIndicatorWithSubTypes.

  It is built on the cute 'QQStyleKitDelegateProperties', as Qt's
  QQStyleKitIndicatorWithSubTypes is built on Qt's
  QQStyleKitDelegateProperties, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQStyleKitIndicatorWithSubTypes that has a ritual
  and that Python can call so far, 6 names in all: 'metaObject',
  'foregroundChanged', 'upChanged', 'downChanged', 'firstChanged',
  'secondChanged'. None can be made from Python: one comes out of a function
  of another class that gives one back. The data members of Qt's
  QQStyleKitIndicatorWithSubTypes that Python can read are attributes, 3 in
  all: 'm_foreground', 'm_first', 'm_second'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQStyleKitIndicatorWithSubTypes::qt_metacast(const char
    *a0)': one of Qt's own inner workings.
  - Qt's 'int QQStyleKitIndicatorWithSubTypes::qt_metacall(QMetaObject::Call
    a0, int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'void QQStyleKitIndicatorWithSubTypes::qt_qmlMarker_uncreatable()':
    one of Qt's own inner workings.

  What has no ritual
  ------------------

  10 of the 19 functions Qt declares: 4 leans on
  'QQStyleKitIndicatorProperties* QQStyleKitPropertyGroup; 2 not a gap; 1 a
  template; 1 leans on 'QQStyleKitIndicatorWithSubTypes; 1 leans on 'vtable
  for QQStyleKitIndicatorWithSubTypes', which Qt's source does not mark for
  use from outside Qt and has no code for that could be taken; 1 leans on
  'QQStyleKitDelegateProperties* QQStyleKitPropertyGroup.

  What to expect
  --------------

  - The C++ QQStyleKitIndicatorWithSubTypes is created at the first use, not
    by 'QQStyleKitIndicatorWithSubTypes(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQStyleKitIndicatorWithSubTypes.
  - Qt tells when it has removed the C++ QQStyleKitIndicatorWithSubTypes.
    Every call on the cute object, and every use of it as an argument, then
    raises 'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QQStyleKitIndicatorWithSubTypes that has no cute
    function yet, '__init__', 'down', 'first', 'foreground', 'second', 'up',
    holds a function that raises 'NotImplementedError', and its docstring
    says why.
  """

  #  The enums Qt writes inside QQStyleKitIndicatorWithSubTypes, each a class
  #  in here as in C++, and the names Qt has for the combinations of its
  #  flags enums.

  class QmlIsUncreatable(CuteNum, scoped=True):
    """
    The enum 'QQStyleKitIndicatorWithSubTypes::QmlIsUncreatable' of Qt, with
    the 1 names Qt gives in it. C++ keeps these names inside the enum, so the
    class that holds the enum does not have them.
    """

    yes = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQStyleKitIndicatorWithSubTypes'
  #  The signals Qt declares in QQStyleKitIndicatorWithSubTypes, by name;
  #  'MetaCute' makes each a 'Signal'.
  __qt_signals__ = (
      'foregroundChanged', 'upChanged', 'downChanged', 'firstChanged',
      'secondChanged',
  )

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQStyleKitIndicatorWithSubTypes, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_foreground = Field()
  m_first = Field()
  m_second = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_foreground.GET
  def _getM_foreground(self) -> Optional[QQStyleKitDelegateProperties]:
    """
    Reads Qt's data member 'QQStyleKitDelegateProperties *
    QQStyleKitIndicatorWithSubTypes::m_foreground'.
    """
    #  reads the data member QQStyleKitDelegateProperties *
    #      QQStyleKitIndicatorWithSubTypes::m_foreground
    address = self.uglySide.call(
        'ritual_get_31QQStyleKitIndicatorWithSubTypes12m_foreground',
    )
    return QQStyleKitDelegateProperties._cuteAt(address)

  @m_first.GET
  def _getM_first(self) -> Optional[QQStyleKitIndicatorProperties]:
    """
    Reads Qt's data member 'QQStyleKitIndicatorProperties *
    QQStyleKitIndicatorWithSubTypes::m_first'.
    """
    #  reads the data member QQStyleKitIndicatorProperties *
    #      QQStyleKitIndicatorWithSubTypes::m_first
    address = self.uglySide.call(
        'ritual_get_31QQStyleKitIndicatorWithSubTypes7m_first',
    )
    from . import QQStyleKitIndicatorProperties
    return QQStyleKitIndicatorProperties._cuteAt(address)

  @m_second.GET
  def _getM_second(self) -> Optional[QQStyleKitIndicatorProperties]:
    """
    Reads Qt's data member 'QQStyleKitIndicatorProperties *
    QQStyleKitIndicatorWithSubTypes::m_second'.
    """
    #  reads the data member QQStyleKitIndicatorProperties *
    #      QQStyleKitIndicatorWithSubTypes::m_second
    address = self.uglySide.call(
        'ritual_get_31QQStyleKitIndicatorWithSubTypes8m_second',
    )
    from . import QQStyleKitIndicatorProperties
    return QQStyleKitIndicatorProperties._cuteAt(address)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject
    *QQStyleKitIndicatorWithSubTypes::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqstylekitindicatorwithsubtypes.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQStyleKitIndicatorWithSubTypes::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK31QQStyleKitIndicatorWithSubTypes10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_foreground.SET
  def _setM_foreground(self, value: QQStyleKitDelegateProperties) -> None:
    """
    Writes Qt's data member 'QQStyleKitDelegateProperties *
    QQStyleKitIndicatorWithSubTypes::m_foreground'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQStyleKitDelegateProperties, NoneType)):
      raise TypeException(
          'm_foreground', value, QQStyleKitDelegateProperties, NoneType)
    #  writes the data member QQStyleKitDelegateProperties *
    #      QQStyleKitIndicatorWithSubTypes::m_foreground
    self.uglySide.call(
        'ritual_set_31QQStyleKitIndicatorWithSubTypes12m_foreground',
        self._addressOf(value),
    )

  @m_first.SET
  def _setM_first(self, value: QQStyleKitIndicatorProperties) -> None:
    """
    Writes Qt's data member 'QQStyleKitIndicatorProperties *
    QQStyleKitIndicatorWithSubTypes::m_first'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQStyleKitIndicatorProperties
    if not isinstance(value, (QQStyleKitIndicatorProperties, NoneType)):
      raise TypeException(
          'm_first', value, QQStyleKitIndicatorProperties, NoneType)
    #  writes the data member QQStyleKitIndicatorProperties *
    #      QQStyleKitIndicatorWithSubTypes::m_first
    self.uglySide.call(
        'ritual_set_31QQStyleKitIndicatorWithSubTypes7m_first',
        self._addressOf(value),
    )

  @m_second.SET
  def _setM_second(self, value: QQStyleKitIndicatorProperties) -> None:
    """
    Writes Qt's data member 'QQStyleKitIndicatorProperties *
    QQStyleKitIndicatorWithSubTypes::m_second'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQStyleKitIndicatorProperties
    if not isinstance(value, (QQStyleKitIndicatorProperties, NoneType)):
      raise TypeException(
          'm_second', value, QQStyleKitIndicatorProperties, NoneType)
    #  writes the data member QQStyleKitIndicatorProperties *
    #      QQStyleKitIndicatorWithSubTypes::m_second
    self.uglySide.call(
        'ritual_set_31QQStyleKitIndicatorWithSubTypes8m_second',
        self._addressOf(value),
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
    Qt's
    'QQStyleKitIndicatorWithSubTypes::QQStyleKitIndicatorWithSubTypes(QQSK::
    PropertyGroup group, QQStyleKitControlProperties *parent)': leans on
    'vtable for QQStyleKitIndicatorWithSubTypes', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQStyleKitIndicatorWithSubTypes.__init__' has no cute function "
        "yet. Qt's "
        "'QQStyleKitIndicatorWithSubTypes::QQStyleKitIndicatorWithSubTypes(Q"
        "QSK::PropertyGroup group, QQStyleKitControlProperties *parent)': "
        "leans on 'vtable for QQStyleKitIndicatorWithSubTypes', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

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

  def foregroundChanged(self) -> None:
    """
    Calls Qt's 'void QQStyleKitIndicatorWithSubTypes::foregroundChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqstylekitindicatorwithsubtypes.html
    """
    #  void QQStyleKitIndicatorWithSubTypes::foregroundChanged()
    self.uglySide.call(
        'ritual_ZN31QQStyleKitIndicatorWithSubTypes17foregroundChangedEv',
    )

  def upChanged(self) -> None:
    """
    Calls Qt's 'void QQStyleKitIndicatorWithSubTypes::upChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqstylekitindicatorwithsubtypes.html#upChanged
    """
    #  void QQStyleKitIndicatorWithSubTypes::upChanged()
    self.uglySide.call(
        'ritual_ZN31QQStyleKitIndicatorWithSubTypes9upChangedEv',
    )

  def downChanged(self) -> None:
    """
    Calls Qt's 'void QQStyleKitIndicatorWithSubTypes::downChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqstylekitindicatorwithsubtypes.html#downChanged
    """
    #  void QQStyleKitIndicatorWithSubTypes::downChanged()
    self.uglySide.call(
        'ritual_ZN31QQStyleKitIndicatorWithSubTypes11downChangedEv',
    )

  def firstChanged(self) -> None:
    """
    Calls Qt's 'void QQStyleKitIndicatorWithSubTypes::firstChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqstylekitindicatorwithsubtypes.html#firstChanged
    """
    #  void QQStyleKitIndicatorWithSubTypes::firstChanged()
    self.uglySide.call(
        'ritual_ZN31QQStyleKitIndicatorWithSubTypes12firstChangedEv',
    )

  def secondChanged(self) -> None:
    """
    Calls Qt's 'void QQStyleKitIndicatorWithSubTypes::secondChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqstylekitindicatorwithsubtypes.html#secondChanged
    """
    #  void QQStyleKitIndicatorWithSubTypes::secondChanged()
    self.uglySide.call(
        'ritual_ZN31QQStyleKitIndicatorWithSubTypes13secondChangedEv',
    )

  @staticmethod
  def down(*__, **_) -> Never:
    """
    Qt's 'QQStyleKitIndicatorProperties
    *QQStyleKitIndicatorWithSubTypes::down() const': leans on
    'QQStyleKitIndicatorProperties*
    QQStyleKitPropertyGroup::lazyCreateGroup<QQStyleKitIndicatorProperties>(
    QQStyleKitIndicatorProperties* const&, QQSK::PropertyGroup) const', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QQStyleKitIndicatorWithSubTypes.down' has no cute function yet. "
        "Qt's 'QQStyleKitIndicatorProperties "
        "*QQStyleKitIndicatorWithSubTypes::down() const': leans on "
        "'QQStyleKitIndicatorProperties* "
        "QQStyleKitPropertyGroup::lazyCreateGroup<QQStyleKitIndicatorPropert"
        "ies>(QQStyleKitIndicatorProperties* const&, QQSK::PropertyGroup) "
        "const', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

  @staticmethod
  def first(*__, **_) -> Never:
    """
    Qt's 'QQStyleKitIndicatorProperties
    *QQStyleKitIndicatorWithSubTypes::first() const': leans on
    'QQStyleKitIndicatorProperties*
    QQStyleKitPropertyGroup::lazyCreateGroup<QQStyleKitIndicatorProperties>(
    QQStyleKitIndicatorProperties* const&, QQSK::PropertyGroup) const', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QQStyleKitIndicatorWithSubTypes.first' has no cute function yet. "
        "Qt's 'QQStyleKitIndicatorProperties "
        "*QQStyleKitIndicatorWithSubTypes::first() const': leans on "
        "'QQStyleKitIndicatorProperties* "
        "QQStyleKitPropertyGroup::lazyCreateGroup<QQStyleKitIndicatorPropert"
        "ies>(QQStyleKitIndicatorProperties* const&, QQSK::PropertyGroup) "
        "const', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

  @staticmethod
  def foreground(*__, **_) -> Never:
    """
    Qt's 'QQStyleKitDelegateProperties
    *QQStyleKitIndicatorWithSubTypes::foreground() const': leans on
    'QQStyleKitDelegateProperties*
    QQStyleKitPropertyGroup::lazyCreateGroup<QQStyleKitDelegateProperties>(
    QQStyleKitDelegateProperties* const&, QQSK::PropertyGroup) const', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QQStyleKitIndicatorWithSubTypes.foreground' has no cute function "
        "yet. Qt's 'QQStyleKitDelegateProperties "
        "*QQStyleKitIndicatorWithSubTypes::foreground() const': leans on "
        "'QQStyleKitDelegateProperties* "
        "QQStyleKitPropertyGroup::lazyCreateGroup<QQStyleKitDelegateProperti"
        "es>(QQStyleKitDelegateProperties* const&, QQSK::PropertyGroup) "
        "const', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

  @staticmethod
  def second(*__, **_) -> Never:
    """
    Qt's 'QQStyleKitIndicatorProperties
    *QQStyleKitIndicatorWithSubTypes::second() const': leans on
    'QQStyleKitIndicatorProperties*
    QQStyleKitPropertyGroup::lazyCreateGroup<QQStyleKitIndicatorProperties>(
    QQStyleKitIndicatorProperties* const&, QQSK::PropertyGroup) const', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QQStyleKitIndicatorWithSubTypes.second' has no cute function yet. "
        "Qt's 'QQStyleKitIndicatorProperties "
        "*QQStyleKitIndicatorWithSubTypes::second() const': leans on "
        "'QQStyleKitIndicatorProperties* "
        "QQStyleKitPropertyGroup::lazyCreateGroup<QQStyleKitIndicatorPropert"
        "ies>(QQStyleKitIndicatorProperties* const&, QQSK::PropertyGroup) "
        "const', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

  @staticmethod
  def up(*__, **_) -> Never:
    """
    Qt's 'QQStyleKitIndicatorProperties
    *QQStyleKitIndicatorWithSubTypes::up() const': leans on
    'QQStyleKitIndicatorProperties*
    QQStyleKitPropertyGroup::lazyCreateGroup<QQStyleKitIndicatorProperties>(
    QQStyleKitIndicatorProperties* const&, QQSK::PropertyGroup) const', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QQStyleKitIndicatorWithSubTypes.up' has no cute function yet. "
        "Qt's 'QQStyleKitIndicatorProperties "
        "*QQStyleKitIndicatorWithSubTypes::up() const': leans on "
        "'QQStyleKitIndicatorProperties* "
        "QQStyleKitPropertyGroup::lazyCreateGroup<QQStyleKitIndicatorPropert"
        "ies>(QQStyleKitIndicatorProperties* const&, QQSK::PropertyGroup) "
        "const', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")
