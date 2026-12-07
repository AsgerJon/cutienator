"""
QQuick3DInstanceList binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3D/6.12.0/QtQuick3D/private/qquick3dinstancing_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQuick3DInstanceList to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QList, QObject
from . import QQuick3DInstancing, QQuick3DObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

  from ..QtCore import QByteArray, QMetaObject
  from . import QQuick3DInstanceListEntry
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuick3DInstanceListEntry = WAIT['QQuick3DInstanceListEntry']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuick3DInstanceList(QQuick3DInstancing):
  """
  The cute side of Qt's QQuick3DInstanceList: a plain Python object standing
  in front of one C++ QQuick3DInstanceList.

  It is built on the cute 'QQuick3DInstancing', as Qt's QQuick3DInstanceList
  is built on Qt's QQuick3DInstancing, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuick3DInstanceList that has a ritual and that
  Python can call so far, 12 names in all: 'metaObject', 'tr',
  'getInstanceBuffer', 'instanceCount', 'instanceCountChanged',
  'handleInstanceChange', 'onInstanceDestroyed', 'generateInstanceData',
  'qmlAppendInstanceListEntry', 'qmlInstanceListEntryAt',
  'qmlInstanceListEntriesCount', 'qmlClearInstanceListEntries'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  QQuick3DInstanceList that Python can read are attributes, 3 in all:
  'm_dirty', 'm_instanceData', 'm_instances'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuick3DInstanceList::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QQuick3DInstanceList::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'QQuick3DInstanceList::~QQuick3DInstanceList()': the destructor:
    Python never removes a C++ QQuick3DInstanceList.
  - Qt's 'QQmlListProperty<QQuick3DInstanceListEntry>
    QQuick3DInstanceList::instances()': gives a type Python has no way to
    take yet.

  What has no ritual
  ------------------

  2 of the 19 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QQuick3DInstanceList is created at the first use, not by
    'QQuick3DInstanceList(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuick3DInstanceList.
  - Qt tells when it has removed the C++ QQuick3DInstanceList. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QQuick3DInstanceList that has no cute function yet,
    'instances', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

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
    Calls Qt's 'QString QQuick3DInstanceList::tr(const char *s, const char
    *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dinstancelist.html#tr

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
    #  QString QQuick3DInstanceList::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtQuick3D', 'ritual_ZN20QQuick3DInstanceList2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  @overload(int, QQuick3DInstanceListEntry)
  @overload(int, NoneType)
  @overload(NoneType, QQuick3DInstanceListEntry)
  @overload(NoneType, NoneType)
  def qmlAppendInstanceListEntry(
      list: Optional[int],
      material: Optional[QQuick3DInstanceListEntry],
  ) -> None:
    """
    Calls Qt's 'void QQuick3DInstanceList::qmlAppendInstanceListEntry(
    QQmlListProperty<QQuick3DInstanceListEntry> *list,
    QQuick3DInstanceListEntry *material)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dinstancelist.html

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QQuick3DInstanceListEntry>', which
      no cute class stands for, as a number: an int, passed on as it is. None
      is passed on as no address.

    material : Optional[QQuick3DInstanceListEntry]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DInstanceList::qmlAppendInstanceListEntry(
    #      QQmlListProperty<QQuick3DInstanceListEntry> *list,
    #      QQuick3DInstanceListEntry *material)
    Rituals.callFrom(
        'QtQuick3D',
        'ritual_ZN20QQuick3DInstanceList26qmlAppendInstanceListEntryEP16QQm'
        'lListPropertyI25QQuick3DInstanceListEntryEPS1_',
        list, CuteMixin._addressOf(material),
    )

  @staticmethod
  @overload(int, int)
  @overload(NoneType, int)
  def qmlInstanceListEntryAt(
      list: Optional[int],
      index: int,
  ) -> Optional[QQuick3DInstanceListEntry]:
    """
    Calls Qt's 'QQuick3DInstanceListEntry
    *QQuick3DInstanceList::qmlInstanceListEntryAt(
    QQmlListProperty<QQuick3DInstanceListEntry> *list, qsizetype index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dinstancelist.html#qmlInstanceListEntryAt

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QQuick3DInstanceListEntry>', which
      no cute class stands for, as a number: an int, passed on as it is. None
      is passed on as no address.

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[QQuick3DInstanceListEntry]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DInstanceListEntry
    #      *QQuick3DInstanceList::qmlInstanceListEntryAt(
    #      QQmlListProperty<QQuick3DInstanceListEntry> *list, qsizetype
    #      index)
    address = Rituals.callFrom(
        'QtQuick3D',
        'ritual_ZN20QQuick3DInstanceList22qmlInstanceListEntryAtEP16QQmlLis'
        'tPropertyI25QQuick3DInstanceListEntryEx',
        list, index,
    )
    from . import QQuick3DInstanceListEntry
    return QQuick3DInstanceListEntry._cuteAt(address)

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def qmlInstanceListEntriesCount(list: Optional[int]) -> int:
    """
    Calls Qt's 'qsizetype QQuick3DInstanceList::qmlInstanceListEntriesCount(
    QQmlListProperty<QQuick3DInstanceListEntry> *list)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dinstancelist.html

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QQuick3DInstanceListEntry>', which
      no cute class stands for, as a number: an int, passed on as it is. None
      is passed on as no address.
    """
    #  qsizetype QQuick3DInstanceList::qmlInstanceListEntriesCount(
    #      QQmlListProperty<QQuick3DInstanceListEntry> *list)
    return Rituals.callFrom(
        'QtQuick3D',
        'ritual_ZN20QQuick3DInstanceList27qmlInstanceListEntriesCountEP16QQ'
        'mlListPropertyI25QQuick3DInstanceListEntryE',
        list,
    )

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def qmlClearInstanceListEntries(list: Optional[int]) -> None:
    """
    Calls Qt's 'void QQuick3DInstanceList::qmlClearInstanceListEntries(
    QQmlListProperty<QQuick3DInstanceListEntry> *list)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dinstancelist.html

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QQuick3DInstanceListEntry>', which
      no cute class stands for, as a number: an int, passed on as it is. None
      is passed on as no address.
    """
    #  void QQuick3DInstanceList::qmlClearInstanceListEntries(
    #      QQmlListProperty<QQuick3DInstanceListEntry> *list)
    Rituals.callFrom(
        'QtQuick3D',
        'ritual_ZN20QQuick3DInstanceList27qmlClearInstanceListEntriesEP16QQ'
        'mlListPropertyI25QQuick3DInstanceListEntryE',
        list,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuick3DInstanceList'
  #  The signals Qt declares in QQuick3DInstanceList, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = ('instanceCountChanged',)

  #  A C++ QQuick3DInstanceList Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuick3DInstanceList'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuick3DInstanceList, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_dirty = Field()
  m_instanceData = Field()
  m_instances = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_dirty.GET
  def _getM_dirty(self) -> bool:
    """
    Reads Qt's data member 'bool QQuick3DInstanceList::m_dirty'.
    """
    #  reads the data member bool QQuick3DInstanceList::m_dirty
    return self.uglySide.call('ritual_get_20QQuick3DInstanceList7m_dirty')

  @m_instanceData.GET
  def _getM_instanceData(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QQuick3DInstanceList::m_instanceData'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QQuick3DInstanceList. It keeps this object alive
    while it is held.
    """
    #  reads the data member QByteArray QQuick3DInstanceList::m_instanceData
    address = self.uglySide.call(
        'ritual_get_20QQuick3DInstanceList14m_instanceData',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @m_instances.GET
  def _getM_instances(self) -> QList[QQuick3DInstanceListEntry]:
    """
    Reads Qt's data member 'QList<QQuick3DInstanceListEntry *>
    QQuick3DInstanceList::m_instances' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QQuick3DInstanceList. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QQuick3DInstanceListEntry *>
    #      QQuick3DInstanceList::m_instances
    address = self.uglySide.call(
        'ritual_get_20QQuick3DInstanceList11m_instances',
    )
    from . import QQuick3DInstanceListEntry
    return QList[QQuick3DInstanceListEntry]._cuteInside(address, self)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuick3DInstanceList::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dinstancelist.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuick3DInstanceList::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK20QQuick3DInstanceList10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def instanceCount(self) -> int:
    """
    Calls Qt's 'int QQuick3DInstanceList::instanceCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dinstancelist.html#instanceCount
    """
    #  int QQuick3DInstanceList::instanceCount() const
    return self.uglySide.call(
        'ritual_ZNK20QQuick3DInstanceList13instanceCountEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_dirty.SET
  def _setM_dirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuick3DInstanceList::m_dirty'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_dirty', value, bool)
    #  writes the data member bool QQuick3DInstanceList::m_dirty
    self.uglySide.call('ritual_set_20QQuick3DInstanceList7m_dirty', value)

  @m_instanceData.SET
  def _setM_instanceData(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QQuick3DInstanceList::m_instanceData'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('m_instanceData', value, QByteArray)
    #  writes the data member QByteArray QQuick3DInstanceList::m_instanceData
    self.uglySide.call(
        'ritual_set_20QQuick3DInstanceList14m_instanceData',
        self._valueOf(value),
    )

  @m_instances.SET
  def _setM_instances(self, value: QList[QQuick3DInstanceListEntry]) -> None:
    """
    Writes Qt's data member 'QList<QQuick3DInstanceListEntry *>
    QQuick3DInstanceList::m_instances'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQuick3DInstanceListEntry
    if isinstance(value, (list, tuple)):
      value = QList[QQuick3DInstanceListEntry](value)
    if not isinstance(value, QList[QQuick3DInstanceListEntry]):
      raise TypeException(
          'm_instances', value, QList[QQuick3DInstanceListEntry])
    #  writes the data member QList<QQuick3DInstanceListEntry *>
    #      QQuick3DInstanceList::m_instances
    self.uglySide.call(
        'ritual_set_20QQuick3DInstanceList11m_instances',
        self._valueOf(value),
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
  @overload(QQuick3DObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QQuick3DObject] = None) -> None:
    """
    Notes what was given, for Qt's
    'QQuick3DInstanceList::QQuick3DInstanceList(QQuick3DObject *parent)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dinstancelist.html#QQuick3DInstanceList

    Parameters
    ----------

    parent : Optional[QQuick3DObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQuick3DInstanceList::QQuick3DInstanceList(QQuick3DObject *parent)
    self._noteCreation(QQuick3DInstanceList, lambda: Rituals.callFrom(
        'QtQuick3D', 'ritual_ZN20QQuick3DInstanceListC1EP14QQuick3DObject',
        self._addressOf(parent),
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

  def getInstanceBuffer(self) -> Tuple[QByteArray, int]:
    """
    Calls Qt's 'QByteArray QQuick3DInstanceList::getInstanceBuffer(int
    *instanceCount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dinstancelist.html#getInstanceBuffer

    Returns
    -------

    Tuple[QByteArray, int]
      A new cute QByteArray around the copy Qt gave back. Python owns it.
      Then what Qt left in 'instanceCount'.
    """
    #  QByteArray QQuick3DInstanceList::getInstanceBuffer(int *instanceCount)
    instanceCount = ctypes.c_int()
    ritual = 'ritual_ZN20QQuick3DInstanceList17getInstanceBufferEPi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN20QQuick3DInstanceList17getInstanceBufferEPi'
    address = self.uglySide.call(ritual, ctypes.addressof(instanceCount))
    from ..QtCore import QByteArray
    given = QByteArray._cuteOwning(address)
    return given, instanceCount.value

  def instanceCountChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DInstanceList::instanceCountChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dinstancelist.html#instanceCountChanged
    """
    #  void QQuick3DInstanceList::instanceCountChanged()
    self.uglySide.call(
        'ritual_ZN20QQuick3DInstanceList20instanceCountChangedEv',
    )

  def handleInstanceChange(self) -> None:
    """
    Calls Qt's 'void QQuick3DInstanceList::handleInstanceChange()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dinstancelist.html#handleInstanceChange
    """
    #  void QQuick3DInstanceList::handleInstanceChange()
    self.uglySide.call(
        'ritual_ZN20QQuick3DInstanceList20handleInstanceChangeEv',
    )

  @overload(QObject)
  @overload(NoneType)
  def onInstanceDestroyed(self, object: Optional[QObject]) -> None:
    """
    Calls Qt's 'void QQuick3DInstanceList::onInstanceDestroyed(QObject
    *object)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dinstancelist.html#onInstanceDestroyed

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DInstanceList::onInstanceDestroyed(QObject *object)
    self.uglySide.call(
        'ritual_ZN20QQuick3DInstanceList19onInstanceDestroyedEP7QObject',
        self._addressOf(object, 'QObject'),
    )

  def generateInstanceData(self) -> None:
    """
    Calls Qt's 'void QQuick3DInstanceList::generateInstanceData()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dinstancelist.html#generateInstanceData
    """
    #  void QQuick3DInstanceList::generateInstanceData()
    self.uglySide.call(
        'ritual_ZN20QQuick3DInstanceList20generateInstanceDataEv',
    )

  @staticmethod
  def instances(*__, **_) -> Never:
    """
    Qt's 'QQmlListProperty<QQuick3DInstanceListEntry>
    QQuick3DInstanceList::instances()': gives a type Python has no way to
    take yet.
    """
    raise NotImplementedError(
        "'QQuick3DInstanceList.instances' has no cute function yet. Qt's "
        "'QQmlListProperty<QQuick3DInstanceListEntry> "
        "QQuick3DInstanceList::instances()': gives a type Python has no way "
        "to take yet.")
