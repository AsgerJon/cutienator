"""
QQmlVMEResolvedList binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlvmemetaobject_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QQmlVMEResolvedList to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QV4

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QObject
  from . import QQmlVMEMetaObject
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QObject = WAIT['QObject']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlVMEResolvedList(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlVMEResolvedList: a plain Python object standing
  in front of one C++ QQmlVMEResolvedList.

  What exists
  -----------

  Every function of Qt's QQmlVMEResolvedList that has a ritual and that
  Python can call so far, 11 names in all: 'metaObject', 'list', 'id',
  'isValid', 'append', 'replace', 'at', 'size', 'clear', 'removeLast',
  'activateSignal'. It can be made from Python, in 1 way; see '__init__'. The
  data members of Qt's QQmlVMEResolvedList that Python can read are
  attributes, 3 in all: 'm_metaObject', 'm_list', 'm_id'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlVMEResolvedList::~QQmlVMEResolvedList()': the destructor:
    Python never removes a C++ QQmlVMEResolvedList.

  What has no ritual
  ------------------

  4 of the 17 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ QQmlVMEResolvedList is created at the first use, not by
    'QQmlVMEResolvedList(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlVMEResolvedList.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlVMEResolvedList'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlVMEResolvedList, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_metaObject = Field()
  m_list = Field()
  m_id = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_metaObject.GET
  def _getM_metaObject(self) -> Optional[QQmlVMEMetaObject]:
    """
    Reads Qt's data member 'QQmlVMEMetaObject *
    QQmlVMEResolvedList::m_metaObject'.
    """
    #  reads the data member QQmlVMEMetaObject *
    #      QQmlVMEResolvedList::m_metaObject
    address = self.uglySide.call(
        'ritual_get_19QQmlVMEResolvedList12m_metaObject',
    )
    from . import QQmlVMEMetaObject
    return QQmlVMEMetaObject._cuteAt(address)

  @m_list.GET
  def _getM_list(self) -> Optional[QV4.Heap.Object]:
    """
    Reads Qt's data member 'QV4::Heap::Object * QQmlVMEResolvedList::m_list'.
    """
    #  reads the data member QV4::Heap::Object * QQmlVMEResolvedList::m_list
    address = self.uglySide.call('ritual_get_19QQmlVMEResolvedList6m_list')
    return QV4.Heap.Object._cuteAt(address)

  @m_id.GET
  def _getM_id(self) -> int:
    """
    Reads Qt's data member 'quintptr QQmlVMEResolvedList::m_id'.
    """
    #  reads the data member quintptr QQmlVMEResolvedList::m_id
    return self.uglySide.call('ritual_get_19QQmlVMEResolvedList4m_id')

  def metaObject(self) -> Optional[QQmlVMEMetaObject]:
    """
    Calls Qt's 'QQmlVMEMetaObject *QQmlVMEResolvedList::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlvmeresolvedlist.html#metaObject

    Returns
    -------

    Optional[QQmlVMEMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlVMEMetaObject *QQmlVMEResolvedList::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK19QQmlVMEResolvedList10metaObjectEv',
    )
    from . import QQmlVMEMetaObject
    return QQmlVMEMetaObject._cuteAt(address)

  def list(self) -> Optional[QV4.Heap.Object]:
    """
    Calls Qt's 'QV4::Heap::Object *QQmlVMEResolvedList::list() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlvmeresolvedlist.html#list

    Returns
    -------

    Optional[QV4.Heap.Object]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QV4::Heap::Object *QQmlVMEResolvedList::list() const
    address = self.uglySide.call('ritual_ZNK19QQmlVMEResolvedList4listEv')
    return QV4.Heap.Object._cuteAt(address)

  def id(self) -> int:
    """
    Calls Qt's 'quintptr QQmlVMEResolvedList::id() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlvmeresolvedlist.html#id
    """
    #  quintptr QQmlVMEResolvedList::id() const
    return self.uglySide.call('ritual_ZNK19QQmlVMEResolvedList2idEv')

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QQmlVMEResolvedList::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlvmeresolvedlist.html#isValid
    """
    #  bool QQmlVMEResolvedList::isValid() const
    return self.uglySide.call('ritual_ZNK19QQmlVMEResolvedList7isValidEv')

  @overload(int)
  def at(self, i: int) -> Optional[QObject]:
    """
    Calls Qt's 'QObject *QQmlVMEResolvedList::at(qsizetype i) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlvmeresolvedlist.html#at

    Parameters
    ----------

    i : int
      Passed on as it is.

    Returns
    -------

    Optional[QObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QObject *QQmlVMEResolvedList::at(qsizetype i) const
    address = self.uglySide.call('ritual_ZNK19QQmlVMEResolvedList2atEx', i)
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  def size(self) -> int:
    """
    Calls Qt's 'qsizetype QQmlVMEResolvedList::size() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlvmeresolvedlist.html#size
    """
    #  qsizetype QQmlVMEResolvedList::size() const
    return self.uglySide.call('ritual_ZNK19QQmlVMEResolvedList4sizeEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_metaObject.SET
  def _setM_metaObject(self, value: QQmlVMEMetaObject) -> None:
    """
    Writes Qt's data member 'QQmlVMEMetaObject *
    QQmlVMEResolvedList::m_metaObject'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQmlVMEMetaObject
    if not isinstance(value, (QQmlVMEMetaObject, NoneType)):
      raise TypeException('m_metaObject', value, QQmlVMEMetaObject, NoneType)
    #  writes the data member QQmlVMEMetaObject *
    #      QQmlVMEResolvedList::m_metaObject
    self.uglySide.call(
        'ritual_set_19QQmlVMEResolvedList12m_metaObject',
        self._addressOf(value),
    )

  @m_list.SET
  def _setM_list(self, value: QV4.Heap.Object) -> None:
    """
    Writes Qt's data member 'QV4::Heap::Object *
    QQmlVMEResolvedList::m_list'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.Heap.Object, NoneType)):
      raise TypeException('m_list', value, QV4.Heap.Object, NoneType)
    #  writes the data member QV4::Heap::Object * QQmlVMEResolvedList::m_list
    self.uglySide.call(
        'ritual_set_19QQmlVMEResolvedList6m_list', self._addressOf(value),
    )

  @m_id.SET
  def _setM_id(self, value: int) -> None:
    """
    Writes Qt's data member 'quintptr QQmlVMEResolvedList::m_id'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_id', value, int)
    #  writes the data member quintptr QQmlVMEResolvedList::m_id
    self.uglySide.call('ritual_set_19QQmlVMEResolvedList4m_id', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int)
  @overload(NoneType)
  def __init__(self, prop: Optional[int]) -> None:
    """
    Notes what was given, for Qt's
    'QQmlVMEResolvedList::QQmlVMEResolvedList(QQmlListProperty<QObject>
    *prop)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlvmeresolvedlist.html#QQmlVMEResolvedList

    Parameters
    ----------

    prop : Optional[int]
      The address of a 'QQmlListProperty<QObject>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.
    """
    #  QQmlVMEResolvedList::QQmlVMEResolvedList(QQmlListProperty<QObject>
    #      *prop)
    self._noteCreation(QQmlVMEResolvedList, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN19QQmlVMEResolvedListC1EP16QQmlListPropertyI7QObjectE',
        prop,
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

  @overload(QObject)
  @overload(NoneType)
  def append(self, o: Optional[QObject]) -> None:
    """
    Calls Qt's 'void QQmlVMEResolvedList::append(QObject *o) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlvmeresolvedlist.html#append

    Parameters
    ----------

    o : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlVMEResolvedList::append(QObject *o) const
    self.uglySide.call(
        'ritual_ZNK19QQmlVMEResolvedList6appendEP7QObject',
        self._addressOf(o, 'QObject'),
    )

  @overload(int, QObject)
  @overload(int, NoneType)
  def replace(self, i: int, o: Optional[QObject]) -> None:
    """
    Calls Qt's 'void QQmlVMEResolvedList::replace(qsizetype i, QObject *o)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlvmeresolvedlist.html#replace

    Parameters
    ----------

    i : int
      Passed on as it is.

    o : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlVMEResolvedList::replace(qsizetype i, QObject *o) const
    self.uglySide.call(
        'ritual_ZNK19QQmlVMEResolvedList7replaceExP7QObject',
        i, self._addressOf(o, 'QObject'),
    )

  def clear(self) -> None:
    """
    Calls Qt's 'void QQmlVMEResolvedList::clear() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlvmeresolvedlist.html#clear
    """
    #  void QQmlVMEResolvedList::clear() const
    self.uglySide.call('ritual_ZNK19QQmlVMEResolvedList5clearEv')

  def removeLast(self) -> None:
    """
    Calls Qt's 'void QQmlVMEResolvedList::removeLast() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlvmeresolvedlist.html#removeLast
    """
    #  void QQmlVMEResolvedList::removeLast() const
    self.uglySide.call('ritual_ZNK19QQmlVMEResolvedList10removeLastEv')

  def activateSignal(self) -> None:
    """
    Calls Qt's 'void QQmlVMEResolvedList::activateSignal() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlvmeresolvedlist.html#activateSignal
    """
    #  void QQmlVMEResolvedList::activateSignal() const
    self.uglySide.call('ritual_ZNK19QQmlVMEResolvedList14activateSignalEv')
