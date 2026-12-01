"""
ScatterItemModelHandler binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGraphs/6.12.0/QtGraphs/private/scatteritemmodelhandler_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means ScatterItemModelHandler to be private: it declares the class in a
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
  from ..QtGui import QVector3D
  from . import QScatterDataItem
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QModelIndex = WAIT['QModelIndex']
  QScatterDataItem = WAIT['QtGraphs:QScatterDataItem']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class ScatterItemModelHandler(AbstractItemModelHandler):
  """
  The cute side of Qt's ScatterItemModelHandler: a plain Python object
  standing in front of one C++ ScatterItemModelHandler.

  It is built on the cute 'AbstractItemModelHandler', as Qt's
  ScatterItemModelHandler is built on Qt's AbstractItemModelHandler, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's ScatterItemModelHandler that has a ritual and that
  Python can call so far, 7 names in all: 'metaObject', 'handleDataChanged',
  'handleRowsInserted', 'handleRowsRemoved', 'resolveModel',
  'modelPosToScatterItem', 'modelDataToScale'. None can be made from Python:
  one comes out of a function of another class that gives one back. The data
  members of Qt's ScatterItemModelHandler that Python can read are
  attributes, 23 in all: 'm_proxy', 'm_proxyArray', 'm_xPosRole',
  'm_yPosRole', 'm_zPosRole', 'm_rotationRole', 'm_scaleArray',
  'm_scaleRole', 'm_xPosPattern', 'm_yPosPattern', 'm_zPosPattern',
  'm_rotationPattern', 'm_scalePattern', 'm_xPosReplace', 'm_yPosReplace',
  'm_zPosReplace', 'm_rotationReplace', 'm_scaleReplace',
  'm_haveXPosPattern', 'm_haveYPosPattern', 'm_haveZPosPattern',
  'm_haveRotationPattern', 'm_haveScalePattern'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *ScatterItemModelHandler::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int ScatterItemModelHandler::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'ScatterItemModelHandler::~ScatterItemModelHandler()': the
    destructor: Python never removes a C++ ScatterItemModelHandler.

  What has no ritual
  ------------------

  4 of the 14 functions Qt declares: 2 not a gap; 2 leans on
  'ScatterItemModelHandler.

  What to expect
  --------------

  - The C++ ScatterItemModelHandler is created at the first use, not by
    'ScatterItemModelHandler(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ ScatterItemModelHandler.
  - Qt tells when it has removed the C++ ScatterItemModelHandler. Every call
    on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's ScatterItemModelHandler that has no cute function yet,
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
  __qt_class__ = 'ScatterItemModelHandler'
  #  The part of Qt it is of, as another part has a class of its name too.
  __qt_part__ = 'QtGraphs'

  #  A C++ ScatterItemModelHandler Python makes is of a C++ class of ours, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_ScatterItemModelHandler'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's ScatterItemModelHandler, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_proxy = Field()
  m_proxyArray = Field()
  m_xPosRole = Field()
  m_yPosRole = Field()
  m_zPosRole = Field()
  m_rotationRole = Field()
  m_scaleArray = Field()
  m_scaleRole = Field()
  m_xPosPattern = Field()
  m_yPosPattern = Field()
  m_zPosPattern = Field()
  m_rotationPattern = Field()
  m_scalePattern = Field()
  m_xPosReplace = Field()
  m_yPosReplace = Field()
  m_zPosReplace = Field()
  m_rotationReplace = Field()
  m_scaleReplace = Field()
  m_haveXPosPattern = Field()
  m_haveYPosPattern = Field()
  m_haveZPosPattern = Field()
  m_haveRotationPattern = Field()
  m_haveScalePattern = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_proxy.GET
  def _getM_proxy(self) -> Optional[QItemModelScatterDataProxy]:
    """
    Reads Qt's data member 'QItemModelScatterDataProxy *
    ScatterItemModelHandler::m_proxy'.
    """
    #  reads the data member QItemModelScatterDataProxy *
    #      ScatterItemModelHandler::m_proxy
    address = self.uglySide.call(
        'ritual_get_23ScatterItemModelHandler7m_proxy',
    )
    from . import QItemModelScatterDataProxy
    return QItemModelScatterDataProxy._cuteAt(address)

  @m_proxyArray.GET
  def _getM_proxyArray(self) -> QList[QScatterDataItem]:
    """
    Reads Qt's data member 'QScatterDataArray
    ScatterItemModelHandler::m_proxyArray' in place: what it gives stands for
    the member itself, and a change made through it changes this
    ScatterItemModelHandler. It keeps this object alive while it is held.
    """
    #  reads the data member QScatterDataArray
    #      ScatterItemModelHandler::m_proxyArray
    address = self.uglySide.call(
        'ritual_get_23ScatterItemModelHandler12m_proxyArray',
    )
    from . import QScatterDataItem
    return QList[QScatterDataItem]._cuteInside(address, self)

  @m_xPosRole.GET
  def _getM_xPosRole(self) -> int:
    """
    Reads Qt's data member 'int ScatterItemModelHandler::m_xPosRole'.
    """
    #  reads the data member int ScatterItemModelHandler::m_xPosRole
    return self.uglySide.call(
        'ritual_get_23ScatterItemModelHandler10m_xPosRole',
    )

  @m_yPosRole.GET
  def _getM_yPosRole(self) -> int:
    """
    Reads Qt's data member 'int ScatterItemModelHandler::m_yPosRole'.
    """
    #  reads the data member int ScatterItemModelHandler::m_yPosRole
    return self.uglySide.call(
        'ritual_get_23ScatterItemModelHandler10m_yPosRole',
    )

  @m_zPosRole.GET
  def _getM_zPosRole(self) -> int:
    """
    Reads Qt's data member 'int ScatterItemModelHandler::m_zPosRole'.
    """
    #  reads the data member int ScatterItemModelHandler::m_zPosRole
    return self.uglySide.call(
        'ritual_get_23ScatterItemModelHandler10m_zPosRole',
    )

  @m_rotationRole.GET
  def _getM_rotationRole(self) -> int:
    """
    Reads Qt's data member 'int ScatterItemModelHandler::m_rotationRole'.
    """
    #  reads the data member int ScatterItemModelHandler::m_rotationRole
    return self.uglySide.call(
        'ritual_get_23ScatterItemModelHandler14m_rotationRole',
    )

  @m_scaleArray.GET
  def _getM_scaleArray(self) -> QList[QVector3D]:
    """
    Reads Qt's data member 'QList<QVector3D>
    ScatterItemModelHandler::m_scaleArray' in place: what it gives stands for
    the member itself, and a change made through it changes this
    ScatterItemModelHandler. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QVector3D>
    #      ScatterItemModelHandler::m_scaleArray
    address = self.uglySide.call(
        'ritual_get_23ScatterItemModelHandler12m_scaleArray',
    )
    from ..QtGui import QVector3D
    return QList[QVector3D]._cuteInside(address, self)

  @m_scaleRole.GET
  def _getM_scaleRole(self) -> int:
    """
    Reads Qt's data member 'int ScatterItemModelHandler::m_scaleRole'.
    """
    #  reads the data member int ScatterItemModelHandler::m_scaleRole
    return self.uglySide.call(
        'ritual_get_23ScatterItemModelHandler11m_scaleRole',
    )

  @m_xPosPattern.GET
  def _getM_xPosPattern(self) -> QRegularExpression:
    """
    Reads Qt's data member 'QRegularExpression
    ScatterItemModelHandler::m_xPosPattern' in place: what it gives stands
    for the member itself, and a change made through it changes this
    ScatterItemModelHandler. It keeps this object alive while it is held.
    """
    #  reads the data member QRegularExpression
    #      ScatterItemModelHandler::m_xPosPattern
    address = self.uglySide.call(
        'ritual_get_23ScatterItemModelHandler13m_xPosPattern',
    )
    from ..QtCore import QRegularExpression
    return QRegularExpression._cuteInside(address, self)

  @m_yPosPattern.GET
  def _getM_yPosPattern(self) -> QRegularExpression:
    """
    Reads Qt's data member 'QRegularExpression
    ScatterItemModelHandler::m_yPosPattern' in place: what it gives stands
    for the member itself, and a change made through it changes this
    ScatterItemModelHandler. It keeps this object alive while it is held.
    """
    #  reads the data member QRegularExpression
    #      ScatterItemModelHandler::m_yPosPattern
    address = self.uglySide.call(
        'ritual_get_23ScatterItemModelHandler13m_yPosPattern',
    )
    from ..QtCore import QRegularExpression
    return QRegularExpression._cuteInside(address, self)

  @m_zPosPattern.GET
  def _getM_zPosPattern(self) -> QRegularExpression:
    """
    Reads Qt's data member 'QRegularExpression
    ScatterItemModelHandler::m_zPosPattern' in place: what it gives stands
    for the member itself, and a change made through it changes this
    ScatterItemModelHandler. It keeps this object alive while it is held.
    """
    #  reads the data member QRegularExpression
    #      ScatterItemModelHandler::m_zPosPattern
    address = self.uglySide.call(
        'ritual_get_23ScatterItemModelHandler13m_zPosPattern',
    )
    from ..QtCore import QRegularExpression
    return QRegularExpression._cuteInside(address, self)

  @m_rotationPattern.GET
  def _getM_rotationPattern(self) -> QRegularExpression:
    """
    Reads Qt's data member 'QRegularExpression
    ScatterItemModelHandler::m_rotationPattern' in place: what it gives
    stands for the member itself, and a change made through it changes this
    ScatterItemModelHandler. It keeps this object alive while it is held.
    """
    #  reads the data member QRegularExpression
    #      ScatterItemModelHandler::m_rotationPattern
    address = self.uglySide.call(
        'ritual_get_23ScatterItemModelHandler17m_rotationPattern',
    )
    from ..QtCore import QRegularExpression
    return QRegularExpression._cuteInside(address, self)

  @m_scalePattern.GET
  def _getM_scalePattern(self) -> QRegularExpression:
    """
    Reads Qt's data member 'QRegularExpression
    ScatterItemModelHandler::m_scalePattern' in place: what it gives stands
    for the member itself, and a change made through it changes this
    ScatterItemModelHandler. It keeps this object alive while it is held.
    """
    #  reads the data member QRegularExpression
    #      ScatterItemModelHandler::m_scalePattern
    address = self.uglySide.call(
        'ritual_get_23ScatterItemModelHandler14m_scalePattern',
    )
    from ..QtCore import QRegularExpression
    return QRegularExpression._cuteInside(address, self)

  @m_xPosReplace.GET
  def _getM_xPosReplace(self) -> str:
    """
    Reads Qt's data member 'QString ScatterItemModelHandler::m_xPosReplace'.
    """
    #  reads the data member QString ScatterItemModelHandler::m_xPosReplace
    return self.uglySide.call(
        'ritual_get_23ScatterItemModelHandler13m_xPosReplace',
    )

  @m_yPosReplace.GET
  def _getM_yPosReplace(self) -> str:
    """
    Reads Qt's data member 'QString ScatterItemModelHandler::m_yPosReplace'.
    """
    #  reads the data member QString ScatterItemModelHandler::m_yPosReplace
    return self.uglySide.call(
        'ritual_get_23ScatterItemModelHandler13m_yPosReplace',
    )

  @m_zPosReplace.GET
  def _getM_zPosReplace(self) -> str:
    """
    Reads Qt's data member 'QString ScatterItemModelHandler::m_zPosReplace'.
    """
    #  reads the data member QString ScatterItemModelHandler::m_zPosReplace
    return self.uglySide.call(
        'ritual_get_23ScatterItemModelHandler13m_zPosReplace',
    )

  @m_rotationReplace.GET
  def _getM_rotationReplace(self) -> str:
    """
    Reads Qt's data member 'QString
    ScatterItemModelHandler::m_rotationReplace'.
    """
    #  reads the data member QString
    #      ScatterItemModelHandler::m_rotationReplace
    return self.uglySide.call(
        'ritual_get_23ScatterItemModelHandler17m_rotationReplace',
    )

  @m_scaleReplace.GET
  def _getM_scaleReplace(self) -> str:
    """
    Reads Qt's data member 'QString ScatterItemModelHandler::m_scaleReplace'.
    """
    #  reads the data member QString ScatterItemModelHandler::m_scaleReplace
    return self.uglySide.call(
        'ritual_get_23ScatterItemModelHandler14m_scaleReplace',
    )

  @m_haveXPosPattern.GET
  def _getM_haveXPosPattern(self) -> bool:
    """
    Reads Qt's data member 'bool ScatterItemModelHandler::m_haveXPosPattern'.
    """
    #  reads the data member bool ScatterItemModelHandler::m_haveXPosPattern
    return self.uglySide.call(
        'ritual_get_23ScatterItemModelHandler17m_haveXPosPattern',
    )

  @m_haveYPosPattern.GET
  def _getM_haveYPosPattern(self) -> bool:
    """
    Reads Qt's data member 'bool ScatterItemModelHandler::m_haveYPosPattern'.
    """
    #  reads the data member bool ScatterItemModelHandler::m_haveYPosPattern
    return self.uglySide.call(
        'ritual_get_23ScatterItemModelHandler17m_haveYPosPattern',
    )

  @m_haveZPosPattern.GET
  def _getM_haveZPosPattern(self) -> bool:
    """
    Reads Qt's data member 'bool ScatterItemModelHandler::m_haveZPosPattern'.
    """
    #  reads the data member bool ScatterItemModelHandler::m_haveZPosPattern
    return self.uglySide.call(
        'ritual_get_23ScatterItemModelHandler17m_haveZPosPattern',
    )

  @m_haveRotationPattern.GET
  def _getM_haveRotationPattern(self) -> bool:
    """
    Reads Qt's data member 'bool
    ScatterItemModelHandler::m_haveRotationPattern'.
    """
    #  reads the data member bool
    #      ScatterItemModelHandler::m_haveRotationPattern
    return self.uglySide.call(
        'ritual_get_23ScatterItemModelHandler21m_haveRotationPattern',
    )

  @m_haveScalePattern.GET
  def _getM_haveScalePattern(self) -> bool:
    """
    Reads Qt's data member 'bool
    ScatterItemModelHandler::m_haveScalePattern'.
    """
    #  reads the data member bool ScatterItemModelHandler::m_haveScalePattern
    return self.uglySide.call(
        'ritual_get_23ScatterItemModelHandler18m_haveScalePattern',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *ScatterItemModelHandler::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatteritemmodelhandler.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *ScatterItemModelHandler::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK23ScatterItemModelHandler10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_proxy.SET
  def _setM_proxy(self, value: QItemModelScatterDataProxy) -> None:
    """
    Writes Qt's data member 'QItemModelScatterDataProxy *
    ScatterItemModelHandler::m_proxy'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QItemModelScatterDataProxy
    if not isinstance(value, (QItemModelScatterDataProxy, NoneType)):
      raise TypeException(
          'm_proxy', value, QItemModelScatterDataProxy, NoneType)
    #  writes the data member QItemModelScatterDataProxy *
    #      ScatterItemModelHandler::m_proxy
    self.uglySide.call(
        'ritual_set_23ScatterItemModelHandler7m_proxy',
        self._addressOf(value),
    )

  @m_proxyArray.SET
  def _setM_proxyArray(self, value: QList[QScatterDataItem]) -> None:
    """
    Writes Qt's data member 'QScatterDataArray
    ScatterItemModelHandler::m_proxyArray'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QScatterDataItem
    if isinstance(value, (list, tuple)):
      value = QList[QScatterDataItem](value)
    if not isinstance(value, QList[QScatterDataItem]):
      raise TypeException('m_proxyArray', value, QList[QScatterDataItem])
    #  writes the data member QScatterDataArray
    #      ScatterItemModelHandler::m_proxyArray
    self.uglySide.call(
        'ritual_set_23ScatterItemModelHandler12m_proxyArray',
        self._valueOf(value),
    )

  @m_xPosRole.SET
  def _setM_xPosRole(self, value: int) -> None:
    """
    Writes Qt's data member 'int ScatterItemModelHandler::m_xPosRole'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_xPosRole', value, int)
    #  writes the data member int ScatterItemModelHandler::m_xPosRole
    self.uglySide.call(
        'ritual_set_23ScatterItemModelHandler10m_xPosRole', value,
    )

  @m_yPosRole.SET
  def _setM_yPosRole(self, value: int) -> None:
    """
    Writes Qt's data member 'int ScatterItemModelHandler::m_yPosRole'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_yPosRole', value, int)
    #  writes the data member int ScatterItemModelHandler::m_yPosRole
    self.uglySide.call(
        'ritual_set_23ScatterItemModelHandler10m_yPosRole', value,
    )

  @m_zPosRole.SET
  def _setM_zPosRole(self, value: int) -> None:
    """
    Writes Qt's data member 'int ScatterItemModelHandler::m_zPosRole'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_zPosRole', value, int)
    #  writes the data member int ScatterItemModelHandler::m_zPosRole
    self.uglySide.call(
        'ritual_set_23ScatterItemModelHandler10m_zPosRole', value,
    )

  @m_rotationRole.SET
  def _setM_rotationRole(self, value: int) -> None:
    """
    Writes Qt's data member 'int ScatterItemModelHandler::m_rotationRole'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_rotationRole', value, int)
    #  writes the data member int ScatterItemModelHandler::m_rotationRole
    self.uglySide.call(
        'ritual_set_23ScatterItemModelHandler14m_rotationRole', value,
    )

  @m_scaleArray.SET
  def _setM_scaleArray(self, value: QList[QVector3D]) -> None:
    """
    Writes Qt's data member 'QList<QVector3D>
    ScatterItemModelHandler::m_scaleArray'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if isinstance(value, (list, tuple)):
      value = QList[QVector3D](value)
    if not isinstance(value, QList[QVector3D]):
      raise TypeException('m_scaleArray', value, QList[QVector3D])
    #  writes the data member QList<QVector3D>
    #      ScatterItemModelHandler::m_scaleArray
    self.uglySide.call(
        'ritual_set_23ScatterItemModelHandler12m_scaleArray',
        self._valueOf(value),
    )

  @m_scaleRole.SET
  def _setM_scaleRole(self, value: int) -> None:
    """
    Writes Qt's data member 'int ScatterItemModelHandler::m_scaleRole'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_scaleRole', value, int)
    #  writes the data member int ScatterItemModelHandler::m_scaleRole
    self.uglySide.call(
        'ritual_set_23ScatterItemModelHandler11m_scaleRole', value,
    )

  @m_xPosPattern.SET
  def _setM_xPosPattern(self, value: QRegularExpression) -> None:
    """
    Writes Qt's data member 'QRegularExpression
    ScatterItemModelHandler::m_xPosPattern'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QRegularExpression
    if not isinstance(value, QRegularExpression):
      raise TypeException('m_xPosPattern', value, QRegularExpression)
    #  writes the data member QRegularExpression
    #      ScatterItemModelHandler::m_xPosPattern
    self.uglySide.call(
        'ritual_set_23ScatterItemModelHandler13m_xPosPattern',
        self._valueOf(value),
    )

  @m_yPosPattern.SET
  def _setM_yPosPattern(self, value: QRegularExpression) -> None:
    """
    Writes Qt's data member 'QRegularExpression
    ScatterItemModelHandler::m_yPosPattern'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QRegularExpression
    if not isinstance(value, QRegularExpression):
      raise TypeException('m_yPosPattern', value, QRegularExpression)
    #  writes the data member QRegularExpression
    #      ScatterItemModelHandler::m_yPosPattern
    self.uglySide.call(
        'ritual_set_23ScatterItemModelHandler13m_yPosPattern',
        self._valueOf(value),
    )

  @m_zPosPattern.SET
  def _setM_zPosPattern(self, value: QRegularExpression) -> None:
    """
    Writes Qt's data member 'QRegularExpression
    ScatterItemModelHandler::m_zPosPattern'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QRegularExpression
    if not isinstance(value, QRegularExpression):
      raise TypeException('m_zPosPattern', value, QRegularExpression)
    #  writes the data member QRegularExpression
    #      ScatterItemModelHandler::m_zPosPattern
    self.uglySide.call(
        'ritual_set_23ScatterItemModelHandler13m_zPosPattern',
        self._valueOf(value),
    )

  @m_rotationPattern.SET
  def _setM_rotationPattern(self, value: QRegularExpression) -> None:
    """
    Writes Qt's data member 'QRegularExpression
    ScatterItemModelHandler::m_rotationPattern'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QRegularExpression
    if not isinstance(value, QRegularExpression):
      raise TypeException('m_rotationPattern', value, QRegularExpression)
    #  writes the data member QRegularExpression
    #      ScatterItemModelHandler::m_rotationPattern
    self.uglySide.call(
        'ritual_set_23ScatterItemModelHandler17m_rotationPattern',
        self._valueOf(value),
    )

  @m_scalePattern.SET
  def _setM_scalePattern(self, value: QRegularExpression) -> None:
    """
    Writes Qt's data member 'QRegularExpression
    ScatterItemModelHandler::m_scalePattern'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QRegularExpression
    if not isinstance(value, QRegularExpression):
      raise TypeException('m_scalePattern', value, QRegularExpression)
    #  writes the data member QRegularExpression
    #      ScatterItemModelHandler::m_scalePattern
    self.uglySide.call(
        'ritual_set_23ScatterItemModelHandler14m_scalePattern',
        self._valueOf(value),
    )

  @m_xPosReplace.SET
  def _setM_xPosReplace(self, value: str) -> None:
    """
    Writes Qt's data member 'QString ScatterItemModelHandler::m_xPosReplace'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_xPosReplace', value, str)
    #  writes the data member QString ScatterItemModelHandler::m_xPosReplace
    self.uglySide.call(
        'ritual_set_23ScatterItemModelHandler13m_xPosReplace', value,
    )

  @m_yPosReplace.SET
  def _setM_yPosReplace(self, value: str) -> None:
    """
    Writes Qt's data member 'QString ScatterItemModelHandler::m_yPosReplace'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_yPosReplace', value, str)
    #  writes the data member QString ScatterItemModelHandler::m_yPosReplace
    self.uglySide.call(
        'ritual_set_23ScatterItemModelHandler13m_yPosReplace', value,
    )

  @m_zPosReplace.SET
  def _setM_zPosReplace(self, value: str) -> None:
    """
    Writes Qt's data member 'QString ScatterItemModelHandler::m_zPosReplace'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_zPosReplace', value, str)
    #  writes the data member QString ScatterItemModelHandler::m_zPosReplace
    self.uglySide.call(
        'ritual_set_23ScatterItemModelHandler13m_zPosReplace', value,
    )

  @m_rotationReplace.SET
  def _setM_rotationReplace(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    ScatterItemModelHandler::m_rotationReplace'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_rotationReplace', value, str)
    #  writes the data member QString
    #      ScatterItemModelHandler::m_rotationReplace
    self.uglySide.call(
        'ritual_set_23ScatterItemModelHandler17m_rotationReplace', value,
    )

  @m_scaleReplace.SET
  def _setM_scaleReplace(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    ScatterItemModelHandler::m_scaleReplace'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_scaleReplace', value, str)
    #  writes the data member QString ScatterItemModelHandler::m_scaleReplace
    self.uglySide.call(
        'ritual_set_23ScatterItemModelHandler14m_scaleReplace', value,
    )

  @m_haveXPosPattern.SET
  def _setM_haveXPosPattern(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    ScatterItemModelHandler::m_haveXPosPattern'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_haveXPosPattern', value, bool)
    #  writes the data member bool ScatterItemModelHandler::m_haveXPosPattern
    self.uglySide.call(
        'ritual_set_23ScatterItemModelHandler17m_haveXPosPattern', value,
    )

  @m_haveYPosPattern.SET
  def _setM_haveYPosPattern(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    ScatterItemModelHandler::m_haveYPosPattern'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_haveYPosPattern', value, bool)
    #  writes the data member bool ScatterItemModelHandler::m_haveYPosPattern
    self.uglySide.call(
        'ritual_set_23ScatterItemModelHandler17m_haveYPosPattern', value,
    )

  @m_haveZPosPattern.SET
  def _setM_haveZPosPattern(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    ScatterItemModelHandler::m_haveZPosPattern'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_haveZPosPattern', value, bool)
    #  writes the data member bool ScatterItemModelHandler::m_haveZPosPattern
    self.uglySide.call(
        'ritual_set_23ScatterItemModelHandler17m_haveZPosPattern', value,
    )

  @m_haveRotationPattern.SET
  def _setM_haveRotationPattern(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    ScatterItemModelHandler::m_haveRotationPattern'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_haveRotationPattern', value, bool)
    #  writes the data member bool
    #      ScatterItemModelHandler::m_haveRotationPattern
    self.uglySide.call(
        'ritual_set_23ScatterItemModelHandler21m_haveRotationPattern', value,
    )

  @m_haveScalePattern.SET
  def _setM_haveScalePattern(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    ScatterItemModelHandler::m_haveScalePattern'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_haveScalePattern', value, bool)
    #  writes the data member bool
    #      ScatterItemModelHandler::m_haveScalePattern
    self.uglySide.call(
        'ritual_set_23ScatterItemModelHandler18m_haveScalePattern', value,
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
    Qt's 'ScatterItemModelHandler::ScatterItemModelHandler(
    QItemModelScatterDataProxy *proxy, QObject *parent)': leans on
    'ScatterItemModelHandler::qt_metacall(QMetaObject::Call, int, void**)',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'ScatterItemModelHandler.__init__' has no cute function yet. Qt's "
        "'ScatterItemModelHandler::ScatterItemModelHandler(QItemModelScatter"
        "DataProxy *proxy, QObject *parent)': leans on "
        "'ScatterItemModelHandler::qt_metacall(QMetaObject::Call, int, "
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
    Calls Qt's 'void ScatterItemModelHandler::handleDataChanged(const
    QModelIndex &topLeft, const QModelIndex &bottomRight, const QList<int>
    &roles)'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatteritemmodelhandler.html#handleDataChanged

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
    #  void ScatterItemModelHandler::handleDataChanged(const QModelIndex
    #      &topLeft, const QModelIndex &bottomRight, const QList<int> &roles)
    if roles is None:
      roles = QList[int]()
    self.uglySide.call(
        'ritual_ZN23ScatterItemModelHandler17handleDataChangedERK11QModelIn'
        'dexS2_RK5QListIiE',
        self._valueOf(topLeft), self._valueOf(bottomRight),
        self._valueOf(roles),
    )

  @overload(QModelIndex, int, int)
  def handleRowsInserted(
      self,
      parent: QModelIndex,
      start: int,
      end: int,
  ) -> None:
    """
    Calls Qt's 'void ScatterItemModelHandler::handleRowsInserted(const
    QModelIndex &parent, int start, int end)'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatteritemmodelhandler.html#handleRowsInserted

    Parameters
    ----------

    parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    start : int
      Passed on as it is.

    end : int
      Passed on as it is.
    """
    #  void ScatterItemModelHandler::handleRowsInserted(const QModelIndex
    #      &parent, int start, int end)
    ritual = (
        'ritual_ZN23ScatterItemModelHandler18handleRowsInsertedERK11QModelI'
        'ndexii')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN23ScatterItemModelHandler18handleRowsInsertedERK11Q'
          'ModelIndexii')
    self.uglySide.call(ritual, self._valueOf(parent), start, end)

  @overload(QModelIndex, int, int)
  def handleRowsRemoved(
      self,
      parent: QModelIndex,
      start: int,
      end: int,
  ) -> None:
    """
    Calls Qt's 'void ScatterItemModelHandler::handleRowsRemoved(const
    QModelIndex &parent, int start, int end)'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatteritemmodelhandler.html#handleRowsRemoved

    Parameters
    ----------

    parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    start : int
      Passed on as it is.

    end : int
      Passed on as it is.
    """
    #  void ScatterItemModelHandler::handleRowsRemoved(const QModelIndex
    #      &parent, int start, int end)
    ritual = (
        'ritual_ZN23ScatterItemModelHandler17handleRowsRemovedERK11QModelIn'
        'dexii')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN23ScatterItemModelHandler17handleRowsRemovedERK11QM'
          'odelIndexii')
    self.uglySide.call(ritual, self._valueOf(parent), start, end)

  def resolveModel(self) -> None:
    """
    Calls Qt's 'void ScatterItemModelHandler::resolveModel()'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatteritemmodelhandler.html#resolveModel
    """
    #  void ScatterItemModelHandler::resolveModel()
    self.uglySide.call('ritual_ZN23ScatterItemModelHandler12resolveModelEv')

  @overload(int, int, QScatterDataItem)
  def modelPosToScatterItem(
      self,
      modelRow: int,
      modelColumn: int,
      item: QScatterDataItem,
  ) -> None:
    """
    Calls Qt's 'void ScatterItemModelHandler::modelPosToScatterItem(int
    modelRow, int modelColumn, QScatterDataItem &item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatteritemmodelhandler.html#modelPosToScatterItem

    Parameters
    ----------

    modelRow : int
      Passed on as it is.

    modelColumn : int
      Passed on as it is.

    item : QScatterDataItem
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void ScatterItemModelHandler::modelPosToScatterItem(int modelRow, int
    #      modelColumn, QScatterDataItem &item)
    self.uglySide.call(
        'ritual_ZN23ScatterItemModelHandler21modelPosToScatterItemEiiR16QSc'
        'atterDataItem',
        modelRow, modelColumn, self._addressOf(item),
    )

  @overload(int, int)
  def modelDataToScale(self, modelRow: int, modelColumn: int) -> QVector3D:
    """
    Calls Qt's 'QVector3D ScatterItemModelHandler::modelDataToScale(int
    modelRow, int modelColumn)'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatteritemmodelhandler.html#modelDataToScale

    Parameters
    ----------

    modelRow : int
      Passed on as it is.

    modelColumn : int
      Passed on as it is.

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  QVector3D ScatterItemModelHandler::modelDataToScale(int modelRow, int
    #      modelColumn)
    address = self.uglySide.call(
        'ritual_ZN23ScatterItemModelHandler16modelDataToScaleEii',
        modelRow, modelColumn,
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)
