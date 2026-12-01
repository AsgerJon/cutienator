"""
QQuickPathViewAttached binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickpathview_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QQuickPathViewAttached to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..QtCore import QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QByteArray, QMetaObject, QVariant
  from . import QQuickPathView
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickPathViewAttached(QObject):
  """
  The cute side of Qt's QQuickPathViewAttached: a plain Python object
  standing in front of one C++ QQuickPathViewAttached.

  It is built on the cute 'QObject', as Qt's QQuickPathViewAttached is built
  on Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickPathViewAttached that has a ritual and that
  Python can call so far, 8 names in all: 'metaObject', 'view',
  'isCurrentItem', 'value', 'setValue', 'isOnPath', 'currentItemChanged',
  'pathChanged'. None can be made from Python: one comes out of a function of
  another class that gives one back. The data members of Qt's
  QQuickPathViewAttached that Python can read are attributes, 5 in all:
  'm_percent', 'm_view', 'm_metaobject', 'm_onPath', 'm_isCurrent'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuickPathViewAttached::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QQuickPathViewAttached::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QQuickPathViewAttached::~QQuickPathViewAttached()': the destructor:
    Python never removes a C++ QQuickPathViewAttached.

  What has no ritual
  ------------------

  6 of the 17 functions Qt declares: 3 leans on 'QQuickPathViewAttached; 2
  not a gap; 1 Qt's library has no name for it, and its code in Qt's source
  does not compile apart from its file.

  What to expect
  --------------

  - The C++ QQuickPathViewAttached is created at the first use, not by
    'QQuickPathViewAttached(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickPathViewAttached.
  - Qt tells when it has removed the C++ QQuickPathViewAttached. Every call
    on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QQuickPathViewAttached that has no cute function yet,
    '__init__', 'setIsCurrentItem', 'setOnPath', holds a function that raises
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
  __qt_class__ = 'QQuickPathViewAttached'
  #  The signals Qt declares in QQuickPathViewAttached, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = ('currentItemChanged', 'pathChanged')

  #  A C++ QQuickPathViewAttached Python makes is of a C++ class of ours, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickPathViewAttached'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickPathViewAttached, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_percent = Field()
  m_view = Field()
  m_metaobject = Field()
  m_onPath = Field()
  m_isCurrent = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_percent.GET
  def _getM_percent(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickPathViewAttached::m_percent'.
    """
    #  reads the data member qreal QQuickPathViewAttached::m_percent
    return self.uglySide.call(
        'ritual_get_22QQuickPathViewAttached9m_percent',
    )

  @m_view.GET
  def _getM_view(self) -> Optional[QQuickPathView]:
    """
    Reads Qt's data member 'QQuickPathView * QQuickPathViewAttached::m_view'.
    """
    #  reads the data member QQuickPathView * QQuickPathViewAttached::m_view
    address = self.uglySide.call(
        'ritual_get_22QQuickPathViewAttached6m_view',
    )
    from . import QQuickPathView
    return QQuickPathView._cuteAt(address)

  @m_metaobject.GET
  def _getM_metaobject(self) -> Optional[QQmlOpenMetaObject]:
    """
    Reads Qt's data member 'QQmlOpenMetaObject *
    QQuickPathViewAttached::m_metaobject'.
    """
    #  reads the data member QQmlOpenMetaObject *
    #      QQuickPathViewAttached::m_metaobject
    address = self.uglySide.call(
        'ritual_get_22QQuickPathViewAttached12m_metaobject',
    )
    from ..QtQml import QQmlOpenMetaObject
    return QQmlOpenMetaObject._cuteAt(address)

  @m_onPath.GET
  def _getM_onPath(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickPathViewAttached::m_onPath'.
    """
    #  reads the data member bool QQuickPathViewAttached::m_onPath
    return self.uglySide.call('ritual_get_22QQuickPathViewAttached8m_onPath')

  @m_isCurrent.GET
  def _getM_isCurrent(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickPathViewAttached::m_isCurrent'.
    """
    #  reads the data member bool QQuickPathViewAttached::m_isCurrent
    return self.uglySide.call(
        'ritual_get_22QQuickPathViewAttached11m_isCurrent',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuickPathViewAttached::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpathviewattached.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuickPathViewAttached::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK22QQuickPathViewAttached10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def view(self) -> Optional[QQuickPathView]:
    """
    Calls Qt's 'QQuickPathView *QQuickPathViewAttached::view() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpathviewattached.html#view

    Returns
    -------

    Optional[QQuickPathView]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickPathView *QQuickPathViewAttached::view() const
    address = self.uglySide.call('ritual_ZNK22QQuickPathViewAttached4viewEv')
    from . import QQuickPathView
    return QQuickPathView._cuteAt(address)

  def isCurrentItem(self) -> bool:
    """
    Calls Qt's 'bool QQuickPathViewAttached::isCurrentItem() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpathviewattached.html#isCurrentItem
    """
    #  bool QQuickPathViewAttached::isCurrentItem() const
    return self.uglySide.call(
        'ritual_ZNK22QQuickPathViewAttached13isCurrentItemEv',
    )

  @overload(QByteArray)
  def value(self, name: QByteArray) -> QVariant:
    """
    Calls Qt's 'QVariant QQuickPathViewAttached::value(const QByteArray
    &name) const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpathviewattached.html#value

    Parameters
    ----------

    name : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QQuickPathViewAttached::value(const QByteArray &name) const
    address = self.uglySide.call(
        'ritual_ZNK22QQuickPathViewAttached5valueERK10QByteArray',
        self._valueOf(name),
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  def isOnPath(self) -> bool:
    """
    Calls Qt's 'bool QQuickPathViewAttached::isOnPath() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpathviewattached.html#isOnPath
    """
    #  bool QQuickPathViewAttached::isOnPath() const
    return self.uglySide.call(
        'ritual_ZNK22QQuickPathViewAttached8isOnPathEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_percent.SET
  def _setM_percent(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickPathViewAttached::m_percent'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_percent', value, int, float)
    #  writes the data member qreal QQuickPathViewAttached::m_percent
    self.uglySide.call(
        'ritual_set_22QQuickPathViewAttached9m_percent', value,
    )

  @m_view.SET
  def _setM_view(self, value: QQuickPathView) -> None:
    """
    Writes Qt's data member 'QQuickPathView *
    QQuickPathViewAttached::m_view'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQuickPathView
    if not isinstance(value, (QQuickPathView, NoneType)):
      raise TypeException('m_view', value, QQuickPathView, NoneType)
    #  writes the data member QQuickPathView * QQuickPathViewAttached::m_view
    self.uglySide.call(
        'ritual_set_22QQuickPathViewAttached6m_view', self._addressOf(value),
    )

  @m_metaobject.SET
  def _setM_metaobject(self, value: QQmlOpenMetaObject) -> None:
    """
    Writes Qt's data member 'QQmlOpenMetaObject *
    QQuickPathViewAttached::m_metaobject'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtQml import QQmlOpenMetaObject
    if not isinstance(value, (QQmlOpenMetaObject, NoneType)):
      raise TypeException(
          'm_metaobject', value, QQmlOpenMetaObject, NoneType)
    #  writes the data member QQmlOpenMetaObject *
    #      QQuickPathViewAttached::m_metaobject
    self.uglySide.call(
        'ritual_set_22QQuickPathViewAttached12m_metaobject',
        self._addressOf(value),
    )

  @m_onPath.SET
  def _setM_onPath(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickPathViewAttached::m_onPath'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_onPath', value, bool)
    #  writes the data member bool QQuickPathViewAttached::m_onPath
    self.uglySide.call('ritual_set_22QQuickPathViewAttached8m_onPath', value)

  @m_isCurrent.SET
  def _setM_isCurrent(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickPathViewAttached::m_isCurrent'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_isCurrent', value, bool)
    #  writes the data member bool QQuickPathViewAttached::m_isCurrent
    self.uglySide.call(
        'ritual_set_22QQuickPathViewAttached11m_isCurrent', value,
    )

  @overload(QByteArray, QVariant)
  def setValue(self, name: QByteArray, val: QVariant) -> None:
    """
    Calls Qt's 'void QQuickPathViewAttached::setValue(const QByteArray &name,
    const QVariant &val)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpathviewattached.html#setValue

    Parameters
    ----------

    name : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    val : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void QQuickPathViewAttached::setValue(const QByteArray &name, const
    #      QVariant &val)
    self.uglySide.call(
        'ritual_ZN22QQuickPathViewAttached8setValueERK10QByteArrayRK8QVaria'
        'nt',
        self._valueOf(name), self._valueOf(val),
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
    Qt's 'QQuickPathViewAttached::QQuickPathViewAttached(QObject *parent)':
    Qt's library has no name for it, and its code in Qt's source does not
    compile apart from its file: use of undeclared identifier
    'qPathViewAttachedType'.
    """
    raise NotImplementedError(
        "'QQuickPathViewAttached.__init__' has no cute function yet. Qt's "
        "'QQuickPathViewAttached::QQuickPathViewAttached(QObject *parent)': "
        "Qt's library has no name for it, and its code in Qt's source does "
        "not compile apart from its file: use of undeclared identifier "
        "'qPathViewAttachedType'.")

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

  def currentItemChanged(self) -> None:
    """
    Calls Qt's 'void QQuickPathViewAttached::currentItemChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpathviewattached.html#currentItemChanged
    """
    #  void QQuickPathViewAttached::currentItemChanged()
    self.uglySide.call(
        'ritual_ZN22QQuickPathViewAttached18currentItemChangedEv',
    )

  def pathChanged(self) -> None:
    """
    Calls Qt's 'void QQuickPathViewAttached::pathChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpathviewattached.html#pathChanged
    """
    #  void QQuickPathViewAttached::pathChanged()
    self.uglySide.call('ritual_ZN22QQuickPathViewAttached11pathChangedEv')

  @staticmethod
  def setIsCurrentItem(*__, **_) -> Never:
    """
    Qt's 'void QQuickPathViewAttached::setIsCurrentItem(bool c)': leans on
    'QQuickPathViewAttached::currentItemChanged()', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickPathViewAttached.setIsCurrentItem' has no cute function "
        "yet. Qt's 'void QQuickPathViewAttached::setIsCurrentItem(bool c)': "
        "leans on 'QQuickPathViewAttached::currentItemChanged()', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def setOnPath(*__, **_) -> Never:
    """
    Qt's 'void QQuickPathViewAttached::setOnPath(bool on)': leans on
    'QQuickPathViewAttached::pathChanged()', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickPathViewAttached.setOnPath' has no cute function yet. Qt's "
        "'void QQuickPathViewAttached::setOnPath(bool on)': leans on "
        "'QQuickPathViewAttached::pathChanged()', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")
