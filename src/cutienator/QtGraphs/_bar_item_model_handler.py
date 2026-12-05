"""
BarItemModelHandler binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGraphs/6.12.0/QtGraphs/private/baritemmodelhandler_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means BarItemModelHandler to be private: it declares the class in a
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


class BarItemModelHandler(AbstractItemModelHandler):
  """
  The cute side of Qt's BarItemModelHandler: a plain Python object standing
  in front of one C++ BarItemModelHandler.

  It is built on the cute 'AbstractItemModelHandler', as Qt's
  BarItemModelHandler is built on Qt's AbstractItemModelHandler, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's BarItemModelHandler that has a ritual and that
  Python can call so far, 3 names in all: 'metaObject', 'handleDataChanged',
  'resolveModel'. None can be made from Python: one comes out of a function
  of another class that gives one back. The data members of Qt's
  BarItemModelHandler that Python can read are attributes, 11 in all:
  'm_proxy', 'm_proxyArray', 'm_columnCount', 'm_valueRole',
  'm_rotationRole', 'm_valuePattern', 'm_rotationPattern', 'm_valueReplace',
  'm_rotationReplace', 'm_haveValuePattern', 'm_haveRotationPattern'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *BarItemModelHandler::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int BarItemModelHandler::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'BarItemModelHandler::~BarItemModelHandler()': the destructor:
    Python never removes a C++ BarItemModelHandler.

  What has no ritual
  ------------------

  4 of the 10 functions Qt declares: 2 not a gap; 2 leans on
  'BarItemModelHandler.

  What to expect
  --------------

  - The C++ BarItemModelHandler is created at the first use, not by
    'BarItemModelHandler(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ BarItemModelHandler.
  - Qt tells when it has removed the C++ BarItemModelHandler. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's BarItemModelHandler that has no cute function yet,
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
  __qt_class__ = 'BarItemModelHandler'
  #  The part of Qt it is of, as another part has a class of its name too.
  __qt_part__ = 'QtGraphs'

  #  A C++ BarItemModelHandler Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_BarItemModelHandler'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's BarItemModelHandler, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_proxy = Field()
  m_proxyArray = Field()
  m_columnCount = Field()
  m_valueRole = Field()
  m_rotationRole = Field()
  m_valuePattern = Field()
  m_rotationPattern = Field()
  m_valueReplace = Field()
  m_rotationReplace = Field()
  m_haveValuePattern = Field()
  m_haveRotationPattern = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_proxy.GET
  def _getM_proxy(self) -> Optional[QItemModelBarDataProxy]:
    """
    Reads Qt's data member 'QItemModelBarDataProxy *
    BarItemModelHandler::m_proxy'.
    """
    #  reads the data member QItemModelBarDataProxy *
    #      BarItemModelHandler::m_proxy
    address = self.uglySide.call('ritual_get_19BarItemModelHandler7m_proxy')
    from . import QItemModelBarDataProxy
    return QItemModelBarDataProxy._cuteAt(address)

  @m_proxyArray.GET
  def _getM_proxyArray(self) -> QList[QList[QBarDataItem]]:
    """
    Reads Qt's data member 'QBarDataArray BarItemModelHandler::m_proxyArray'
    in place: what it gives stands for the member itself, and a change made
    through it changes this BarItemModelHandler. It keeps this object alive
    while it is held.
    """
    #  reads the data member QBarDataArray BarItemModelHandler::m_proxyArray
    address = self.uglySide.call(
        'ritual_get_19BarItemModelHandler12m_proxyArray',
    )
    from . import QBarDataItem
    return QList[QList[QBarDataItem]]._cuteInside(address, self)

  @m_columnCount.GET
  def _getM_columnCount(self) -> int:
    """
    Reads Qt's data member 'qsizetype BarItemModelHandler::m_columnCount'.
    """
    #  reads the data member qsizetype BarItemModelHandler::m_columnCount
    return self.uglySide.call(
        'ritual_get_19BarItemModelHandler13m_columnCount',
    )

  @m_valueRole.GET
  def _getM_valueRole(self) -> int:
    """
    Reads Qt's data member 'int BarItemModelHandler::m_valueRole'.
    """
    #  reads the data member int BarItemModelHandler::m_valueRole
    return self.uglySide.call(
        'ritual_get_19BarItemModelHandler11m_valueRole',
    )

  @m_rotationRole.GET
  def _getM_rotationRole(self) -> int:
    """
    Reads Qt's data member 'int BarItemModelHandler::m_rotationRole'.
    """
    #  reads the data member int BarItemModelHandler::m_rotationRole
    return self.uglySide.call(
        'ritual_get_19BarItemModelHandler14m_rotationRole',
    )

  @m_valuePattern.GET
  def _getM_valuePattern(self) -> QRegularExpression:
    """
    Reads Qt's data member 'QRegularExpression
    BarItemModelHandler::m_valuePattern' in place: what it gives stands for
    the member itself, and a change made through it changes this
    BarItemModelHandler. It keeps this object alive while it is held.
    """
    #  reads the data member QRegularExpression
    #      BarItemModelHandler::m_valuePattern
    address = self.uglySide.call(
        'ritual_get_19BarItemModelHandler14m_valuePattern',
    )
    from ..QtCore import QRegularExpression
    return QRegularExpression._cuteInside(address, self)

  @m_rotationPattern.GET
  def _getM_rotationPattern(self) -> QRegularExpression:
    """
    Reads Qt's data member 'QRegularExpression
    BarItemModelHandler::m_rotationPattern' in place: what it gives stands
    for the member itself, and a change made through it changes this
    BarItemModelHandler. It keeps this object alive while it is held.
    """
    #  reads the data member QRegularExpression
    #      BarItemModelHandler::m_rotationPattern
    address = self.uglySide.call(
        'ritual_get_19BarItemModelHandler17m_rotationPattern',
    )
    from ..QtCore import QRegularExpression
    return QRegularExpression._cuteInside(address, self)

  @m_valueReplace.GET
  def _getM_valueReplace(self) -> str:
    """
    Reads Qt's data member 'QString BarItemModelHandler::m_valueReplace'.
    """
    #  reads the data member QString BarItemModelHandler::m_valueReplace
    return self.uglySide.call(
        'ritual_get_19BarItemModelHandler14m_valueReplace',
    )

  @m_rotationReplace.GET
  def _getM_rotationReplace(self) -> str:
    """
    Reads Qt's data member 'QString BarItemModelHandler::m_rotationReplace'.
    """
    #  reads the data member QString BarItemModelHandler::m_rotationReplace
    return self.uglySide.call(
        'ritual_get_19BarItemModelHandler17m_rotationReplace',
    )

  @m_haveValuePattern.GET
  def _getM_haveValuePattern(self) -> bool:
    """
    Reads Qt's data member 'bool BarItemModelHandler::m_haveValuePattern'.
    """
    #  reads the data member bool BarItemModelHandler::m_haveValuePattern
    return self.uglySide.call(
        'ritual_get_19BarItemModelHandler18m_haveValuePattern',
    )

  @m_haveRotationPattern.GET
  def _getM_haveRotationPattern(self) -> bool:
    """
    Reads Qt's data member 'bool BarItemModelHandler::m_haveRotationPattern'.
    """
    #  reads the data member bool BarItemModelHandler::m_haveRotationPattern
    return self.uglySide.call(
        'ritual_get_19BarItemModelHandler21m_haveRotationPattern',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *BarItemModelHandler::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/baritemmodelhandler.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *BarItemModelHandler::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK19BarItemModelHandler10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_proxy.SET
  def _setM_proxy(self, value: QItemModelBarDataProxy) -> None:
    """
    Writes Qt's data member 'QItemModelBarDataProxy *
    BarItemModelHandler::m_proxy'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QItemModelBarDataProxy
    if not isinstance(value, (QItemModelBarDataProxy, NoneType)):
      raise TypeException('m_proxy', value, QItemModelBarDataProxy, NoneType)
    #  writes the data member QItemModelBarDataProxy *
    #      BarItemModelHandler::m_proxy
    self.uglySide.call(
        'ritual_set_19BarItemModelHandler7m_proxy', self._addressOf(value),
    )

  @m_proxyArray.SET
  def _setM_proxyArray(self, value: QList[QList[QBarDataItem]]) -> None:
    """
    Writes Qt's data member 'QBarDataArray
    BarItemModelHandler::m_proxyArray'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QBarDataItem
    if isinstance(value, (list, tuple)):
      value = QList[QList[QBarDataItem]](value)
    if not isinstance(value, QList[QList[QBarDataItem]]):
      raise TypeException('m_proxyArray', value, QList[QList[QBarDataItem]])
    #  writes the data member QBarDataArray BarItemModelHandler::m_proxyArray
    self.uglySide.call(
        'ritual_set_19BarItemModelHandler12m_proxyArray',
        self._valueOf(value),
    )

  @m_columnCount.SET
  def _setM_columnCount(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype BarItemModelHandler::m_columnCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_columnCount', value, int)
    #  writes the data member qsizetype BarItemModelHandler::m_columnCount
    self.uglySide.call(
        'ritual_set_19BarItemModelHandler13m_columnCount', value,
    )

  @m_valueRole.SET
  def _setM_valueRole(self, value: int) -> None:
    """
    Writes Qt's data member 'int BarItemModelHandler::m_valueRole'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_valueRole', value, int)
    #  writes the data member int BarItemModelHandler::m_valueRole
    self.uglySide.call(
        'ritual_set_19BarItemModelHandler11m_valueRole', value,
    )

  @m_rotationRole.SET
  def _setM_rotationRole(self, value: int) -> None:
    """
    Writes Qt's data member 'int BarItemModelHandler::m_rotationRole'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_rotationRole', value, int)
    #  writes the data member int BarItemModelHandler::m_rotationRole
    self.uglySide.call(
        'ritual_set_19BarItemModelHandler14m_rotationRole', value,
    )

  @m_valuePattern.SET
  def _setM_valuePattern(self, value: QRegularExpression) -> None:
    """
    Writes Qt's data member 'QRegularExpression
    BarItemModelHandler::m_valuePattern'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtCore import QRegularExpression
    if not isinstance(value, QRegularExpression):
      raise TypeException('m_valuePattern', value, QRegularExpression)
    #  writes the data member QRegularExpression
    #      BarItemModelHandler::m_valuePattern
    self.uglySide.call(
        'ritual_set_19BarItemModelHandler14m_valuePattern',
        self._valueOf(value),
    )

  @m_rotationPattern.SET
  def _setM_rotationPattern(self, value: QRegularExpression) -> None:
    """
    Writes Qt's data member 'QRegularExpression
    BarItemModelHandler::m_rotationPattern'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QRegularExpression
    if not isinstance(value, QRegularExpression):
      raise TypeException('m_rotationPattern', value, QRegularExpression)
    #  writes the data member QRegularExpression
    #      BarItemModelHandler::m_rotationPattern
    self.uglySide.call(
        'ritual_set_19BarItemModelHandler17m_rotationPattern',
        self._valueOf(value),
    )

  @m_valueReplace.SET
  def _setM_valueReplace(self, value: str) -> None:
    """
    Writes Qt's data member 'QString BarItemModelHandler::m_valueReplace'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_valueReplace', value, str)
    #  writes the data member QString BarItemModelHandler::m_valueReplace
    self.uglySide.call(
        'ritual_set_19BarItemModelHandler14m_valueReplace', value,
    )

  @m_rotationReplace.SET
  def _setM_rotationReplace(self, value: str) -> None:
    """
    Writes Qt's data member 'QString BarItemModelHandler::m_rotationReplace'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_rotationReplace', value, str)
    #  writes the data member QString BarItemModelHandler::m_rotationReplace
    self.uglySide.call(
        'ritual_set_19BarItemModelHandler17m_rotationReplace', value,
    )

  @m_haveValuePattern.SET
  def _setM_haveValuePattern(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool BarItemModelHandler::m_haveValuePattern'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_haveValuePattern', value, bool)
    #  writes the data member bool BarItemModelHandler::m_haveValuePattern
    self.uglySide.call(
        'ritual_set_19BarItemModelHandler18m_haveValuePattern', value,
    )

  @m_haveRotationPattern.SET
  def _setM_haveRotationPattern(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    BarItemModelHandler::m_haveRotationPattern'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_haveRotationPattern', value, bool)
    #  writes the data member bool BarItemModelHandler::m_haveRotationPattern
    self.uglySide.call(
        'ritual_set_19BarItemModelHandler21m_haveRotationPattern', value,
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
    Qt's 'BarItemModelHandler::BarItemModelHandler(QItemModelBarDataProxy
    *proxy, QObject *parent)': leans on
    'BarItemModelHandler::qt_metacall(QMetaObject::Call, int, void**)', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'BarItemModelHandler.__init__' has no cute function yet. Qt's "
        "'BarItemModelHandler::BarItemModelHandler(QItemModelBarDataProxy "
        "*proxy, QObject *parent)': leans on "
        "'BarItemModelHandler::qt_metacall(QMetaObject::Call, int, "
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
    Calls Qt's 'void BarItemModelHandler::handleDataChanged(const QModelIndex
    &topLeft, const QModelIndex &bottomRight, const QList<int> &roles)'.

    Qt's own words:
    https://doc.qt.io/qt-6/baritemmodelhandler.html#handleDataChanged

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
    #  void BarItemModelHandler::handleDataChanged(const QModelIndex
    #      &topLeft, const QModelIndex &bottomRight, const QList<int> &roles)
    if roles is None:
      roles = QList[int]()
    self.uglySide.call(
        'ritual_ZN19BarItemModelHandler17handleDataChangedERK11QModelIndexS'
        '2_RK5QListIiE',
        self._valueOf(topLeft), self._valueOf(bottomRight),
        self._valueOf(roles),
    )

  def resolveModel(self) -> None:
    """
    Calls Qt's 'void BarItemModelHandler::resolveModel()'.

    Qt's own words:
    https://doc.qt.io/qt-6/baritemmodelhandler.html#resolveModel
    """
    #  void BarItemModelHandler::resolveModel()
    self.uglySide.call('ritual_ZN19BarItemModelHandler12resolveModelEv')
