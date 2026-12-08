"""
SurfaceItemModelHandler binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGraphs/6.12.0/QtGraphs/private/surfaceitemmodelhandler_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means SurfaceItemModelHandler to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..QtCore import QList
from . import AbstractItemModelHandler

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject, QModelIndex
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QModelIndex = WAIT['QModelIndex']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class SurfaceItemModelHandler(AbstractItemModelHandler):
  """
  The cute side of Qt's SurfaceItemModelHandler: a plain Python object
  standing in front of one C++ SurfaceItemModelHandler.

  It is built on the cute 'AbstractItemModelHandler', as Qt's
  SurfaceItemModelHandler is built on Qt's AbstractItemModelHandler, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's SurfaceItemModelHandler that has a ritual and that
  Python can call so far, 3 names in all: 'metaObject', 'handleDataChanged',
  'resolveModel'. None can be made from Python: one comes out of a function
  of another class that gives one back. The data members of Qt's
  SurfaceItemModelHandler that Python can read are attributes, 14 in all:
  'm_proxy', 'm_proxyArray', 'm_xPosRole', 'm_yPosRole', 'm_zPosRole',
  'm_xPosPattern', 'm_yPosPattern', 'm_zPosPattern', 'm_xPosReplace',
  'm_yPosReplace', 'm_zPosReplace', 'm_haveXPosPattern', 'm_haveYPosPattern',
  'm_haveZPosPattern'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *SurfaceItemModelHandler::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int SurfaceItemModelHandler::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'SurfaceItemModelHandler::~SurfaceItemModelHandler()': the
    destructor: Python never removes a C++ SurfaceItemModelHandler.

  What has no ritual
  ------------------

  4 of the 10 functions Qt declares: 2 not a gap; 2 leans on
  'SurfaceItemModelHandler.

  What to expect
  --------------

  - The C++ SurfaceItemModelHandler is created at the first use, not by
    'SurfaceItemModelHandler(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ SurfaceItemModelHandler.
  - Qt tells when it has removed the C++ SurfaceItemModelHandler. Every call
    on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's SurfaceItemModelHandler that has no cute function yet,
    '__init__', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'SurfaceItemModelHandler'
  #  The part of Qt it is of, as another part has a class of its name too.
  __qt_part__ = 'QtGraphs'

  #  A C++ SurfaceItemModelHandler Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_SurfaceItemModelHandler'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's SurfaceItemModelHandler, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_proxy = Field()
  m_proxyArray = Field()
  m_xPosRole = Field()
  m_yPosRole = Field()
  m_zPosRole = Field()
  m_xPosPattern = Field()
  m_yPosPattern = Field()
  m_zPosPattern = Field()
  m_xPosReplace = Field()
  m_yPosReplace = Field()
  m_zPosReplace = Field()
  m_haveXPosPattern = Field()
  m_haveYPosPattern = Field()
  m_haveZPosPattern = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_proxy.GET
  def _getM_proxy(self) -> Optional[QItemModelSurfaceDataProxy]:
    """
    Reads Qt's data member 'QItemModelSurfaceDataProxy *
    SurfaceItemModelHandler::m_proxy'.
    """
    #  reads the data member QItemModelSurfaceDataProxy *
    #      SurfaceItemModelHandler::m_proxy
    address = self.uglySide.call(
        'ritual_get_23SurfaceItemModelHandler7m_proxy',
    )
    from . import QItemModelSurfaceDataProxy
    return QItemModelSurfaceDataProxy._cuteAt(address)

  @m_proxyArray.GET
  def _getM_proxyArray(self) -> QList[QList[QSurfaceDataItem]]:
    """
    Reads Qt's data member 'QSurfaceDataArray
    SurfaceItemModelHandler::m_proxyArray' in place: what it gives stands for
    the member itself, and a change made through it changes this
    SurfaceItemModelHandler. It keeps this object alive while it is held.
    """
    #  reads the data member QSurfaceDataArray
    #      SurfaceItemModelHandler::m_proxyArray
    address = self.uglySide.call(
        'ritual_get_23SurfaceItemModelHandler12m_proxyArray',
    )
    from . import QSurfaceDataItem
    return QList[QList[QSurfaceDataItem]]._cuteInside(address, self)

  @m_xPosRole.GET
  def _getM_xPosRole(self) -> int:
    """
    Reads Qt's data member 'int SurfaceItemModelHandler::m_xPosRole'.
    """
    #  reads the data member int SurfaceItemModelHandler::m_xPosRole
    return self.uglySide.call(
        'ritual_get_23SurfaceItemModelHandler10m_xPosRole',
    )

  @m_yPosRole.GET
  def _getM_yPosRole(self) -> int:
    """
    Reads Qt's data member 'int SurfaceItemModelHandler::m_yPosRole'.
    """
    #  reads the data member int SurfaceItemModelHandler::m_yPosRole
    return self.uglySide.call(
        'ritual_get_23SurfaceItemModelHandler10m_yPosRole',
    )

  @m_zPosRole.GET
  def _getM_zPosRole(self) -> int:
    """
    Reads Qt's data member 'int SurfaceItemModelHandler::m_zPosRole'.
    """
    #  reads the data member int SurfaceItemModelHandler::m_zPosRole
    return self.uglySide.call(
        'ritual_get_23SurfaceItemModelHandler10m_zPosRole',
    )

  @m_xPosPattern.GET
  def _getM_xPosPattern(self) -> QRegularExpression:
    """
    Reads Qt's data member 'QRegularExpression
    SurfaceItemModelHandler::m_xPosPattern' in place: what it gives stands
    for the member itself, and a change made through it changes this
    SurfaceItemModelHandler. It keeps this object alive while it is held.
    """
    #  reads the data member QRegularExpression
    #      SurfaceItemModelHandler::m_xPosPattern
    address = self.uglySide.call(
        'ritual_get_23SurfaceItemModelHandler13m_xPosPattern',
    )
    from ..QtCore import QRegularExpression
    return QRegularExpression._cuteInside(address, self)

  @m_yPosPattern.GET
  def _getM_yPosPattern(self) -> QRegularExpression:
    """
    Reads Qt's data member 'QRegularExpression
    SurfaceItemModelHandler::m_yPosPattern' in place: what it gives stands
    for the member itself, and a change made through it changes this
    SurfaceItemModelHandler. It keeps this object alive while it is held.
    """
    #  reads the data member QRegularExpression
    #      SurfaceItemModelHandler::m_yPosPattern
    address = self.uglySide.call(
        'ritual_get_23SurfaceItemModelHandler13m_yPosPattern',
    )
    from ..QtCore import QRegularExpression
    return QRegularExpression._cuteInside(address, self)

  @m_zPosPattern.GET
  def _getM_zPosPattern(self) -> QRegularExpression:
    """
    Reads Qt's data member 'QRegularExpression
    SurfaceItemModelHandler::m_zPosPattern' in place: what it gives stands
    for the member itself, and a change made through it changes this
    SurfaceItemModelHandler. It keeps this object alive while it is held.
    """
    #  reads the data member QRegularExpression
    #      SurfaceItemModelHandler::m_zPosPattern
    address = self.uglySide.call(
        'ritual_get_23SurfaceItemModelHandler13m_zPosPattern',
    )
    from ..QtCore import QRegularExpression
    return QRegularExpression._cuteInside(address, self)

  @m_xPosReplace.GET
  def _getM_xPosReplace(self) -> str:
    """
    Reads Qt's data member 'QString SurfaceItemModelHandler::m_xPosReplace'.
    """
    #  reads the data member QString SurfaceItemModelHandler::m_xPosReplace
    return self.uglySide.call(
        'ritual_get_23SurfaceItemModelHandler13m_xPosReplace',
    )

  @m_yPosReplace.GET
  def _getM_yPosReplace(self) -> str:
    """
    Reads Qt's data member 'QString SurfaceItemModelHandler::m_yPosReplace'.
    """
    #  reads the data member QString SurfaceItemModelHandler::m_yPosReplace
    return self.uglySide.call(
        'ritual_get_23SurfaceItemModelHandler13m_yPosReplace',
    )

  @m_zPosReplace.GET
  def _getM_zPosReplace(self) -> str:
    """
    Reads Qt's data member 'QString SurfaceItemModelHandler::m_zPosReplace'.
    """
    #  reads the data member QString SurfaceItemModelHandler::m_zPosReplace
    return self.uglySide.call(
        'ritual_get_23SurfaceItemModelHandler13m_zPosReplace',
    )

  @m_haveXPosPattern.GET
  def _getM_haveXPosPattern(self) -> bool:
    """
    Reads Qt's data member 'bool SurfaceItemModelHandler::m_haveXPosPattern'.
    """
    #  reads the data member bool SurfaceItemModelHandler::m_haveXPosPattern
    return self.uglySide.call(
        'ritual_get_23SurfaceItemModelHandler17m_haveXPosPattern',
    )

  @m_haveYPosPattern.GET
  def _getM_haveYPosPattern(self) -> bool:
    """
    Reads Qt's data member 'bool SurfaceItemModelHandler::m_haveYPosPattern'.
    """
    #  reads the data member bool SurfaceItemModelHandler::m_haveYPosPattern
    return self.uglySide.call(
        'ritual_get_23SurfaceItemModelHandler17m_haveYPosPattern',
    )

  @m_haveZPosPattern.GET
  def _getM_haveZPosPattern(self) -> bool:
    """
    Reads Qt's data member 'bool SurfaceItemModelHandler::m_haveZPosPattern'.
    """
    #  reads the data member bool SurfaceItemModelHandler::m_haveZPosPattern
    return self.uglySide.call(
        'ritual_get_23SurfaceItemModelHandler17m_haveZPosPattern',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *SurfaceItemModelHandler::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/surfaceitemmodelhandler.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *SurfaceItemModelHandler::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK23SurfaceItemModelHandler10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_proxy.SET
  def _setM_proxy(self, value: QItemModelSurfaceDataProxy) -> None:
    """
    Writes Qt's data member 'QItemModelSurfaceDataProxy *
    SurfaceItemModelHandler::m_proxy'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QItemModelSurfaceDataProxy
    if not isinstance(value, (QItemModelSurfaceDataProxy, NoneType)):
      raise TypeException(
          'm_proxy', value, QItemModelSurfaceDataProxy, NoneType)
    #  writes the data member QItemModelSurfaceDataProxy *
    #      SurfaceItemModelHandler::m_proxy
    self.uglySide.call(
        'ritual_set_23SurfaceItemModelHandler7m_proxy',
        self._addressOf(value),
    )

  @m_proxyArray.SET
  def _setM_proxyArray(self, value: QList[QList[QSurfaceDataItem]]) -> None:
    """
    Writes Qt's data member 'QSurfaceDataArray
    SurfaceItemModelHandler::m_proxyArray'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QSurfaceDataItem
    if isinstance(value, (list, tuple)):
      value = QList[QList[QSurfaceDataItem]](value)
    if not isinstance(value, QList[QList[QSurfaceDataItem]]):
      raise TypeException(
          'm_proxyArray', value, QList[QList[QSurfaceDataItem]])
    #  writes the data member QSurfaceDataArray
    #      SurfaceItemModelHandler::m_proxyArray
    self.uglySide.call(
        'ritual_set_23SurfaceItemModelHandler12m_proxyArray',
        self._valueOf(value),
    )

  @m_xPosRole.SET
  def _setM_xPosRole(self, value: int) -> None:
    """
    Writes Qt's data member 'int SurfaceItemModelHandler::m_xPosRole'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_xPosRole', value, int)
    #  writes the data member int SurfaceItemModelHandler::m_xPosRole
    self.uglySide.call(
        'ritual_set_23SurfaceItemModelHandler10m_xPosRole', value,
    )

  @m_yPosRole.SET
  def _setM_yPosRole(self, value: int) -> None:
    """
    Writes Qt's data member 'int SurfaceItemModelHandler::m_yPosRole'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_yPosRole', value, int)
    #  writes the data member int SurfaceItemModelHandler::m_yPosRole
    self.uglySide.call(
        'ritual_set_23SurfaceItemModelHandler10m_yPosRole', value,
    )

  @m_zPosRole.SET
  def _setM_zPosRole(self, value: int) -> None:
    """
    Writes Qt's data member 'int SurfaceItemModelHandler::m_zPosRole'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_zPosRole', value, int)
    #  writes the data member int SurfaceItemModelHandler::m_zPosRole
    self.uglySide.call(
        'ritual_set_23SurfaceItemModelHandler10m_zPosRole', value,
    )

  @m_xPosPattern.SET
  def _setM_xPosPattern(self, value: QRegularExpression) -> None:
    """
    Writes Qt's data member 'QRegularExpression
    SurfaceItemModelHandler::m_xPosPattern'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QRegularExpression
    if not isinstance(value, QRegularExpression):
      raise TypeException('m_xPosPattern', value, QRegularExpression)
    #  writes the data member QRegularExpression
    #      SurfaceItemModelHandler::m_xPosPattern
    self.uglySide.call(
        'ritual_set_23SurfaceItemModelHandler13m_xPosPattern',
        self._valueOf(value),
    )

  @m_yPosPattern.SET
  def _setM_yPosPattern(self, value: QRegularExpression) -> None:
    """
    Writes Qt's data member 'QRegularExpression
    SurfaceItemModelHandler::m_yPosPattern'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QRegularExpression
    if not isinstance(value, QRegularExpression):
      raise TypeException('m_yPosPattern', value, QRegularExpression)
    #  writes the data member QRegularExpression
    #      SurfaceItemModelHandler::m_yPosPattern
    self.uglySide.call(
        'ritual_set_23SurfaceItemModelHandler13m_yPosPattern',
        self._valueOf(value),
    )

  @m_zPosPattern.SET
  def _setM_zPosPattern(self, value: QRegularExpression) -> None:
    """
    Writes Qt's data member 'QRegularExpression
    SurfaceItemModelHandler::m_zPosPattern'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QRegularExpression
    if not isinstance(value, QRegularExpression):
      raise TypeException('m_zPosPattern', value, QRegularExpression)
    #  writes the data member QRegularExpression
    #      SurfaceItemModelHandler::m_zPosPattern
    self.uglySide.call(
        'ritual_set_23SurfaceItemModelHandler13m_zPosPattern',
        self._valueOf(value),
    )

  @m_xPosReplace.SET
  def _setM_xPosReplace(self, value: str) -> None:
    """
    Writes Qt's data member 'QString SurfaceItemModelHandler::m_xPosReplace'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_xPosReplace', value, str)
    #  writes the data member QString SurfaceItemModelHandler::m_xPosReplace
    self.uglySide.call(
        'ritual_set_23SurfaceItemModelHandler13m_xPosReplace', value,
    )

  @m_yPosReplace.SET
  def _setM_yPosReplace(self, value: str) -> None:
    """
    Writes Qt's data member 'QString SurfaceItemModelHandler::m_yPosReplace'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_yPosReplace', value, str)
    #  writes the data member QString SurfaceItemModelHandler::m_yPosReplace
    self.uglySide.call(
        'ritual_set_23SurfaceItemModelHandler13m_yPosReplace', value,
    )

  @m_zPosReplace.SET
  def _setM_zPosReplace(self, value: str) -> None:
    """
    Writes Qt's data member 'QString SurfaceItemModelHandler::m_zPosReplace'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_zPosReplace', value, str)
    #  writes the data member QString SurfaceItemModelHandler::m_zPosReplace
    self.uglySide.call(
        'ritual_set_23SurfaceItemModelHandler13m_zPosReplace', value,
    )

  @m_haveXPosPattern.SET
  def _setM_haveXPosPattern(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    SurfaceItemModelHandler::m_haveXPosPattern'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_haveXPosPattern', value, bool)
    #  writes the data member bool SurfaceItemModelHandler::m_haveXPosPattern
    self.uglySide.call(
        'ritual_set_23SurfaceItemModelHandler17m_haveXPosPattern', value,
    )

  @m_haveYPosPattern.SET
  def _setM_haveYPosPattern(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    SurfaceItemModelHandler::m_haveYPosPattern'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_haveYPosPattern', value, bool)
    #  writes the data member bool SurfaceItemModelHandler::m_haveYPosPattern
    self.uglySide.call(
        'ritual_set_23SurfaceItemModelHandler17m_haveYPosPattern', value,
    )

  @m_haveZPosPattern.SET
  def _setM_haveZPosPattern(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    SurfaceItemModelHandler::m_haveZPosPattern'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_haveZPosPattern', value, bool)
    #  writes the data member bool SurfaceItemModelHandler::m_haveZPosPattern
    self.uglySide.call(
        'ritual_set_23SurfaceItemModelHandler17m_haveZPosPattern', value,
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
    Qt's 'SurfaceItemModelHandler::SurfaceItemModelHandler(
    QItemModelSurfaceDataProxy *proxy, QObject *parent)': leans on
    'SurfaceItemModelHandler::qt_metacall(QMetaObject::Call, int, void**)',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'SurfaceItemModelHandler.__init__' has no cute function yet. Qt's "
        "'SurfaceItemModelHandler::SurfaceItemModelHandler(QItemModelSurface"
        "DataProxy *proxy, QObject *parent)': leans on "
        "'SurfaceItemModelHandler::qt_metacall(QMetaObject::Call, int, "
        "void**)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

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

  @overload(QModelIndex, QModelIndex)
  @overload(QModelIndex, QModelIndex, QList[int])
  def handleDataChanged(
      self,
      topLeft: QModelIndex,
      bottomRight: QModelIndex,
      roles: Optional[QList[int]] = None,
  ) -> None:
    """
    Calls Qt's 'void SurfaceItemModelHandler::handleDataChanged(const
    QModelIndex &topLeft, const QModelIndex &bottomRight, const QList<int>
    &roles)'.

    Qt's own words:
    https://doc.qt.io/qt-6/surfaceitemmodelhandler.html#handleDataChanged

    Parameters
    ----------

    topLeft : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    bottomRight : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    roles : Optional[QList[int]]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit. May be left out, as in Qt: a new
      'QList[int]()' is then passed on.
    """
    #  void SurfaceItemModelHandler::handleDataChanged(const QModelIndex
    #      &topLeft, const QModelIndex &bottomRight, const QList<int> &roles)
    if roles is None:
      roles = QList[int]()
    self.uglySide.call(
        'ritual_ZN23SurfaceItemModelHandler17handleDataChangedERK11QModelIn'
        'dexS2_RK5QListIiE',
        self._valueOf(topLeft), self._valueOf(bottomRight),
        self._valueOf(roles),
    )

  def resolveModel(self) -> None:
    """
    Calls Qt's 'void SurfaceItemModelHandler::resolveModel()'.

    Qt's own words:
    https://doc.qt.io/qt-6/surfaceitemmodelhandler.html#resolveModel
    """
    #  void SurfaceItemModelHandler::resolveModel()
    self.uglySide.call('ritual_ZN23SurfaceItemModelHandler12resolveModelEv')
