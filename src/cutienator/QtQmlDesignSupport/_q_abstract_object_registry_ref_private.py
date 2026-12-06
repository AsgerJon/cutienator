"""
QAbstractObjectRegistryRefPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlDesignSupport/6.12.0/QtQmlDesignSupport/private/qabstractobjectregistryref_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QAbstractObjectRegistryRefPrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QList, QObjectPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QObject
  from . import QAbstractObjectRegistryRef, QObjectRegistrySingleton
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QObject = WAIT['QObject']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAbstractObjectRegistryRefPrivate(QObjectPrivate):
  """
  The cute side of Qt's QAbstractObjectRegistryRefPrivate: a plain Python
  object standing in front of one C++ QAbstractObjectRegistryRefPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's
  QAbstractObjectRegistryRefPrivate is built on Qt's QObjectPrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QAbstractObjectRegistryRefPrivate that has a ritual
  and that Python can call so far, 12 names in all: 'q_func',
  'handleObjectAdded', 'handleObjectRemoved', 'key', 'handleInitialObjects',
  'registry', 'dataAppend', 'dataCount', 'dataAt', 'dataClear',
  'dataReplace', 'dataRemoveLast'. None can be made from Python: one comes
  out of a function of another class that gives one back. The data members of
  Qt's QAbstractObjectRegistryRefPrivate that Python can read are attributes,
  3 in all: 'm_key', 'm_data', 'm_registry'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QAbstractObjectRegistryRef
    *QAbstractObjectRegistryRefPrivate::q_func() const': takes in Python what
    'QAbstractObjectRegistryRef *QAbstractObjectRegistryRefPrivate::q_func()'
    takes.
  - Qt's 'writes the data member QPointer<QObjectRegistrySingleton>
    QAbstractObjectRegistryRefPrivate::m_registry': a data member of a type
    Python has no way to hand over yet.

  What has no ritual
  ------------------

  1 of the 14 functions Qt declares: 1 the class is abstract, so C++ cannot
  make one, and the Cute++ class does not fill in every function it leaves
  open.

  What to expect
  --------------

  - The C++ QAbstractObjectRegistryRefPrivate is created at the first use,
    not by 'QAbstractObjectRegistryRefPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QAbstractObjectRegistryRefPrivate.
  - Each name of Qt's QAbstractObjectRegistryRefPrivate that has no cute
    function yet, '__init__', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(int, QObject)
  @overload(int, NoneType)
  @overload(NoneType, QObject)
  @overload(NoneType, NoneType)
  def dataAppend(l: Optional[int], o: Optional[QObject]) -> None:
    """
    Calls Qt's 'void
    QAbstractObjectRegistryRefPrivate::dataAppend(QQmlListProperty<QObject>
    *l, QObject *o)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractobjectregistryrefprivate.html#dataAppend

    Parameters
    ----------

    l : Optional[int]
      The address of a 'QQmlListProperty<QObject>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.

    o : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QAbstractObjectRegistryRefPrivate::dataAppend(
    #      QQmlListProperty<QObject> *l, QObject *o)
    Rituals.callFrom(
        'QtQmlDesignSupport',
        'ritual_ZN33QAbstractObjectRegistryRefPrivate10dataAppendEP16QQmlLi'
        'stPropertyI7QObjectEPS1_',
        l, CuteMixin._addressOf(o, 'QObject'),
    )

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def dataCount(l: Optional[int]) -> int:
    """
    Calls Qt's 'qsizetype
    QAbstractObjectRegistryRefPrivate::dataCount(QQmlListProperty<QObject>
    *l)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractobjectregistryrefprivate.html#dataCount

    Parameters
    ----------

    l : Optional[int]
      The address of a 'QQmlListProperty<QObject>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.
    """
    #  qsizetype QAbstractObjectRegistryRefPrivate::dataCount(
    #      QQmlListProperty<QObject> *l)
    return Rituals.callFrom(
        'QtQmlDesignSupport',
        'ritual_ZN33QAbstractObjectRegistryRefPrivate9dataCountEP16QQmlList'
        'PropertyI7QObjectE',
        l,
    )

  @staticmethod
  @overload(int, int)
  @overload(NoneType, int)
  def dataAt(l: Optional[int], i: int) -> Optional[QObject]:
    """
    Calls Qt's 'QObject
    *QAbstractObjectRegistryRefPrivate::dataAt(QQmlListProperty<QObject> *l,
    qsizetype i)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractobjectregistryrefprivate.html#dataAt

    Parameters
    ----------

    l : Optional[int]
      The address of a 'QQmlListProperty<QObject>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.

    i : int
      Passed on as it is.

    Returns
    -------

    Optional[QObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QObject *QAbstractObjectRegistryRefPrivate::dataAt(
    #      QQmlListProperty<QObject> *l, qsizetype i)
    address = Rituals.callFrom(
        'QtQmlDesignSupport',
        'ritual_ZN33QAbstractObjectRegistryRefPrivate6dataAtEP16QQmlListPro'
        'pertyI7QObjectEx',
        l, i,
    )
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def dataClear(l: Optional[int]) -> None:
    """
    Calls Qt's 'void
    QAbstractObjectRegistryRefPrivate::dataClear(QQmlListProperty<QObject>
    *l)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractobjectregistryrefprivate.html#dataClear

    Parameters
    ----------

    l : Optional[int]
      The address of a 'QQmlListProperty<QObject>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.
    """
    #  void QAbstractObjectRegistryRefPrivate::dataClear(
    #      QQmlListProperty<QObject> *l)
    Rituals.callFrom(
        'QtQmlDesignSupport',
        'ritual_ZN33QAbstractObjectRegistryRefPrivate9dataClearEP16QQmlList'
        'PropertyI7QObjectE',
        l,
    )

  @staticmethod
  @overload(int, int, QObject)
  @overload(int, int, NoneType)
  @overload(NoneType, int, QObject)
  @overload(NoneType, int, NoneType)
  def dataReplace(l: Optional[int], i: int, o: Optional[QObject]) -> None:
    """
    Calls Qt's 'void
    QAbstractObjectRegistryRefPrivate::dataReplace(QQmlListProperty<QObject>
    *l, qsizetype i, QObject *o)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractobjectregistryrefprivate.html#dataReplace

    Parameters
    ----------

    l : Optional[int]
      The address of a 'QQmlListProperty<QObject>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.

    i : int
      Passed on as it is.

    o : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QAbstractObjectRegistryRefPrivate::dataReplace(
    #      QQmlListProperty<QObject> *l, qsizetype i, QObject *o)
    Rituals.callFrom(
        'QtQmlDesignSupport',
        'ritual_ZN33QAbstractObjectRegistryRefPrivate11dataReplaceEP16QQmlL'
        'istPropertyI7QObjectExPS1_',
        l, i, CuteMixin._addressOf(o, 'QObject'),
    )

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def dataRemoveLast(l: Optional[int]) -> None:
    """
    Calls Qt's 'void QAbstractObjectRegistryRefPrivate::dataRemoveLast(
    QQmlListProperty<QObject> *l)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractobjectregistryrefprivate.html

    Parameters
    ----------

    l : Optional[int]
      The address of a 'QQmlListProperty<QObject>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.
    """
    #  void QAbstractObjectRegistryRefPrivate::dataRemoveLast(
    #      QQmlListProperty<QObject> *l)
    Rituals.callFrom(
        'QtQmlDesignSupport',
        'ritual_ZN33QAbstractObjectRegistryRefPrivate14dataRemoveLastEP16QQ'
        'mlListPropertyI7QObjectE',
        l,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAbstractObjectRegistryRefPrivate'

  #  The functions Qt calls itself that QAbstractObjectRegistryRefPrivate is
  #  the first to declare. A class of a program built on it can write one
  #  anew, and Qt then calls that. For each name: the key C++ knows the
  #  function by, what it gives, and what it takes.
  __virtual_functions__ = {
      'handleObjectAdded': (
          ('_ZN33QAbstractObjectRegistryRefPrivate17handleObjectAddedEP7QOb'
           'ject',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCore:QObject'),
           )),
      ),
      'handleObjectRemoved': (
          ('_ZN33QAbstractObjectRegistryRefPrivate19handleObjectRemovedEP7Q'
           'Object',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCore:QObject'),
           )),
      ),
      'handleInitialObjects': (
          ('_ZN33QAbstractObjectRegistryRefPrivate20handleInitialObjectsEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QAbstractObjectRegistryRefPrivate, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_key = Field()
  m_data = Field()
  m_registry = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_key.GET
  def _getM_key(self) -> str:
    """
    Reads Qt's data member 'QString
    QAbstractObjectRegistryRefPrivate::m_key'.
    """
    #  reads the data member QString QAbstractObjectRegistryRefPrivate::m_key
    return self.uglySide.call(
        'ritual_get_33QAbstractObjectRegistryRefPrivate5m_key',
    )

  @m_data.GET
  def _getM_data(self) -> QList[QObject]:
    """
    Reads Qt's data member 'QList<QObject *>
    QAbstractObjectRegistryRefPrivate::m_data' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QAbstractObjectRegistryRefPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<QObject *>
    #      QAbstractObjectRegistryRefPrivate::m_data
    address = self.uglySide.call(
        'ritual_get_33QAbstractObjectRegistryRefPrivate6m_data',
    )
    from ..QtCore import QObject
    return QList[QObject]._cuteInside(address, self)

  @m_registry.GET
  def _getM_registry(self) -> Optional[QObjectRegistrySingleton]:
    """
    Reads Qt's data member 'QPointer<QObjectRegistrySingleton>
    QAbstractObjectRegistryRefPrivate::m_registry'.
    """
    #  reads the data member QPointer<QObjectRegistrySingleton>
    #      QAbstractObjectRegistryRefPrivate::m_registry
    address = self.uglySide.call(
        'ritual_get_33QAbstractObjectRegistryRefPrivate10m_registry',
    )
    from . import QObjectRegistrySingleton
    return QObjectRegistrySingleton._cuteAt(address)

  def key(self) -> str:
    """
    Calls Qt's 'QString QAbstractObjectRegistryRefPrivate::key() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractobjectregistryrefprivate.html#key

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QAbstractObjectRegistryRefPrivate::key() const
    return self.uglySide.call(
        'ritual_ZNK33QAbstractObjectRegistryRefPrivate3keyEv',
    )

  def registry(self) -> Optional[QObjectRegistrySingleton]:
    """
    Calls Qt's 'QObjectRegistrySingleton
    *QAbstractObjectRegistryRefPrivate::registry() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractobjectregistryrefprivate.html#registry

    Returns
    -------

    Optional[QObjectRegistrySingleton]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QObjectRegistrySingleton
    #      *QAbstractObjectRegistryRefPrivate::registry() const
    address = self.uglySide.call(
        'ritual_ZNK33QAbstractObjectRegistryRefPrivate8registryEv',
    )
    from . import QObjectRegistrySingleton
    return QObjectRegistrySingleton._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_key.SET
  def _setM_key(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QAbstractObjectRegistryRefPrivate::m_key'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_key', value, str)
    #  writes the data member QString
    #      QAbstractObjectRegistryRefPrivate::m_key
    self.uglySide.call(
        'ritual_set_33QAbstractObjectRegistryRefPrivate5m_key', value,
    )

  @m_data.SET
  def _setM_data(self, value: QList[QObject]) -> None:
    """
    Writes Qt's data member 'QList<QObject *>
    QAbstractObjectRegistryRefPrivate::m_data'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QObject
    if isinstance(value, (list, tuple)):
      value = QList[QObject](value)
    if not isinstance(value, QList[QObject]):
      raise TypeException('m_data', value, QList[QObject])
    #  writes the data member QList<QObject *>
    #      QAbstractObjectRegistryRefPrivate::m_data
    self.uglySide.call(
        'ritual_set_33QAbstractObjectRegistryRefPrivate6m_data',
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's
    'QAbstractObjectRegistryRefPrivate::QAbstractObjectRegistryRefPrivate(
    QQmlEngine *engine)': the class is abstract, so C++ cannot make one, and
    the Cute++ class does not fill in every function it leaves open.
    """
    raise NotImplementedError(
        "'QAbstractObjectRegistryRefPrivate.__init__' has no cute function "
        "yet. Qt's "
        "'QAbstractObjectRegistryRefPrivate::QAbstractObjectRegistryRefPriva"
        "te(QQmlEngine *engine)': the class is abstract, so C++ cannot make "
        "one, and the Cute++ class does not fill in every function it "
        "leaves open.")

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

  def q_func(self) -> Optional[QAbstractObjectRegistryRef]:
    """
    Calls Qt's 'QAbstractObjectRegistryRef
    *QAbstractObjectRegistryRefPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractobjectregistryrefprivate.html#q_func

    Returns
    -------

    Optional[QAbstractObjectRegistryRef]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstractObjectRegistryRef
    #      *QAbstractObjectRegistryRefPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN33QAbstractObjectRegistryRefPrivate6q_funcEv',
    )
    from . import QAbstractObjectRegistryRef
    return QAbstractObjectRegistryRef._cuteAt(address)

  @overload(QObject)
  @overload(NoneType)
  @abstract
  def handleObjectAdded(self, obj: Optional[QObject]) -> None:
    """
    Qt's 'void QAbstractObjectRegistryRefPrivate::handleObjectAdded(QObject
    *obj)', an abstract method: a class built on
    QAbstractObjectRegistryRefPrivate writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractobjectregistryrefprivate.html

    Parameters
    ----------

    obj : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(QObject)
  @overload(NoneType)
  @abstract
  def handleObjectRemoved(self, obj: Optional[QObject]) -> None:
    """
    Qt's 'void QAbstractObjectRegistryRefPrivate::handleObjectRemoved(QObject
    *obj)', an abstract method: a class built on
    QAbstractObjectRegistryRefPrivate writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractobjectregistryrefprivate.html

    Parameters
    ----------

    obj : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @abstract
  def handleInitialObjects(self) -> None:
    """
    Qt's 'void QAbstractObjectRegistryRefPrivate::handleInitialObjects()', an
    abstract method: a class built on QAbstractObjectRegistryRefPrivate
    writes it, and Qt calls what it wrote. worktoy's '@abstract' makes no
    object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractobjectregistryrefprivate.html
    """
