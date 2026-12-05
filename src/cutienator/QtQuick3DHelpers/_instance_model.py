"""
InstanceModel binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DHelpers/6.12.0/QtQuick3DHelpers/private/instancerepeater_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means InstanceModel to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QAbstractListModel, QHash, QMetaObject, QObject
from ..QtQuick3D import QQuick3DInstancing

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray, QModelIndex, QVariant
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QModelIndex = WAIT['QModelIndex']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class InstanceModel(QAbstractListModel):
  """
  The cute side of Qt's InstanceModel: a plain Python object standing in
  front of one C++ InstanceModel.

  It is built on the cute 'QAbstractListModel', as Qt's InstanceModel is
  built on Qt's QAbstractListModel, and has everything that class has.

  What exists
  -----------

  Every function of Qt's InstanceModel that has a ritual and that Python can
  call so far, 11 names in all: 'metaObject', 'tr', 'data', 'rowCount',
  'instancing', 'setInstancing', 'instanceData', 'roleNames', 'reset',
  'instancingChanged', 'ensureTable'. It can be made from Python, in 1 way;
  see '__init__'. The data members of Qt's InstanceModel that Python can read
  are attributes, 4 in all: 'm_instancing', 'm_instanceData', 'm_count',
  'm_tableConnection'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *InstanceModel::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int InstanceModel::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.

  What has no ritual
  ------------------

  2 of the 16 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ InstanceModel is created at the first use, not by
    'InstanceModel(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ InstanceModel.
  - Qt tells when it has removed the C++ InstanceModel. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  #  The enums Qt writes inside InstanceModel, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class Roles(CuteNum):
    """
    The enum 'InstanceModel::Roles' of Qt, with the 5 names Qt gives in it.
    """

    PositionRole = Kee[int](0)
    RotationRole = Kee[int](1)
    ScaleRole = Kee[int](2)
    ColorRole = Kee[int](3)
    CustomDataRole = Kee[int](4)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString InstanceModel::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/instancemodel.html#tr

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString InstanceModel::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtQuick3DHelpers', 'ritual_ZN13InstanceModel2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'InstanceModel'
  #  The signals Qt declares in InstanceModel, by name; 'MetaCute' makes each
  #  a 'Signal'.
  __qt_signals__ = ('instancingChanged',)

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's InstanceModel, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_instancing = Field()
  m_instanceData = Field()
  m_count = Field()
  m_tableConnection = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_instancing.GET
  def _getM_instancing(self) -> Optional[QQuick3DInstancing]:
    """
    Reads Qt's data member 'QQuick3DInstancing *
    InstanceModel::m_instancing'.
    """
    #  reads the data member QQuick3DInstancing * InstanceModel::m_instancing
    address = self.uglySide.call('ritual_get_13InstanceModel12m_instancing')
    return QQuick3DInstancing._cuteAt(address)

  @m_instanceData.GET
  def _getM_instanceData(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray InstanceModel::m_instanceData' in
    place: what it gives stands for the member itself, and a change made
    through it changes this InstanceModel. It keeps this object alive while
    it is held.
    """
    #  reads the data member QByteArray InstanceModel::m_instanceData
    address = self.uglySide.call(
        'ritual_get_13InstanceModel14m_instanceData',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @m_count.GET
  def _getM_count(self) -> int:
    """
    Reads Qt's data member 'int InstanceModel::m_count'.
    """
    #  reads the data member int InstanceModel::m_count
    return self.uglySide.call('ritual_get_13InstanceModel7m_count')

  @m_tableConnection.GET
  def _getM_tableConnection(self) -> QMetaObject.Connection:
    """
    Reads Qt's data member 'QMetaObject::Connection
    InstanceModel::m_tableConnection' in place: what it gives stands for the
    member itself, and a change made through it changes this InstanceModel.
    It keeps this object alive while it is held.
    """
    #  reads the data member QMetaObject::Connection
    #      InstanceModel::m_tableConnection
    address = self.uglySide.call(
        'ritual_get_13InstanceModel17m_tableConnection',
    )
    return QMetaObject.Connection._cuteInside(address, self)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *InstanceModel::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/instancemodel.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *InstanceModel::metaObject() const
    address = self.uglySide.call('ritual_ZNK13InstanceModel10metaObjectEv')
    return QMetaObject._cuteAt(address)

  @overload(QModelIndex, int)
  def data(self, index: QModelIndex, role: int) -> QVariant:
    """
    Calls Qt's 'QVariant InstanceModel::data(const QModelIndex &index, int
    role) const'.

    Qt's own words: https://doc.qt.io/qt-6/instancemodel.html#data

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    role : int
      Passed on as it is.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant InstanceModel::data(const QModelIndex &index, int role) const
    ritual = 'ritual_ZNK13InstanceModel4dataERK11QModelIndexi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK13InstanceModel4dataERK11QModelIndexi'
    address = self.uglySide.call(ritual, self._valueOf(index), role)
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  @overload(QModelIndex)
  def rowCount(self, parent: QModelIndex) -> int:
    """
    Calls Qt's 'int InstanceModel::rowCount(const QModelIndex &parent)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/instancemodel.html#rowCount

    Parameters
    ----------

    parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  int InstanceModel::rowCount(const QModelIndex &parent) const
    ritual = 'ritual_ZNK13InstanceModel8rowCountERK11QModelIndex'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK13InstanceModel8rowCountERK11QModelIndex'
    return self.uglySide.call(ritual, self._valueOf(parent))

  def instancing(self) -> Optional[QQuick3DInstancing]:
    """
    Calls Qt's 'QQuick3DInstancing *InstanceModel::instancing() const'.

    Qt's own words: https://doc.qt.io/qt-6/instancemodel.html#instancing

    Returns
    -------

    Optional[QQuick3DInstancing]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DInstancing *InstanceModel::instancing() const
    address = self.uglySide.call('ritual_ZNK13InstanceModel10instancingEv')
    return QQuick3DInstancing._cuteAt(address)

  @overload(int)
  def instanceData(
      self,
      index: int,
  ) -> Optional[QQuick3DInstancing.InstanceTableEntry]:
    """
    Calls Qt's 'const QQuick3DInstancing::InstanceTableEntry
    *InstanceModel::instanceData(int index) const'.

    Qt's own words: https://doc.qt.io/qt-6/instancemodel.html#instanceData

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[QQuick3DInstancing.InstanceTableEntry]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QQuick3DInstancing::InstanceTableEntry
    #      *InstanceModel::instanceData(int index) const
    address = self.uglySide.call(
        'ritual_ZNK13InstanceModel12instanceDataEi', index,
    )
    return QQuick3DInstancing.InstanceTableEntry._cuteAt(address)

  def roleNames(self) -> QHash[int, QByteArray]:
    """
    Calls Qt's 'QHash<int, QByteArray> InstanceModel::roleNames() const'.

    Qt's own words: https://doc.qt.io/qt-6/instancemodel.html#roleNames

    Returns
    -------

    QHash[int, QByteArray]
      A new cute map around the copy Qt gave back. Python owns it.
    """
    #  QHash<int, QByteArray> InstanceModel::roleNames() const
    ritual = 'ritual_ZNK13InstanceModel9roleNamesEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK13InstanceModel9roleNamesEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QByteArray
    return QHash[int, QByteArray]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_instancing.SET
  def _setM_instancing(self, value: QQuick3DInstancing) -> None:
    """
    Writes Qt's data member 'QQuick3DInstancing *
    InstanceModel::m_instancing'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QQuick3DInstancing, NoneType)):
      raise TypeException(
          'm_instancing', value, QQuick3DInstancing, NoneType)
    #  writes the data member QQuick3DInstancing *
    #      InstanceModel::m_instancing
    self.uglySide.call(
        'ritual_set_13InstanceModel12m_instancing', self._addressOf(value),
    )

  @m_instanceData.SET
  def _setM_instanceData(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray InstanceModel::m_instanceData'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('m_instanceData', value, QByteArray)
    #  writes the data member QByteArray InstanceModel::m_instanceData
    self.uglySide.call(
        'ritual_set_13InstanceModel14m_instanceData', self._valueOf(value),
    )

  @m_count.SET
  def _setM_count(self, value: int) -> None:
    """
    Writes Qt's data member 'int InstanceModel::m_count'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_count', value, int)
    #  writes the data member int InstanceModel::m_count
    self.uglySide.call('ritual_set_13InstanceModel7m_count', value)

  @m_tableConnection.SET
  def _setM_tableConnection(self, value: QMetaObject.Connection) -> None:
    """
    Writes Qt's data member 'QMetaObject::Connection
    InstanceModel::m_tableConnection'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QMetaObject.Connection):
      raise TypeException('m_tableConnection', value, QMetaObject.Connection)
    #  writes the data member QMetaObject::Connection
    #      InstanceModel::m_tableConnection
    self.uglySide.call(
        'ritual_set_13InstanceModel17m_tableConnection',
        self._valueOf(value),
    )

  @overload(QQuick3DInstancing)
  @overload(NoneType)
  def setInstancing(self, instancing: Optional[QQuick3DInstancing]) -> None:
    """
    Calls Qt's 'void InstanceModel::setInstancing(QQuick3DInstancing
    *instancing)'.

    Qt's own words: https://doc.qt.io/qt-6/instancemodel.html#setInstancing

    Parameters
    ----------

    instancing : Optional[QQuick3DInstancing]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void InstanceModel::setInstancing(QQuick3DInstancing *instancing)
    self.uglySide.call(
        'ritual_ZN13InstanceModel13setInstancingEP18QQuick3DInstancing',
        self._addressOf(instancing),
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

  @overload()
  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject] = None) -> None:
    """
    Notes what was given, for Qt's 'InstanceModel::InstanceModel(QObject
    *parent)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/instancemodel.html#InstanceModel

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  InstanceModel::InstanceModel(QObject *parent)
    self._noteCreation(InstanceModel, lambda: Rituals.callFrom(
        'QtQuick3DHelpers', 'ritual_ZN13InstanceModelC1EP7QObject',
        self._addressOf(parent, 'QObject'),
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

  def reset(self) -> None:
    """
    Calls Qt's 'void InstanceModel::reset()'.

    Qt's own words: https://doc.qt.io/qt-6/instancemodel.html#reset
    """
    #  void InstanceModel::reset()
    self.uglySide.call('ritual_ZN13InstanceModel5resetEv')

  def instancingChanged(self) -> None:
    """
    Calls Qt's 'void InstanceModel::instancingChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/instancemodel.html#instancingChanged
    """
    #  void InstanceModel::instancingChanged()
    self.uglySide.call('ritual_ZN13InstanceModel17instancingChangedEv')

  def ensureTable(self) -> None:
    """
    Calls Qt's 'void InstanceModel::ensureTable() const'.

    Qt's own words: https://doc.qt.io/qt-6/instancemodel.html#ensureTable
    """
    #  void InstanceModel::ensureTable() const
    self.uglySide.call('ritual_ZNK13InstanceModel11ensureTableEv')
