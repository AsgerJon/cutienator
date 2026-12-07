"""
QAbstractObjectRegistryRef binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlDesignSupport/qabstractobjectregistryref.h, Qt 6.12.0. Changes made
#  here are lost, save 'data', written by hand on 2026-12-07 and kept by
#  hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QEvent, QMetaObject
  from . import QAbstractObjectRegistryRefPrivate
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAbstractObjectRegistryRefPrivate = WAIT['QAbstractObjectRegistryRefPrivate']
  QEvent = WAIT['QEvent']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAbstractObjectRegistryRef(QObject):
  """
  The cute side of Qt's QAbstractObjectRegistryRef: a plain Python object
  standing in front of one C++ QAbstractObjectRegistryRef.

  It is built on the cute 'QObject', as Qt's QAbstractObjectRegistryRef is
  built on Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QAbstractObjectRegistryRef that has a ritual and
  that Python can call so far, 9 names in all: 'metaObject', 'tr', 'd_func',
  'key', 'setKey', 'event', 'keyChanged', 'dataChanged', 'data'. It can be
  made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QAbstractObjectRegistryRef::qt_metacast(const char *a0)': one
    of Qt's own inner workings.
  - Qt's 'int QAbstractObjectRegistryRef::qt_metacall(QMetaObject::Call a0,
    int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'const QAbstractObjectRegistryRefPrivate
    *QAbstractObjectRegistryRef::d_func() const': takes in Python what
    'QAbstractObjectRegistryRefPrivate *QAbstractObjectRegistryRef::d_func()'
    takes.
  - Qt's 'void QAbstractObjectRegistryRef::qt_qmlMarker_uncreatable()': one
    of Qt's own inner workings.
  - Qt's 'QAbstractObjectRegistryRef::~QAbstractObjectRegistryRef()': the
    destructor: Python never removes a C++ QAbstractObjectRegistryRef.

  What has no ritual
  ------------------

  2 of the 17 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QAbstractObjectRegistryRef is created at the first use, not by
    'QAbstractObjectRegistryRef(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QAbstractObjectRegistryRef.
  - Qt tells when it has removed the C++ QAbstractObjectRegistryRef. Every
    call on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - 'data' is written by hand: it gives a cute 'QQmlListProperty' of
    QObject, which reads as a sequence of Python and holds the object
    alive; see 'QQmlListProperty'.
  """

  #  The enums Qt writes inside QAbstractObjectRegistryRef, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class QmlIsUncreatable(CuteNum, scoped=True):
    """
    The enum 'QAbstractObjectRegistryRef::QmlIsUncreatable' of Qt, with the 1
    names Qt gives in it. C++ keeps these names inside the enum, so the class
    that holds the enum does not have them.
    """

    yes = Kee[int](1)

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
    Calls Qt's 'QString QAbstractObjectRegistryRef::tr(const char *s, const
    char *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractobjectregistryref.html#tr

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
    #  QString QAbstractObjectRegistryRef::tr(const char *s, const char *c,
    #      int n)
    return Rituals.callFrom(
        'QtQmlDesignSupport',
        'ritual_ZN26QAbstractObjectRegistryRef2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAbstractObjectRegistryRef'
  #  The signals Qt declares in QAbstractObjectRegistryRef, by name;
  #  'MetaCute' makes each a 'Signal'.
  __qt_signals__ = ('keyChanged', 'dataChanged')

  #  A C++ QAbstractObjectRegistryRef Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QAbstractObjectRegistryRef'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QAbstractObjectRegistryRef::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractobjectregistryref.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QAbstractObjectRegistryRef::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK26QAbstractObjectRegistryRef10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def key(self) -> str:
    """
    Calls Qt's 'QString QAbstractObjectRegistryRef::key() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractobjectregistryref.html#key

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QAbstractObjectRegistryRef::key() const
    return self.uglySide.call('ritual_ZNK26QAbstractObjectRegistryRef3keyEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str)
  def setKey(self, key: str) -> None:
    """
    Calls Qt's 'void QAbstractObjectRegistryRef::setKey(const QString &key)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractobjectregistryref.html#setKey

    Parameters
    ----------

    key : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QAbstractObjectRegistryRef::setKey(const QString &key)
    self.uglySide.call(
        'ritual_ZN26QAbstractObjectRegistryRef6setKeyERK7QString', key,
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

  @overload(QAbstractObjectRegistryRefPrivate)
  @overload(QAbstractObjectRegistryRefPrivate, QObject)
  @overload(QAbstractObjectRegistryRefPrivate, NoneType)
  def __init__(
      self,
      dd: QAbstractObjectRegistryRefPrivate,
      parent: Optional[QObject] = None,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QAbstractObjectRegistryRef::QAbstractObjectRegistryRef(
    QAbstractObjectRegistryRefPrivate &dd, QObject *parent)', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractobjectregistryref.html

    Parameters
    ----------

    dd : QAbstractObjectRegistryRefPrivate
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QAbstractObjectRegistryRef::QAbstractObjectRegistryRef(
    #      QAbstractObjectRegistryRefPrivate &dd, QObject *parent)
    self._noteCreation(QAbstractObjectRegistryRef, lambda: Rituals.callFrom(
        'QtQmlDesignSupport',
        'ritual_ZN26QAbstractObjectRegistryRefC1ER33QAbstractObjectRegistry'
        'RefPrivateP7QObject',
        self._addressOf(dd), self._addressOf(parent, 'QObject'),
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

  def d_func(self) -> Optional[QAbstractObjectRegistryRefPrivate]:
    """
    Calls Qt's 'QAbstractObjectRegistryRefPrivate
    *QAbstractObjectRegistryRef::d_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractobjectregistryref.html#d_func

    Returns
    -------

    Optional[QAbstractObjectRegistryRefPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstractObjectRegistryRefPrivate
    #      *QAbstractObjectRegistryRef::d_func()
    address = self.uglySide.call(
        'ritual_ZN26QAbstractObjectRegistryRef6d_funcEv',
    )
    from . import QAbstractObjectRegistryRefPrivate
    return QAbstractObjectRegistryRefPrivate._cuteAt(address)

  @overload(QEvent)
  @overload(NoneType)
  def event(self, event: Optional[QEvent]) -> bool:
    """
    Calls Qt's 'bool QAbstractObjectRegistryRef::event(QEvent *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractobjectregistryref.html#event

    Parameters
    ----------

    event : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QAbstractObjectRegistryRef::event(QEvent *a0)
    ritual = 'ritual_ZN26QAbstractObjectRegistryRef5eventEP6QEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN26QAbstractObjectRegistryRef5eventEP6QEvent'
    return self.uglySide.call(ritual, self._addressOf(event))

  @overload(str)
  def keyChanged(self, key: str) -> None:
    """
    Calls Qt's 'void QAbstractObjectRegistryRef::keyChanged(const QString
    &key)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractobjectregistryref.html#keyChanged

    Parameters
    ----------

    key : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QAbstractObjectRegistryRef::keyChanged(const QString &key)
    self.uglySide.call(
        'ritual_ZN26QAbstractObjectRegistryRef10keyChangedERK7QString', key,
    )

  def dataChanged(self) -> None:
    """
    Calls Qt's 'void QAbstractObjectRegistryRef::dataChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractobjectregistryref.html#dataChanged
    """
    #  void QAbstractObjectRegistryRef::dataChanged()
    self.uglySide.call(
        'ritual_ZN26QAbstractObjectRegistryRef11dataChangedEv',
    )

  def data(self) -> QQmlListProperty:
    """
    Calls Qt's 'QQmlListProperty<QObject>
    QAbstractObjectRegistryRef::data()'. Written by hand on 2026-12-07.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractobjectregistryref.html#data

    Returns
    -------

    QQmlListProperty
      A new cute QQmlListProperty of QObject around the copy Qt gave back,
      which Python owns. It holds this object alive; see
      'QQmlListProperty'.
    """
    from ..QtQml import QQmlListProperty
    #  QQmlListProperty<QObject> QAbstractObjectRegistryRef::data()
    address = self.uglySide.call(
        'ritual_ZN26QAbstractObjectRegistryRef4dataEv')
    return QQmlListProperty._cuteListOf(
        address, self, QObject, 'QtQmlDesignSupport',
        'ritual_drop_QAbstractObjectRegistryRef__QQmlListProperty_QObject')
