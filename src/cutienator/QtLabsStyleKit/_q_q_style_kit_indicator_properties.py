"""
QQStyleKitIndicatorProperties binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtLabsStyleKit/6.12.0/QtLabsStyleKit/private/qqstylekitcontrolproperties_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQStyleKitIndicatorProperties to be private: it declares the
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


class QQStyleKitIndicatorProperties(QQStyleKitDelegateProperties):
  """
  The cute side of Qt's QQStyleKitIndicatorProperties: a plain Python object
  standing in front of one C++ QQStyleKitIndicatorProperties.

  It is built on the cute 'QQStyleKitDelegateProperties', as Qt's
  QQStyleKitIndicatorProperties is built on Qt's
  QQStyleKitDelegateProperties, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQStyleKitIndicatorProperties that has a ritual and
  that Python can call so far, 2 names in all: 'metaObject',
  'foregroundChanged'. None can be made from Python: one comes out of a
  function of another class that gives one back. The data members of Qt's
  QQStyleKitIndicatorProperties that Python can read are attributes, 1 in
  all: 'm_foreground'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQStyleKitIndicatorProperties::qt_metacast(const char *a0)':
    one of Qt's own inner workings.
  - Qt's 'int QQStyleKitIndicatorProperties::qt_metacall(QMetaObject::Call
    a0, int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'void QQStyleKitIndicatorProperties::qt_qmlMarker_uncreatable()':
    one of Qt's own inner workings.

  What has no ritual
  ------------------

  6 of the 11 functions Qt declares: 2 not a gap; 1 a template; 1 leans on
  'QQStyleKitIndicatorProperties; 1 leans on 'vtable for
  QQStyleKitIndicatorProperties', which Qt's source does not mark for use
  from outside Qt and has no code for that could be taken; 1 leans on
  'QQStyleKitDelegateProperties* QQStyleKitPropertyGroup.

  What to expect
  --------------

  - The C++ QQStyleKitIndicatorProperties is created at the first use, not by
    'QQStyleKitIndicatorProperties(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQStyleKitIndicatorProperties.
  - Qt tells when it has removed the C++ QQStyleKitIndicatorProperties. Every
    call on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QQStyleKitIndicatorProperties that has no cute function
    yet, '__init__', 'foreground', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QQStyleKitIndicatorProperties, each a class
  #  in here as in C++, and the names Qt has for the combinations of its
  #  flags enums.

  class QmlIsUncreatable(CuteNum, scoped=True):
    """
    The enum 'QQStyleKitIndicatorProperties::QmlIsUncreatable' of Qt, with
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
  __qt_class__ = 'QQStyleKitIndicatorProperties'
  #  The signals Qt declares in QQStyleKitIndicatorProperties, by name;
  #  'MetaCute' makes each a 'Signal'.
  __qt_signals__ = ('foregroundChanged',)

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQStyleKitIndicatorProperties, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_foreground = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_foreground.GET
  def _getM_foreground(self) -> Optional[QQStyleKitDelegateProperties]:
    """
    Reads Qt's data member 'QQStyleKitDelegateProperties *
    QQStyleKitIndicatorProperties::m_foreground'.
    """
    #  reads the data member QQStyleKitDelegateProperties *
    #      QQStyleKitIndicatorProperties::m_foreground
    address = self.uglySide.call(
        'ritual_get_29QQStyleKitIndicatorProperties12m_foreground',
    )
    return QQStyleKitDelegateProperties._cuteAt(address)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject
    *QQStyleKitIndicatorProperties::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqstylekitindicatorproperties.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQStyleKitIndicatorProperties::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK29QQStyleKitIndicatorProperties10metaObjectEv',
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
    QQStyleKitIndicatorProperties::m_foreground'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQStyleKitDelegateProperties, NoneType)):
      raise TypeException(
          'm_foreground', value, QQStyleKitDelegateProperties, NoneType)
    #  writes the data member QQStyleKitDelegateProperties *
    #      QQStyleKitIndicatorProperties::m_foreground
    self.uglySide.call(
        'ritual_set_29QQStyleKitIndicatorProperties12m_foreground',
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
    Qt's 'QQStyleKitIndicatorProperties::QQStyleKitIndicatorProperties(QQSK::
    PropertyGroup group, QQStyleKitControlProperties *parent)': leans on
    'vtable for QQStyleKitIndicatorProperties', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQStyleKitIndicatorProperties.__init__' has no cute function yet. "
        "Qt's "
        "'QQStyleKitIndicatorProperties::QQStyleKitIndicatorProperties(QQSK:"
        ":PropertyGroup group, QQStyleKitControlProperties *parent)': leans "
        "on 'vtable for QQStyleKitIndicatorProperties', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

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
    Calls Qt's 'void QQStyleKitIndicatorProperties::foregroundChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqstylekitindicatorproperties.html
    """
    #  void QQStyleKitIndicatorProperties::foregroundChanged()
    self.uglySide.call(
        'ritual_ZN29QQStyleKitIndicatorProperties17foregroundChangedEv',
    )

  @staticmethod
  def foreground(*__, **_) -> Never:
    """
    Qt's 'QQStyleKitDelegateProperties
    *QQStyleKitIndicatorProperties::foreground() const': leans on
    'QQStyleKitDelegateProperties*
    QQStyleKitPropertyGroup::lazyCreateGroup<QQStyleKitDelegateProperties>(
    QQStyleKitDelegateProperties* const&, QQSK::PropertyGroup) const', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QQStyleKitIndicatorProperties.foreground' has no cute function "
        "yet. Qt's 'QQStyleKitDelegateProperties "
        "*QQStyleKitIndicatorProperties::foreground() const': leans on "
        "'QQStyleKitDelegateProperties* "
        "QQStyleKitPropertyGroup::lazyCreateGroup<QQStyleKitDelegateProperti"
        "es>(QQStyleKitDelegateProperties* const&, QQSK::PropertyGroup) "
        "const', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")
