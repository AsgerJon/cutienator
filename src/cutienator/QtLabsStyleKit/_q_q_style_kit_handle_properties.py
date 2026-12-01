"""
QQStyleKitHandleProperties binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtLabsStyleKit/6.12.0/QtLabsStyleKit/private/qqstylekitcontrolproperties_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQStyleKitHandleProperties to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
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


class QQStyleKitHandleProperties(QQStyleKitDelegateProperties):
  """
  The cute side of Qt's QQStyleKitHandleProperties: a plain Python object
  standing in front of one C++ QQStyleKitHandleProperties.

  It is built on the cute 'QQStyleKitDelegateProperties', as Qt's
  QQStyleKitHandleProperties is built on Qt's QQStyleKitDelegateProperties,
  and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQStyleKitHandleProperties that has a ritual and
  that Python can call so far, 3 names in all: 'metaObject', 'firstChanged',
  'secondChanged'. None can be made from Python: one comes out of a function
  of another class that gives one back. The data members of Qt's
  QQStyleKitHandleProperties that Python can read are attributes, 2 in all:
  'm_first', 'm_second'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQStyleKitHandleProperties::qt_metacast(const char *a0)': one
    of Qt's own inner workings.
  - Qt's 'int QQStyleKitHandleProperties::qt_metacall(QMetaObject::Call a0,
    int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'void QQStyleKitHandleProperties::qt_qmlMarker_uncreatable()': one
    of Qt's own inner workings.

  What has no ritual
  ------------------

  6 of the 12 functions Qt declares: 2 not a gap; 2 leans on
  'QQStyleKitDelegateProperties* QQStyleKitPropertyGroup; 1 leans on
  'QQStyleKitHandleProperties; 1 leans on 'vtable for
  QQStyleKitHandleProperties', which Qt's source does not mark for use from
  outside Qt and has no code for that could be taken.

  What to expect
  --------------

  - The C++ QQStyleKitHandleProperties is created at the first use, not by
    'QQStyleKitHandleProperties(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQStyleKitHandleProperties.
  - Qt tells when it has removed the C++ QQStyleKitHandleProperties. Every
    call on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QQStyleKitHandleProperties that has no cute function
    yet, '__init__', 'first', 'second', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QQStyleKitHandleProperties, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class QmlIsUncreatable(CuteNum, scoped=True):
    """
    The enum 'QQStyleKitHandleProperties::QmlIsUncreatable' of Qt, with the 1
    names Qt gives in it. C++ keeps these names inside the enum, so the class
    that holds the enum does not have them.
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
  __qt_class__ = 'QQStyleKitHandleProperties'
  #  The signals Qt declares in QQStyleKitHandleProperties, by name;
  #  'MetaCute' makes each a 'Signal'.
  __qt_signals__ = ('firstChanged', 'secondChanged')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQStyleKitHandleProperties, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_first = Field()
  m_second = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_first.GET
  def _getM_first(self) -> Optional[QQStyleKitDelegateProperties]:
    """
    Reads Qt's data member 'QQStyleKitDelegateProperties *
    QQStyleKitHandleProperties::m_first'.
    """
    #  reads the data member QQStyleKitDelegateProperties *
    #      QQStyleKitHandleProperties::m_first
    address = self.uglySide.call(
        'ritual_get_26QQStyleKitHandleProperties7m_first',
    )
    return QQStyleKitDelegateProperties._cuteAt(address)

  @m_second.GET
  def _getM_second(self) -> Optional[QQStyleKitDelegateProperties]:
    """
    Reads Qt's data member 'QQStyleKitDelegateProperties *
    QQStyleKitHandleProperties::m_second'.
    """
    #  reads the data member QQStyleKitDelegateProperties *
    #      QQStyleKitHandleProperties::m_second
    address = self.uglySide.call(
        'ritual_get_26QQStyleKitHandleProperties8m_second',
    )
    return QQStyleKitDelegateProperties._cuteAt(address)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQStyleKitHandleProperties::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqstylekithandleproperties.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQStyleKitHandleProperties::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK26QQStyleKitHandleProperties10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_first.SET
  def _setM_first(self, value: QQStyleKitDelegateProperties) -> None:
    """
    Writes Qt's data member 'QQStyleKitDelegateProperties *
    QQStyleKitHandleProperties::m_first'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, (QQStyleKitDelegateProperties, NoneType)):
      raise TypeException(
          'm_first', value, QQStyleKitDelegateProperties, NoneType)
    #  writes the data member QQStyleKitDelegateProperties *
    #      QQStyleKitHandleProperties::m_first
    self.uglySide.call(
        'ritual_set_26QQStyleKitHandleProperties7m_first',
        self._addressOf(value),
    )

  @m_second.SET
  def _setM_second(self, value: QQStyleKitDelegateProperties) -> None:
    """
    Writes Qt's data member 'QQStyleKitDelegateProperties *
    QQStyleKitHandleProperties::m_second'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, (QQStyleKitDelegateProperties, NoneType)):
      raise TypeException(
          'm_second', value, QQStyleKitDelegateProperties, NoneType)
    #  writes the data member QQStyleKitDelegateProperties *
    #      QQStyleKitHandleProperties::m_second
    self.uglySide.call(
        'ritual_set_26QQStyleKitHandleProperties8m_second',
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
    Qt's 'QQStyleKitHandleProperties::QQStyleKitHandleProperties(QQSK::
    PropertyGroup group, QQStyleKitControlProperties *parent)': leans on
    'vtable for QQStyleKitHandleProperties', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQStyleKitHandleProperties.__init__' has no cute function yet. "
        "Qt's "
        "'QQStyleKitHandleProperties::QQStyleKitHandleProperties(QQSK::Prope"
        "rtyGroup group, QQStyleKitControlProperties *parent)': leans on "
        "'vtable for QQStyleKitHandleProperties', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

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

  def firstChanged(self) -> None:
    """
    Calls Qt's 'void QQStyleKitHandleProperties::firstChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqstylekithandleproperties.html#firstChanged
    """
    #  void QQStyleKitHandleProperties::firstChanged()
    self.uglySide.call(
        'ritual_ZN26QQStyleKitHandleProperties12firstChangedEv',
    )

  def secondChanged(self) -> None:
    """
    Calls Qt's 'void QQStyleKitHandleProperties::secondChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqstylekithandleproperties.html#secondChanged
    """
    #  void QQStyleKitHandleProperties::secondChanged()
    self.uglySide.call(
        'ritual_ZN26QQStyleKitHandleProperties13secondChangedEv',
    )

  @staticmethod
  def first(*__, **_) -> Never:
    """
    Qt's 'QQStyleKitDelegateProperties *QQStyleKitHandleProperties::first()
    const': leans on 'QQStyleKitDelegateProperties*
    QQStyleKitPropertyGroup::lazyCreateGroup<QQStyleKitDelegateProperties>(
    QQStyleKitDelegateProperties* const&, QQSK::PropertyGroup) const', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QQStyleKitHandleProperties.first' has no cute function yet. Qt's "
        "'QQStyleKitDelegateProperties *QQStyleKitHandleProperties::first() "
        "const': leans on 'QQStyleKitDelegateProperties* "
        "QQStyleKitPropertyGroup::lazyCreateGroup<QQStyleKitDelegateProperti"
        "es>(QQStyleKitDelegateProperties* const&, QQSK::PropertyGroup) "
        "const', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

  @staticmethod
  def second(*__, **_) -> Never:
    """
    Qt's 'QQStyleKitDelegateProperties *QQStyleKitHandleProperties::second()
    const': leans on 'QQStyleKitDelegateProperties*
    QQStyleKitPropertyGroup::lazyCreateGroup<QQStyleKitDelegateProperties>(
    QQStyleKitDelegateProperties* const&, QQSK::PropertyGroup) const', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QQStyleKitHandleProperties.second' has no cute function yet. Qt's "
        "'QQStyleKitDelegateProperties "
        "*QQStyleKitHandleProperties::second() const': leans on "
        "'QQStyleKitDelegateProperties* "
        "QQStyleKitPropertyGroup::lazyCreateGroup<QQStyleKitDelegateProperti"
        "es>(QQStyleKitDelegateProperties* const&, QQSK::PropertyGroup) "
        "const', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")
