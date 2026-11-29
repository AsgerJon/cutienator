"""
QItemModelSurfaceDataProxyPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDataVisualization/6.12.0/QtDataVisualization/private/qitemmodelsurfacedataproxy_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QItemModelSurfaceDataProxyPrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..QtCore import QStringList
from . import QItemModelSurfaceDataProxy, QSurfaceDataProxyPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QItemModelSurfaceDataProxyPrivate(QSurfaceDataProxyPrivate):
  """
  The cute side of Qt's QItemModelSurfaceDataProxyPrivate: a plain Python
  object standing in front of one C++ QItemModelSurfaceDataProxyPrivate.

  It is built on the cute 'QSurfaceDataProxyPrivate', as Qt's
  QItemModelSurfaceDataProxyPrivate is built on Qt's
  QSurfaceDataProxyPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QItemModelSurfaceDataProxyPrivate that has a ritual
  and that Python can call so far, 2 names in all: 'metaObject', 'qptr'. None
  can be made from Python: one comes out of a function of another class that
  gives one back. The data members of Qt's QItemModelSurfaceDataProxyPrivate
  that Python can read are attributes, 22 in all: 'm_itemModelHandler',
  'm_rowRole', 'm_columnRole', 'm_xPosRole', 'm_yPosRole', 'm_zPosRole',
  'm_rowCategories', 'm_columnCategories', 'm_useModelCategories',
  'm_autoRowCategories', 'm_autoColumnCategories', 'm_rowRolePattern',
  'm_columnRolePattern', 'm_xPosRolePattern', 'm_yPosRolePattern',
  'm_zPosRolePattern', 'm_rowRoleReplace', 'm_columnRoleReplace',
  'm_xPosRoleReplace', 'm_yPosRoleReplace', 'm_zPosRoleReplace',
  'm_multiMatchBehavior'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QItemModelSurfaceDataProxyPrivate::qt_metacast(const char
    *a0)': one of Qt's own inner workings.
  - Qt's 'int
    QItemModelSurfaceDataProxyPrivate::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's
    'QItemModelSurfaceDataProxyPrivate::~QItemModelSurfaceDataProxyPrivate(
    )': the destructor: Python never removes a C++
    QItemModelSurfaceDataProxyPrivate.

  What has no ritual
  ------------------

  5 of the 10 functions Qt declares: 2 not a gap; 2 leans on
  'QItemModelSurfaceDataProxyPrivate; 1 leans on 'AbstractItemModelHandler.

  What to expect
  --------------

  - The C++ QItemModelSurfaceDataProxyPrivate is created at the first use,
    not by 'QItemModelSurfaceDataProxyPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QItemModelSurfaceDataProxyPrivate.
  - Qt tells when it has removed the C++ QItemModelSurfaceDataProxyPrivate.
    Every call on the cute object, and every use of it as an argument, then
    raises 'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QItemModelSurfaceDataProxyPrivate that has no cute
    function yet, '__init__', 'connectItemModelHandler', holds a function
    that raises 'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QItemModelSurfaceDataProxyPrivate'
  #  The part of Qt it is of, as another part has a class of its name too.
  __qt_part__ = 'QtDataVisualization'

  #  A C++ QItemModelSurfaceDataProxyPrivate Python makes is of a C++ class
  #  of ours, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QItemModelSurfaceDataProxyPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QItemModelSurfaceDataProxyPrivate, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_itemModelHandler = Field()
  m_rowRole = Field()
  m_columnRole = Field()
  m_xPosRole = Field()
  m_yPosRole = Field()
  m_zPosRole = Field()
  m_rowCategories = Field()
  m_columnCategories = Field()
  m_useModelCategories = Field()
  m_autoRowCategories = Field()
  m_autoColumnCategories = Field()
  m_rowRolePattern = Field()
  m_columnRolePattern = Field()
  m_xPosRolePattern = Field()
  m_yPosRolePattern = Field()
  m_zPosRolePattern = Field()
  m_rowRoleReplace = Field()
  m_columnRoleReplace = Field()
  m_xPosRoleReplace = Field()
  m_yPosRoleReplace = Field()
  m_zPosRoleReplace = Field()
  m_multiMatchBehavior = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_itemModelHandler.GET
  def _getM_itemModelHandler(self) -> Optional[SurfaceItemModelHandler]:
    """
    Reads Qt's data member 'SurfaceItemModelHandler *
    QItemModelSurfaceDataProxyPrivate::m_itemModelHandler'.
    """
    #  reads the data member SurfaceItemModelHandler *
    #      QItemModelSurfaceDataProxyPrivate::m_itemModelHandler
    address = self.uglySide.call(
        'ritual_get_33QItemModelSurfaceDataProxyPrivate18m_itemModelHandler',
    )
    from . import SurfaceItemModelHandler
    return SurfaceItemModelHandler._cuteAt(address)

  @m_rowRole.GET
  def _getM_rowRole(self) -> str:
    """
    Reads Qt's data member 'QString
    QItemModelSurfaceDataProxyPrivate::m_rowRole'.
    """
    #  reads the data member QString
    #      QItemModelSurfaceDataProxyPrivate::m_rowRole
    return self.uglySide.call(
        'ritual_get_33QItemModelSurfaceDataProxyPrivate9m_rowRole',
    )

  @m_columnRole.GET
  def _getM_columnRole(self) -> str:
    """
    Reads Qt's data member 'QString
    QItemModelSurfaceDataProxyPrivate::m_columnRole'.
    """
    #  reads the data member QString
    #      QItemModelSurfaceDataProxyPrivate::m_columnRole
    return self.uglySide.call(
        'ritual_get_33QItemModelSurfaceDataProxyPrivate12m_columnRole',
    )

  @m_xPosRole.GET
  def _getM_xPosRole(self) -> str:
    """
    Reads Qt's data member 'QString
    QItemModelSurfaceDataProxyPrivate::m_xPosRole'.
    """
    #  reads the data member QString
    #      QItemModelSurfaceDataProxyPrivate::m_xPosRole
    return self.uglySide.call(
        'ritual_get_33QItemModelSurfaceDataProxyPrivate10m_xPosRole',
    )

  @m_yPosRole.GET
  def _getM_yPosRole(self) -> str:
    """
    Reads Qt's data member 'QString
    QItemModelSurfaceDataProxyPrivate::m_yPosRole'.
    """
    #  reads the data member QString
    #      QItemModelSurfaceDataProxyPrivate::m_yPosRole
    return self.uglySide.call(
        'ritual_get_33QItemModelSurfaceDataProxyPrivate10m_yPosRole',
    )

  @m_zPosRole.GET
  def _getM_zPosRole(self) -> str:
    """
    Reads Qt's data member 'QString
    QItemModelSurfaceDataProxyPrivate::m_zPosRole'.
    """
    #  reads the data member QString
    #      QItemModelSurfaceDataProxyPrivate::m_zPosRole
    return self.uglySide.call(
        'ritual_get_33QItemModelSurfaceDataProxyPrivate10m_zPosRole',
    )

  @m_rowCategories.GET
  def _getM_rowCategories(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList
    QItemModelSurfaceDataProxyPrivate::m_rowCategories' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QItemModelSurfaceDataProxyPrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QStringList
    #      QItemModelSurfaceDataProxyPrivate::m_rowCategories
    address = self.uglySide.call(
        'ritual_get_33QItemModelSurfaceDataProxyPrivate15m_rowCategories',
    )
    return QStringList._cuteInside(address, self)

  @m_columnCategories.GET
  def _getM_columnCategories(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList
    QItemModelSurfaceDataProxyPrivate::m_columnCategories' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QItemModelSurfaceDataProxyPrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QStringList
    #      QItemModelSurfaceDataProxyPrivate::m_columnCategories
    address = self.uglySide.call(
        'ritual_get_33QItemModelSurfaceDataProxyPrivate18m_columnCategories',
    )
    return QStringList._cuteInside(address, self)

  @m_useModelCategories.GET
  def _getM_useModelCategories(self) -> bool:
    """
    Reads Qt's data member 'bool
    QItemModelSurfaceDataProxyPrivate::m_useModelCategories'.
    """
    #  reads the data member bool
    #      QItemModelSurfaceDataProxyPrivate::m_useModelCategories
    return self.uglySide.call(
        'ritual_get_33QItemModelSurfaceDataProxyPrivate20m_useModelCategori'
        'es',
    )

  @m_autoRowCategories.GET
  def _getM_autoRowCategories(self) -> bool:
    """
    Reads Qt's data member 'bool
    QItemModelSurfaceDataProxyPrivate::m_autoRowCategories'.
    """
    #  reads the data member bool
    #      QItemModelSurfaceDataProxyPrivate::m_autoRowCategories
    return self.uglySide.call(
        'ritual_get_33QItemModelSurfaceDataProxyPrivate19m_autoRowCategorie'
        's',
    )

  @m_autoColumnCategories.GET
  def _getM_autoColumnCategories(self) -> bool:
    """
    Reads Qt's data member 'bool
    QItemModelSurfaceDataProxyPrivate::m_autoColumnCategories'.
    """
    #  reads the data member bool
    #      QItemModelSurfaceDataProxyPrivate::m_autoColumnCategories
    return self.uglySide.call(
        'ritual_get_33QItemModelSurfaceDataProxyPrivate22m_autoColumnCatego'
        'ries',
    )

  @m_rowRolePattern.GET
  def _getM_rowRolePattern(self) -> QRegularExpression:
    """
    Reads Qt's data member 'QRegularExpression
    QItemModelSurfaceDataProxyPrivate::m_rowRolePattern' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QItemModelSurfaceDataProxyPrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QRegularExpression
    #      QItemModelSurfaceDataProxyPrivate::m_rowRolePattern
    address = self.uglySide.call(
        'ritual_get_33QItemModelSurfaceDataProxyPrivate16m_rowRolePattern',
    )
    from ..QtCore import QRegularExpression
    return QRegularExpression._cuteInside(address, self)

  @m_columnRolePattern.GET
  def _getM_columnRolePattern(self) -> QRegularExpression:
    """
    Reads Qt's data member 'QRegularExpression
    QItemModelSurfaceDataProxyPrivate::m_columnRolePattern' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QItemModelSurfaceDataProxyPrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QRegularExpression
    #      QItemModelSurfaceDataProxyPrivate::m_columnRolePattern
    address = self.uglySide.call(
        'ritual_get_33QItemModelSurfaceDataProxyPrivate19m_columnRolePatter'
        'n',
    )
    from ..QtCore import QRegularExpression
    return QRegularExpression._cuteInside(address, self)

  @m_xPosRolePattern.GET
  def _getM_xPosRolePattern(self) -> QRegularExpression:
    """
    Reads Qt's data member 'QRegularExpression
    QItemModelSurfaceDataProxyPrivate::m_xPosRolePattern' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QItemModelSurfaceDataProxyPrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QRegularExpression
    #      QItemModelSurfaceDataProxyPrivate::m_xPosRolePattern
    address = self.uglySide.call(
        'ritual_get_33QItemModelSurfaceDataProxyPrivate17m_xPosRolePattern',
    )
    from ..QtCore import QRegularExpression
    return QRegularExpression._cuteInside(address, self)

  @m_yPosRolePattern.GET
  def _getM_yPosRolePattern(self) -> QRegularExpression:
    """
    Reads Qt's data member 'QRegularExpression
    QItemModelSurfaceDataProxyPrivate::m_yPosRolePattern' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QItemModelSurfaceDataProxyPrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QRegularExpression
    #      QItemModelSurfaceDataProxyPrivate::m_yPosRolePattern
    address = self.uglySide.call(
        'ritual_get_33QItemModelSurfaceDataProxyPrivate17m_yPosRolePattern',
    )
    from ..QtCore import QRegularExpression
    return QRegularExpression._cuteInside(address, self)

  @m_zPosRolePattern.GET
  def _getM_zPosRolePattern(self) -> QRegularExpression:
    """
    Reads Qt's data member 'QRegularExpression
    QItemModelSurfaceDataProxyPrivate::m_zPosRolePattern' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QItemModelSurfaceDataProxyPrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QRegularExpression
    #      QItemModelSurfaceDataProxyPrivate::m_zPosRolePattern
    address = self.uglySide.call(
        'ritual_get_33QItemModelSurfaceDataProxyPrivate17m_zPosRolePattern',
    )
    from ..QtCore import QRegularExpression
    return QRegularExpression._cuteInside(address, self)

  @m_rowRoleReplace.GET
  def _getM_rowRoleReplace(self) -> str:
    """
    Reads Qt's data member 'QString
    QItemModelSurfaceDataProxyPrivate::m_rowRoleReplace'.
    """
    #  reads the data member QString
    #      QItemModelSurfaceDataProxyPrivate::m_rowRoleReplace
    return self.uglySide.call(
        'ritual_get_33QItemModelSurfaceDataProxyPrivate16m_rowRoleReplace',
    )

  @m_columnRoleReplace.GET
  def _getM_columnRoleReplace(self) -> str:
    """
    Reads Qt's data member 'QString
    QItemModelSurfaceDataProxyPrivate::m_columnRoleReplace'.
    """
    #  reads the data member QString
    #      QItemModelSurfaceDataProxyPrivate::m_columnRoleReplace
    return self.uglySide.call(
        'ritual_get_33QItemModelSurfaceDataProxyPrivate19m_columnRoleReplac'
        'e',
    )

  @m_xPosRoleReplace.GET
  def _getM_xPosRoleReplace(self) -> str:
    """
    Reads Qt's data member 'QString
    QItemModelSurfaceDataProxyPrivate::m_xPosRoleReplace'.
    """
    #  reads the data member QString
    #      QItemModelSurfaceDataProxyPrivate::m_xPosRoleReplace
    return self.uglySide.call(
        'ritual_get_33QItemModelSurfaceDataProxyPrivate17m_xPosRoleReplace',
    )

  @m_yPosRoleReplace.GET
  def _getM_yPosRoleReplace(self) -> str:
    """
    Reads Qt's data member 'QString
    QItemModelSurfaceDataProxyPrivate::m_yPosRoleReplace'.
    """
    #  reads the data member QString
    #      QItemModelSurfaceDataProxyPrivate::m_yPosRoleReplace
    return self.uglySide.call(
        'ritual_get_33QItemModelSurfaceDataProxyPrivate17m_yPosRoleReplace',
    )

  @m_zPosRoleReplace.GET
  def _getM_zPosRoleReplace(self) -> str:
    """
    Reads Qt's data member 'QString
    QItemModelSurfaceDataProxyPrivate::m_zPosRoleReplace'.
    """
    #  reads the data member QString
    #      QItemModelSurfaceDataProxyPrivate::m_zPosRoleReplace
    return self.uglySide.call(
        'ritual_get_33QItemModelSurfaceDataProxyPrivate17m_zPosRoleReplace',
    )

  @m_multiMatchBehavior.GET
  def _getM_multiMatchBehavior(
      self,
  ) -> QItemModelSurfaceDataProxy.MultiMatchBehavior:
    """
    Reads Qt's data member 'QItemModelSurfaceDataProxy::MultiMatchBehavior
    QItemModelSurfaceDataProxyPrivate::m_multiMatchBehavior'.
    """
    #  reads the data member QItemModelSurfaceDataProxy::MultiMatchBehavior
    #      QItemModelSurfaceDataProxyPrivate::m_multiMatchBehavior
    return QItemModelSurfaceDataProxy.MultiMatchBehavior(self.uglySide.call(
        'ritual_get_33QItemModelSurfaceDataProxyPrivate20m_multiMatchBehavi'
        'or',
    ))

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject
    *QItemModelSurfaceDataProxyPrivate::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qitemmodelsurfacedataproxyprivate.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QItemModelSurfaceDataProxyPrivate::metaObject()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK33QItemModelSurfaceDataProxyPrivate10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_itemModelHandler.SET
  def _setM_itemModelHandler(self, value: SurfaceItemModelHandler) -> None:
    """
    Writes Qt's data member 'SurfaceItemModelHandler *
    QItemModelSurfaceDataProxyPrivate::m_itemModelHandler'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import SurfaceItemModelHandler
    if not isinstance(value, (SurfaceItemModelHandler, NoneType)):
      raise TypeException(
          'm_itemModelHandler', value, SurfaceItemModelHandler, NoneType)
    #  writes the data member SurfaceItemModelHandler *
    #      QItemModelSurfaceDataProxyPrivate::m_itemModelHandler
    self.uglySide.call(
        'ritual_set_33QItemModelSurfaceDataProxyPrivate18m_itemModelHandler',
        self._addressOf(value),
    )

  @m_rowRole.SET
  def _setM_rowRole(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QItemModelSurfaceDataProxyPrivate::m_rowRole'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_rowRole', value, str)
    #  writes the data member QString
    #      QItemModelSurfaceDataProxyPrivate::m_rowRole
    self.uglySide.call(
        'ritual_set_33QItemModelSurfaceDataProxyPrivate9m_rowRole', value,
    )

  @m_columnRole.SET
  def _setM_columnRole(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QItemModelSurfaceDataProxyPrivate::m_columnRole'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_columnRole', value, str)
    #  writes the data member QString
    #      QItemModelSurfaceDataProxyPrivate::m_columnRole
    self.uglySide.call(
        'ritual_set_33QItemModelSurfaceDataProxyPrivate12m_columnRole',
        value,
    )

  @m_xPosRole.SET
  def _setM_xPosRole(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QItemModelSurfaceDataProxyPrivate::m_xPosRole'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_xPosRole', value, str)
    #  writes the data member QString
    #      QItemModelSurfaceDataProxyPrivate::m_xPosRole
    self.uglySide.call(
        'ritual_set_33QItemModelSurfaceDataProxyPrivate10m_xPosRole', value,
    )

  @m_yPosRole.SET
  def _setM_yPosRole(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QItemModelSurfaceDataProxyPrivate::m_yPosRole'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_yPosRole', value, str)
    #  writes the data member QString
    #      QItemModelSurfaceDataProxyPrivate::m_yPosRole
    self.uglySide.call(
        'ritual_set_33QItemModelSurfaceDataProxyPrivate10m_yPosRole', value,
    )

  @m_zPosRole.SET
  def _setM_zPosRole(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QItemModelSurfaceDataProxyPrivate::m_zPosRole'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_zPosRole', value, str)
    #  writes the data member QString
    #      QItemModelSurfaceDataProxyPrivate::m_zPosRole
    self.uglySide.call(
        'ritual_set_33QItemModelSurfaceDataProxyPrivate10m_zPosRole', value,
    )

  @m_rowCategories.SET
  def _setM_rowCategories(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList
    QItemModelSurfaceDataProxyPrivate::m_rowCategories'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('m_rowCategories', value, QStringList)
    #  writes the data member QStringList
    #      QItemModelSurfaceDataProxyPrivate::m_rowCategories
    self.uglySide.call(
        'ritual_set_33QItemModelSurfaceDataProxyPrivate15m_rowCategories',
        self._valueOf(value),
    )

  @m_columnCategories.SET
  def _setM_columnCategories(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList
    QItemModelSurfaceDataProxyPrivate::m_columnCategories'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('m_columnCategories', value, QStringList)
    #  writes the data member QStringList
    #      QItemModelSurfaceDataProxyPrivate::m_columnCategories
    self.uglySide.call(
        'ritual_set_33QItemModelSurfaceDataProxyPrivate18m_columnCategories',
        self._valueOf(value),
    )

  @m_useModelCategories.SET
  def _setM_useModelCategories(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QItemModelSurfaceDataProxyPrivate::m_useModelCategories'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_useModelCategories', value, bool)
    #  writes the data member bool
    #      QItemModelSurfaceDataProxyPrivate::m_useModelCategories
    self.uglySide.call(
        'ritual_set_33QItemModelSurfaceDataProxyPrivate20m_useModelCategori'
        'es',
        value,
    )

  @m_autoRowCategories.SET
  def _setM_autoRowCategories(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QItemModelSurfaceDataProxyPrivate::m_autoRowCategories'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_autoRowCategories', value, bool)
    #  writes the data member bool
    #      QItemModelSurfaceDataProxyPrivate::m_autoRowCategories
    self.uglySide.call(
        'ritual_set_33QItemModelSurfaceDataProxyPrivate19m_autoRowCategorie'
        's',
        value,
    )

  @m_autoColumnCategories.SET
  def _setM_autoColumnCategories(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QItemModelSurfaceDataProxyPrivate::m_autoColumnCategories'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_autoColumnCategories', value, bool)
    #  writes the data member bool
    #      QItemModelSurfaceDataProxyPrivate::m_autoColumnCategories
    self.uglySide.call(
        'ritual_set_33QItemModelSurfaceDataProxyPrivate22m_autoColumnCatego'
        'ries',
        value,
    )

  @m_rowRolePattern.SET
  def _setM_rowRolePattern(self, value: QRegularExpression) -> None:
    """
    Writes Qt's data member 'QRegularExpression
    QItemModelSurfaceDataProxyPrivate::m_rowRolePattern'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRegularExpression
    if not isinstance(value, QRegularExpression):
      raise TypeException('m_rowRolePattern', value, QRegularExpression)
    #  writes the data member QRegularExpression
    #      QItemModelSurfaceDataProxyPrivate::m_rowRolePattern
    self.uglySide.call(
        'ritual_set_33QItemModelSurfaceDataProxyPrivate16m_rowRolePattern',
        self._valueOf(value),
    )

  @m_columnRolePattern.SET
  def _setM_columnRolePattern(self, value: QRegularExpression) -> None:
    """
    Writes Qt's data member 'QRegularExpression
    QItemModelSurfaceDataProxyPrivate::m_columnRolePattern'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRegularExpression
    if not isinstance(value, QRegularExpression):
      raise TypeException('m_columnRolePattern', value, QRegularExpression)
    #  writes the data member QRegularExpression
    #      QItemModelSurfaceDataProxyPrivate::m_columnRolePattern
    self.uglySide.call(
        'ritual_set_33QItemModelSurfaceDataProxyPrivate19m_columnRolePatter'
        'n',
        self._valueOf(value),
    )

  @m_xPosRolePattern.SET
  def _setM_xPosRolePattern(self, value: QRegularExpression) -> None:
    """
    Writes Qt's data member 'QRegularExpression
    QItemModelSurfaceDataProxyPrivate::m_xPosRolePattern'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRegularExpression
    if not isinstance(value, QRegularExpression):
      raise TypeException('m_xPosRolePattern', value, QRegularExpression)
    #  writes the data member QRegularExpression
    #      QItemModelSurfaceDataProxyPrivate::m_xPosRolePattern
    self.uglySide.call(
        'ritual_set_33QItemModelSurfaceDataProxyPrivate17m_xPosRolePattern',
        self._valueOf(value),
    )

  @m_yPosRolePattern.SET
  def _setM_yPosRolePattern(self, value: QRegularExpression) -> None:
    """
    Writes Qt's data member 'QRegularExpression
    QItemModelSurfaceDataProxyPrivate::m_yPosRolePattern'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRegularExpression
    if not isinstance(value, QRegularExpression):
      raise TypeException('m_yPosRolePattern', value, QRegularExpression)
    #  writes the data member QRegularExpression
    #      QItemModelSurfaceDataProxyPrivate::m_yPosRolePattern
    self.uglySide.call(
        'ritual_set_33QItemModelSurfaceDataProxyPrivate17m_yPosRolePattern',
        self._valueOf(value),
    )

  @m_zPosRolePattern.SET
  def _setM_zPosRolePattern(self, value: QRegularExpression) -> None:
    """
    Writes Qt's data member 'QRegularExpression
    QItemModelSurfaceDataProxyPrivate::m_zPosRolePattern'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRegularExpression
    if not isinstance(value, QRegularExpression):
      raise TypeException('m_zPosRolePattern', value, QRegularExpression)
    #  writes the data member QRegularExpression
    #      QItemModelSurfaceDataProxyPrivate::m_zPosRolePattern
    self.uglySide.call(
        'ritual_set_33QItemModelSurfaceDataProxyPrivate17m_zPosRolePattern',
        self._valueOf(value),
    )

  @m_rowRoleReplace.SET
  def _setM_rowRoleReplace(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QItemModelSurfaceDataProxyPrivate::m_rowRoleReplace'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_rowRoleReplace', value, str)
    #  writes the data member QString
    #      QItemModelSurfaceDataProxyPrivate::m_rowRoleReplace
    self.uglySide.call(
        'ritual_set_33QItemModelSurfaceDataProxyPrivate16m_rowRoleReplace',
        value,
    )

  @m_columnRoleReplace.SET
  def _setM_columnRoleReplace(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QItemModelSurfaceDataProxyPrivate::m_columnRoleReplace'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_columnRoleReplace', value, str)
    #  writes the data member QString
    #      QItemModelSurfaceDataProxyPrivate::m_columnRoleReplace
    self.uglySide.call(
        'ritual_set_33QItemModelSurfaceDataProxyPrivate19m_columnRoleReplac'
        'e',
        value,
    )

  @m_xPosRoleReplace.SET
  def _setM_xPosRoleReplace(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QItemModelSurfaceDataProxyPrivate::m_xPosRoleReplace'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_xPosRoleReplace', value, str)
    #  writes the data member QString
    #      QItemModelSurfaceDataProxyPrivate::m_xPosRoleReplace
    self.uglySide.call(
        'ritual_set_33QItemModelSurfaceDataProxyPrivate17m_xPosRoleReplace',
        value,
    )

  @m_yPosRoleReplace.SET
  def _setM_yPosRoleReplace(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QItemModelSurfaceDataProxyPrivate::m_yPosRoleReplace'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_yPosRoleReplace', value, str)
    #  writes the data member QString
    #      QItemModelSurfaceDataProxyPrivate::m_yPosRoleReplace
    self.uglySide.call(
        'ritual_set_33QItemModelSurfaceDataProxyPrivate17m_yPosRoleReplace',
        value,
    )

  @m_zPosRoleReplace.SET
  def _setM_zPosRoleReplace(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QItemModelSurfaceDataProxyPrivate::m_zPosRoleReplace'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_zPosRoleReplace', value, str)
    #  writes the data member QString
    #      QItemModelSurfaceDataProxyPrivate::m_zPosRoleReplace
    self.uglySide.call(
        'ritual_set_33QItemModelSurfaceDataProxyPrivate17m_zPosRoleReplace',
        value,
    )

  @m_multiMatchBehavior.SET
  def _setM_multiMatchBehavior(
      self,
      value: QItemModelSurfaceDataProxy.MultiMatchBehavior,
  ) -> None:
    """
    Writes Qt's data member 'QItemModelSurfaceDataProxy::MultiMatchBehavior
    QItemModelSurfaceDataProxyPrivate::m_multiMatchBehavior'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QItemModelSurfaceDataProxy.MultiMatchBehavior):
      raise TypeException(
          'm_multiMatchBehavior', value, QItemModelSurfaceDataProxy.MultiMatchBehavior)
    #  writes the data member QItemModelSurfaceDataProxy::MultiMatchBehavior
    #      QItemModelSurfaceDataProxyPrivate::m_multiMatchBehavior
    self.uglySide.call(
        'ritual_set_33QItemModelSurfaceDataProxyPrivate20m_multiMatchBehavi'
        'or',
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
    Qt's
    'QItemModelSurfaceDataProxyPrivate::QItemModelSurfaceDataProxyPrivate(
    QItemModelSurfaceDataProxy *q)': leans on
    'QItemModelSurfaceDataProxyPrivate::qt_metacall(QMetaObject::Call, int,
    void**)', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'QItemModelSurfaceDataProxyPrivate.__init__' has no cute function "
        "yet. Qt's "
        "'QItemModelSurfaceDataProxyPrivate::QItemModelSurfaceDataProxyPriva"
        "te(QItemModelSurfaceDataProxy *q)': leans on "
        "'QItemModelSurfaceDataProxyPrivate::qt_metacall(QMetaObject::Call, "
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

  def qptr(self) -> Optional[QItemModelSurfaceDataProxy]:
    """
    Calls Qt's 'QItemModelSurfaceDataProxy
    *QItemModelSurfaceDataProxyPrivate::qptr()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qitemmodelsurfacedataproxyprivate.html#qptr

    Returns
    -------

    Optional[QItemModelSurfaceDataProxy]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QItemModelSurfaceDataProxy *QItemModelSurfaceDataProxyPrivate::qptr()
    address = self.uglySide.call(
        'ritual_ZN33QItemModelSurfaceDataProxyPrivate4qptrEv',
    )
    return QItemModelSurfaceDataProxy._cuteAt(address)

  @staticmethod
  def connectItemModelHandler(*__, **_) -> Never:
    """
    Qt's 'void QItemModelSurfaceDataProxyPrivate::connectItemModelHandler()':
    leans on 'AbstractItemModelHandler::itemModelChanged(QAbstractItemModel
    const*)', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'QItemModelSurfaceDataProxyPrivate.connectItemModelHandler' has no "
        "cute function yet. Qt's 'void "
        "QItemModelSurfaceDataProxyPrivate::connectItemModelHandler()': "
        "leans on "
        "'AbstractItemModelHandler::itemModelChanged(QAbstractItemModel "
        "const*)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")
