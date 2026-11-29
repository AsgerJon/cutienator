"""
QItemModelBarDataProxyPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDataVisualization/6.12.0/QtDataVisualization/private/qitemmodelbardataproxy_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QItemModelBarDataProxyPrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..QtCore import QStringList
from . import QBarDataProxyPrivate, QItemModelBarDataProxy

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QItemModelBarDataProxyPrivate(QBarDataProxyPrivate):
  """
  The cute side of Qt's QItemModelBarDataProxyPrivate: a plain Python object
  standing in front of one C++ QItemModelBarDataProxyPrivate.

  It is built on the cute 'QBarDataProxyPrivate', as Qt's
  QItemModelBarDataProxyPrivate is built on Qt's QBarDataProxyPrivate, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's QItemModelBarDataProxyPrivate that has a ritual and
  that Python can call so far, 2 names in all: 'metaObject', 'qptr'. None can
  be made from Python: one comes out of a function of another class that
  gives one back. The data members of Qt's QItemModelBarDataProxyPrivate that
  Python can read are attributes, 19 in all: 'm_itemModelHandler',
  'm_rowRole', 'm_columnRole', 'm_valueRole', 'm_rotationRole',
  'm_rowCategories', 'm_columnCategories', 'm_useModelCategories',
  'm_autoRowCategories', 'm_autoColumnCategories', 'm_rowRolePattern',
  'm_columnRolePattern', 'm_valueRolePattern', 'm_rotationRolePattern',
  'm_rowRoleReplace', 'm_columnRoleReplace', 'm_valueRoleReplace',
  'm_rotationRoleReplace', 'm_multiMatchBehavior'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QItemModelBarDataProxyPrivate::qt_metacast(const char *a0)':
    one of Qt's own inner workings.
  - Qt's 'int QItemModelBarDataProxyPrivate::qt_metacall(QMetaObject::Call
    a0, int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QItemModelBarDataProxyPrivate::~QItemModelBarDataProxyPrivate()':
    the destructor: Python never removes a C++ QItemModelBarDataProxyPrivate.

  What has no ritual
  ------------------

  5 of the 10 functions Qt declares: 2 not a gap; 2 leans on
  'QItemModelBarDataProxyPrivate; 1 leans on 'AbstractItemModelHandler.

  What to expect
  --------------

  - The C++ QItemModelBarDataProxyPrivate is created at the first use, not by
    'QItemModelBarDataProxyPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QItemModelBarDataProxyPrivate.
  - Qt tells when it has removed the C++ QItemModelBarDataProxyPrivate. Every
    call on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QItemModelBarDataProxyPrivate that has no cute function
    yet, '__init__', 'connectItemModelHandler', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QItemModelBarDataProxyPrivate'
  #  The part of Qt it is of, as another part has a class of its name too.
  __qt_part__ = 'QtDataVisualization'

  #  A C++ QItemModelBarDataProxyPrivate Python makes is of a C++ class of
  #  ours, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QItemModelBarDataProxyPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QItemModelBarDataProxyPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_itemModelHandler = Field()
  m_rowRole = Field()
  m_columnRole = Field()
  m_valueRole = Field()
  m_rotationRole = Field()
  m_rowCategories = Field()
  m_columnCategories = Field()
  m_useModelCategories = Field()
  m_autoRowCategories = Field()
  m_autoColumnCategories = Field()
  m_rowRolePattern = Field()
  m_columnRolePattern = Field()
  m_valueRolePattern = Field()
  m_rotationRolePattern = Field()
  m_rowRoleReplace = Field()
  m_columnRoleReplace = Field()
  m_valueRoleReplace = Field()
  m_rotationRoleReplace = Field()
  m_multiMatchBehavior = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_itemModelHandler.GET
  def _getM_itemModelHandler(self) -> Optional[BarItemModelHandler]:
    """
    Reads Qt's data member 'BarItemModelHandler *
    QItemModelBarDataProxyPrivate::m_itemModelHandler'.
    """
    #  reads the data member BarItemModelHandler *
    #      QItemModelBarDataProxyPrivate::m_itemModelHandler
    address = self.uglySide.call(
        'ritual_get_29QItemModelBarDataProxyPrivate18m_itemModelHandler',
    )
    from . import BarItemModelHandler
    return BarItemModelHandler._cuteAt(address)

  @m_rowRole.GET
  def _getM_rowRole(self) -> str:
    """
    Reads Qt's data member 'QString
    QItemModelBarDataProxyPrivate::m_rowRole'.
    """
    #  reads the data member QString QItemModelBarDataProxyPrivate::m_rowRole
    return self.uglySide.call(
        'ritual_get_29QItemModelBarDataProxyPrivate9m_rowRole',
    )

  @m_columnRole.GET
  def _getM_columnRole(self) -> str:
    """
    Reads Qt's data member 'QString
    QItemModelBarDataProxyPrivate::m_columnRole'.
    """
    #  reads the data member QString
    #      QItemModelBarDataProxyPrivate::m_columnRole
    return self.uglySide.call(
        'ritual_get_29QItemModelBarDataProxyPrivate12m_columnRole',
    )

  @m_valueRole.GET
  def _getM_valueRole(self) -> str:
    """
    Reads Qt's data member 'QString
    QItemModelBarDataProxyPrivate::m_valueRole'.
    """
    #  reads the data member QString
    #      QItemModelBarDataProxyPrivate::m_valueRole
    return self.uglySide.call(
        'ritual_get_29QItemModelBarDataProxyPrivate11m_valueRole',
    )

  @m_rotationRole.GET
  def _getM_rotationRole(self) -> str:
    """
    Reads Qt's data member 'QString
    QItemModelBarDataProxyPrivate::m_rotationRole'.
    """
    #  reads the data member QString
    #      QItemModelBarDataProxyPrivate::m_rotationRole
    return self.uglySide.call(
        'ritual_get_29QItemModelBarDataProxyPrivate14m_rotationRole',
    )

  @m_rowCategories.GET
  def _getM_rowCategories(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList
    QItemModelBarDataProxyPrivate::m_rowCategories' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QItemModelBarDataProxyPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QStringList
    #      QItemModelBarDataProxyPrivate::m_rowCategories
    address = self.uglySide.call(
        'ritual_get_29QItemModelBarDataProxyPrivate15m_rowCategories',
    )
    return QStringList._cuteInside(address, self)

  @m_columnCategories.GET
  def _getM_columnCategories(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList
    QItemModelBarDataProxyPrivate::m_columnCategories' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QItemModelBarDataProxyPrivate. It keeps this object alive while it
    is held.
    """
    #  reads the data member QStringList
    #      QItemModelBarDataProxyPrivate::m_columnCategories
    address = self.uglySide.call(
        'ritual_get_29QItemModelBarDataProxyPrivate18m_columnCategories',
    )
    return QStringList._cuteInside(address, self)

  @m_useModelCategories.GET
  def _getM_useModelCategories(self) -> bool:
    """
    Reads Qt's data member 'bool
    QItemModelBarDataProxyPrivate::m_useModelCategories'.
    """
    #  reads the data member bool
    #      QItemModelBarDataProxyPrivate::m_useModelCategories
    return self.uglySide.call(
        'ritual_get_29QItemModelBarDataProxyPrivate20m_useModelCategories',
    )

  @m_autoRowCategories.GET
  def _getM_autoRowCategories(self) -> bool:
    """
    Reads Qt's data member 'bool
    QItemModelBarDataProxyPrivate::m_autoRowCategories'.
    """
    #  reads the data member bool
    #      QItemModelBarDataProxyPrivate::m_autoRowCategories
    return self.uglySide.call(
        'ritual_get_29QItemModelBarDataProxyPrivate19m_autoRowCategories',
    )

  @m_autoColumnCategories.GET
  def _getM_autoColumnCategories(self) -> bool:
    """
    Reads Qt's data member 'bool
    QItemModelBarDataProxyPrivate::m_autoColumnCategories'.
    """
    #  reads the data member bool
    #      QItemModelBarDataProxyPrivate::m_autoColumnCategories
    return self.uglySide.call(
        'ritual_get_29QItemModelBarDataProxyPrivate22m_autoColumnCategories',
    )

  @m_rowRolePattern.GET
  def _getM_rowRolePattern(self) -> QRegularExpression:
    """
    Reads Qt's data member 'QRegularExpression
    QItemModelBarDataProxyPrivate::m_rowRolePattern' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QItemModelBarDataProxyPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QRegularExpression
    #      QItemModelBarDataProxyPrivate::m_rowRolePattern
    address = self.uglySide.call(
        'ritual_get_29QItemModelBarDataProxyPrivate16m_rowRolePattern',
    )
    from ..QtCore import QRegularExpression
    return QRegularExpression._cuteInside(address, self)

  @m_columnRolePattern.GET
  def _getM_columnRolePattern(self) -> QRegularExpression:
    """
    Reads Qt's data member 'QRegularExpression
    QItemModelBarDataProxyPrivate::m_columnRolePattern' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QItemModelBarDataProxyPrivate. It keeps this object alive while it
    is held.
    """
    #  reads the data member QRegularExpression
    #      QItemModelBarDataProxyPrivate::m_columnRolePattern
    address = self.uglySide.call(
        'ritual_get_29QItemModelBarDataProxyPrivate19m_columnRolePattern',
    )
    from ..QtCore import QRegularExpression
    return QRegularExpression._cuteInside(address, self)

  @m_valueRolePattern.GET
  def _getM_valueRolePattern(self) -> QRegularExpression:
    """
    Reads Qt's data member 'QRegularExpression
    QItemModelBarDataProxyPrivate::m_valueRolePattern' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QItemModelBarDataProxyPrivate. It keeps this object alive while it
    is held.
    """
    #  reads the data member QRegularExpression
    #      QItemModelBarDataProxyPrivate::m_valueRolePattern
    address = self.uglySide.call(
        'ritual_get_29QItemModelBarDataProxyPrivate18m_valueRolePattern',
    )
    from ..QtCore import QRegularExpression
    return QRegularExpression._cuteInside(address, self)

  @m_rotationRolePattern.GET
  def _getM_rotationRolePattern(self) -> QRegularExpression:
    """
    Reads Qt's data member 'QRegularExpression
    QItemModelBarDataProxyPrivate::m_rotationRolePattern' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QItemModelBarDataProxyPrivate. It keeps this object alive while it
    is held.
    """
    #  reads the data member QRegularExpression
    #      QItemModelBarDataProxyPrivate::m_rotationRolePattern
    address = self.uglySide.call(
        'ritual_get_29QItemModelBarDataProxyPrivate21m_rotationRolePattern',
    )
    from ..QtCore import QRegularExpression
    return QRegularExpression._cuteInside(address, self)

  @m_rowRoleReplace.GET
  def _getM_rowRoleReplace(self) -> str:
    """
    Reads Qt's data member 'QString
    QItemModelBarDataProxyPrivate::m_rowRoleReplace'.
    """
    #  reads the data member QString
    #      QItemModelBarDataProxyPrivate::m_rowRoleReplace
    return self.uglySide.call(
        'ritual_get_29QItemModelBarDataProxyPrivate16m_rowRoleReplace',
    )

  @m_columnRoleReplace.GET
  def _getM_columnRoleReplace(self) -> str:
    """
    Reads Qt's data member 'QString
    QItemModelBarDataProxyPrivate::m_columnRoleReplace'.
    """
    #  reads the data member QString
    #      QItemModelBarDataProxyPrivate::m_columnRoleReplace
    return self.uglySide.call(
        'ritual_get_29QItemModelBarDataProxyPrivate19m_columnRoleReplace',
    )

  @m_valueRoleReplace.GET
  def _getM_valueRoleReplace(self) -> str:
    """
    Reads Qt's data member 'QString
    QItemModelBarDataProxyPrivate::m_valueRoleReplace'.
    """
    #  reads the data member QString
    #      QItemModelBarDataProxyPrivate::m_valueRoleReplace
    return self.uglySide.call(
        'ritual_get_29QItemModelBarDataProxyPrivate18m_valueRoleReplace',
    )

  @m_rotationRoleReplace.GET
  def _getM_rotationRoleReplace(self) -> str:
    """
    Reads Qt's data member 'QString
    QItemModelBarDataProxyPrivate::m_rotationRoleReplace'.
    """
    #  reads the data member QString
    #      QItemModelBarDataProxyPrivate::m_rotationRoleReplace
    return self.uglySide.call(
        'ritual_get_29QItemModelBarDataProxyPrivate21m_rotationRoleReplace',
    )

  @m_multiMatchBehavior.GET
  def _getM_multiMatchBehavior(
      self,
  ) -> QItemModelBarDataProxy.MultiMatchBehavior:
    """
    Reads Qt's data member 'QItemModelBarDataProxy::MultiMatchBehavior
    QItemModelBarDataProxyPrivate::m_multiMatchBehavior'.
    """
    #  reads the data member QItemModelBarDataProxy::MultiMatchBehavior
    #      QItemModelBarDataProxyPrivate::m_multiMatchBehavior
    return QItemModelBarDataProxy.MultiMatchBehavior(self.uglySide.call(
        'ritual_get_29QItemModelBarDataProxyPrivate20m_multiMatchBehavior',
    ))

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject
    *QItemModelBarDataProxyPrivate::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qitemmodelbardataproxyprivate.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QItemModelBarDataProxyPrivate::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK29QItemModelBarDataProxyPrivate10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_itemModelHandler.SET
  def _setM_itemModelHandler(self, value: BarItemModelHandler) -> None:
    """
    Writes Qt's data member 'BarItemModelHandler *
    QItemModelBarDataProxyPrivate::m_itemModelHandler'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import BarItemModelHandler
    if not isinstance(value, (BarItemModelHandler, NoneType)):
      raise TypeException(
          'm_itemModelHandler', value, BarItemModelHandler, NoneType)
    #  writes the data member BarItemModelHandler *
    #      QItemModelBarDataProxyPrivate::m_itemModelHandler
    self.uglySide.call(
        'ritual_set_29QItemModelBarDataProxyPrivate18m_itemModelHandler',
        self._addressOf(value),
    )

  @m_rowRole.SET
  def _setM_rowRole(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QItemModelBarDataProxyPrivate::m_rowRole'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_rowRole', value, str)
    #  writes the data member QString
    #      QItemModelBarDataProxyPrivate::m_rowRole
    self.uglySide.call(
        'ritual_set_29QItemModelBarDataProxyPrivate9m_rowRole', value,
    )

  @m_columnRole.SET
  def _setM_columnRole(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QItemModelBarDataProxyPrivate::m_columnRole'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_columnRole', value, str)
    #  writes the data member QString
    #      QItemModelBarDataProxyPrivate::m_columnRole
    self.uglySide.call(
        'ritual_set_29QItemModelBarDataProxyPrivate12m_columnRole', value,
    )

  @m_valueRole.SET
  def _setM_valueRole(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QItemModelBarDataProxyPrivate::m_valueRole'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_valueRole', value, str)
    #  writes the data member QString
    #      QItemModelBarDataProxyPrivate::m_valueRole
    self.uglySide.call(
        'ritual_set_29QItemModelBarDataProxyPrivate11m_valueRole', value,
    )

  @m_rotationRole.SET
  def _setM_rotationRole(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QItemModelBarDataProxyPrivate::m_rotationRole'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_rotationRole', value, str)
    #  writes the data member QString
    #      QItemModelBarDataProxyPrivate::m_rotationRole
    self.uglySide.call(
        'ritual_set_29QItemModelBarDataProxyPrivate14m_rotationRole', value,
    )

  @m_rowCategories.SET
  def _setM_rowCategories(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList
    QItemModelBarDataProxyPrivate::m_rowCategories'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('m_rowCategories', value, QStringList)
    #  writes the data member QStringList
    #      QItemModelBarDataProxyPrivate::m_rowCategories
    self.uglySide.call(
        'ritual_set_29QItemModelBarDataProxyPrivate15m_rowCategories',
        self._valueOf(value),
    )

  @m_columnCategories.SET
  def _setM_columnCategories(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList
    QItemModelBarDataProxyPrivate::m_columnCategories'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('m_columnCategories', value, QStringList)
    #  writes the data member QStringList
    #      QItemModelBarDataProxyPrivate::m_columnCategories
    self.uglySide.call(
        'ritual_set_29QItemModelBarDataProxyPrivate18m_columnCategories',
        self._valueOf(value),
    )

  @m_useModelCategories.SET
  def _setM_useModelCategories(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QItemModelBarDataProxyPrivate::m_useModelCategories'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_useModelCategories', value, bool)
    #  writes the data member bool
    #      QItemModelBarDataProxyPrivate::m_useModelCategories
    self.uglySide.call(
        'ritual_set_29QItemModelBarDataProxyPrivate20m_useModelCategories',
        value,
    )

  @m_autoRowCategories.SET
  def _setM_autoRowCategories(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QItemModelBarDataProxyPrivate::m_autoRowCategories'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_autoRowCategories', value, bool)
    #  writes the data member bool
    #      QItemModelBarDataProxyPrivate::m_autoRowCategories
    self.uglySide.call(
        'ritual_set_29QItemModelBarDataProxyPrivate19m_autoRowCategories',
        value,
    )

  @m_autoColumnCategories.SET
  def _setM_autoColumnCategories(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QItemModelBarDataProxyPrivate::m_autoColumnCategories'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_autoColumnCategories', value, bool)
    #  writes the data member bool
    #      QItemModelBarDataProxyPrivate::m_autoColumnCategories
    self.uglySide.call(
        'ritual_set_29QItemModelBarDataProxyPrivate22m_autoColumnCategories',
        value,
    )

  @m_rowRolePattern.SET
  def _setM_rowRolePattern(self, value: QRegularExpression) -> None:
    """
    Writes Qt's data member 'QRegularExpression
    QItemModelBarDataProxyPrivate::m_rowRolePattern'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRegularExpression
    if not isinstance(value, QRegularExpression):
      raise TypeException('m_rowRolePattern', value, QRegularExpression)
    #  writes the data member QRegularExpression
    #      QItemModelBarDataProxyPrivate::m_rowRolePattern
    self.uglySide.call(
        'ritual_set_29QItemModelBarDataProxyPrivate16m_rowRolePattern',
        self._valueOf(value),
    )

  @m_columnRolePattern.SET
  def _setM_columnRolePattern(self, value: QRegularExpression) -> None:
    """
    Writes Qt's data member 'QRegularExpression
    QItemModelBarDataProxyPrivate::m_columnRolePattern'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRegularExpression
    if not isinstance(value, QRegularExpression):
      raise TypeException('m_columnRolePattern', value, QRegularExpression)
    #  writes the data member QRegularExpression
    #      QItemModelBarDataProxyPrivate::m_columnRolePattern
    self.uglySide.call(
        'ritual_set_29QItemModelBarDataProxyPrivate19m_columnRolePattern',
        self._valueOf(value),
    )

  @m_valueRolePattern.SET
  def _setM_valueRolePattern(self, value: QRegularExpression) -> None:
    """
    Writes Qt's data member 'QRegularExpression
    QItemModelBarDataProxyPrivate::m_valueRolePattern'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRegularExpression
    if not isinstance(value, QRegularExpression):
      raise TypeException('m_valueRolePattern', value, QRegularExpression)
    #  writes the data member QRegularExpression
    #      QItemModelBarDataProxyPrivate::m_valueRolePattern
    self.uglySide.call(
        'ritual_set_29QItemModelBarDataProxyPrivate18m_valueRolePattern',
        self._valueOf(value),
    )

  @m_rotationRolePattern.SET
  def _setM_rotationRolePattern(self, value: QRegularExpression) -> None:
    """
    Writes Qt's data member 'QRegularExpression
    QItemModelBarDataProxyPrivate::m_rotationRolePattern'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRegularExpression
    if not isinstance(value, QRegularExpression):
      raise TypeException('m_rotationRolePattern', value, QRegularExpression)
    #  writes the data member QRegularExpression
    #      QItemModelBarDataProxyPrivate::m_rotationRolePattern
    self.uglySide.call(
        'ritual_set_29QItemModelBarDataProxyPrivate21m_rotationRolePattern',
        self._valueOf(value),
    )

  @m_rowRoleReplace.SET
  def _setM_rowRoleReplace(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QItemModelBarDataProxyPrivate::m_rowRoleReplace'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_rowRoleReplace', value, str)
    #  writes the data member QString
    #      QItemModelBarDataProxyPrivate::m_rowRoleReplace
    self.uglySide.call(
        'ritual_set_29QItemModelBarDataProxyPrivate16m_rowRoleReplace',
        value,
    )

  @m_columnRoleReplace.SET
  def _setM_columnRoleReplace(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QItemModelBarDataProxyPrivate::m_columnRoleReplace'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_columnRoleReplace', value, str)
    #  writes the data member QString
    #      QItemModelBarDataProxyPrivate::m_columnRoleReplace
    self.uglySide.call(
        'ritual_set_29QItemModelBarDataProxyPrivate19m_columnRoleReplace',
        value,
    )

  @m_valueRoleReplace.SET
  def _setM_valueRoleReplace(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QItemModelBarDataProxyPrivate::m_valueRoleReplace'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_valueRoleReplace', value, str)
    #  writes the data member QString
    #      QItemModelBarDataProxyPrivate::m_valueRoleReplace
    self.uglySide.call(
        'ritual_set_29QItemModelBarDataProxyPrivate18m_valueRoleReplace',
        value,
    )

  @m_rotationRoleReplace.SET
  def _setM_rotationRoleReplace(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QItemModelBarDataProxyPrivate::m_rotationRoleReplace'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_rotationRoleReplace', value, str)
    #  writes the data member QString
    #      QItemModelBarDataProxyPrivate::m_rotationRoleReplace
    self.uglySide.call(
        'ritual_set_29QItemModelBarDataProxyPrivate21m_rotationRoleReplace',
        value,
    )

  @m_multiMatchBehavior.SET
  def _setM_multiMatchBehavior(
      self,
      value: QItemModelBarDataProxy.MultiMatchBehavior,
  ) -> None:
    """
    Writes Qt's data member 'QItemModelBarDataProxy::MultiMatchBehavior
    QItemModelBarDataProxyPrivate::m_multiMatchBehavior'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QItemModelBarDataProxy.MultiMatchBehavior):
      raise TypeException(
          'm_multiMatchBehavior', value, QItemModelBarDataProxy.MultiMatchBehavior)
    #  writes the data member QItemModelBarDataProxy::MultiMatchBehavior
    #      QItemModelBarDataProxyPrivate::m_multiMatchBehavior
    self.uglySide.call(
        'ritual_set_29QItemModelBarDataProxyPrivate20m_multiMatchBehavior',
        value.value,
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
    Qt's 'QItemModelBarDataProxyPrivate::QItemModelBarDataProxyPrivate(
    QItemModelBarDataProxy *q)': leans on
    'QItemModelBarDataProxyPrivate::qt_metacall(QMetaObject::Call, int,
    void**)', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'QItemModelBarDataProxyPrivate.__init__' has no cute function yet. "
        "Qt's "
        "'QItemModelBarDataProxyPrivate::QItemModelBarDataProxyPrivate(QItem"
        "ModelBarDataProxy *q)': leans on "
        "'QItemModelBarDataProxyPrivate::qt_metacall(QMetaObject::Call, "
        "int, void**)', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken.")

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

  def qptr(self) -> Optional[QItemModelBarDataProxy]:
    """
    Calls Qt's 'QItemModelBarDataProxy
    *QItemModelBarDataProxyPrivate::qptr()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qitemmodelbardataproxyprivate.html#qptr

    Returns
    -------

    Optional[QItemModelBarDataProxy]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QItemModelBarDataProxy *QItemModelBarDataProxyPrivate::qptr()
    address = self.uglySide.call(
        'ritual_ZN29QItemModelBarDataProxyPrivate4qptrEv',
    )
    return QItemModelBarDataProxy._cuteAt(address)

  @staticmethod
  def connectItemModelHandler(*__, **_) -> Never:
    """
    Qt's 'void QItemModelBarDataProxyPrivate::connectItemModelHandler()':
    leans on 'AbstractItemModelHandler::itemModelChanged(QAbstractItemModel
    const*)', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'QItemModelBarDataProxyPrivate.connectItemModelHandler' has no "
        "cute function yet. Qt's 'void "
        "QItemModelBarDataProxyPrivate::connectItemModelHandler()': leans "
        "on 'AbstractItemModelHandler::itemModelChanged(QAbstractItemModel "
        "const*)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")
