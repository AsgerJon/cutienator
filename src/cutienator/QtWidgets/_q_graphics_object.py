"""
QGraphicsObject binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/qgraphicsitem.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QHash, QList, QObject
from . import QGraphicsItem

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QEvent, QMetaObject
  from . import QGraphicsItemPrivate
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QEvent = WAIT['QEvent']
  QGraphicsItemPrivate = WAIT['QGraphicsItemPrivate']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QGraphicsObject(QObject, QGraphicsItem):
  """
  The cute side of Qt's QGraphicsObject: a plain Python object standing in
  front of one C++ QGraphicsObject.

  It is built on the cute 'QObject', as Qt's QGraphicsObject is built on Qt's
  QObject, and has everything that class has. It is built on the cute
  'QGraphicsItem' as well, as Qt's QGraphicsObject is built on Qt's
  QGraphicsItem too, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QGraphicsObject that has a ritual and that Python
  can call so far, 18 names in all: 'metaObject', 'tr', 'grabGesture',
  'ungrabGesture', 'updateMicroFocus', 'parentChanged', 'opacityChanged',
  'visibleChanged', 'enabledChanged', 'xChanged', 'yChanged', 'zChanged',
  'rotationChanged', 'scaleChanged', 'childrenChanged', 'widthChanged',
  'heightChanged', 'event'. It can be made from Python, in 2 ways; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QGraphicsObject::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int QGraphicsObject::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'QGraphicsObject::~QGraphicsObject()': the destructor: Python never
    removes a C++ QGraphicsObject.

  What has no ritual
  ------------------

  2 of the 25 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QGraphicsObject is created at the first use, not by
    'QGraphicsObject(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QGraphicsObject.
  - Qt tells when it has removed the C++ QGraphicsObject. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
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
    Calls Qt's 'QString QGraphicsObject::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsobject.html#tr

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
    #  QString QGraphicsObject::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtWidgets', 'ritual_ZN15QGraphicsObject2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGraphicsObject'
  #  The signals Qt declares in QGraphicsObject, by name; 'MetaCute' makes
  #  each a 'Signal'.
  __qt_signals__ = (
      'parentChanged', 'opacityChanged', 'visibleChanged', 'enabledChanged',
      'xChanged', 'yChanged', 'zChanged', 'rotationChanged', 'scaleChanged',
      'childrenChanged', 'widthChanged', 'heightChanged',
  )

  #  Qt's QGraphicsObject is built on more than one class. The part of a C++
  #  QGraphicsObject that belongs to a class after the first begins somewhere
  #  inside the object, and the ritual named for that class gives where; see
  #  'CuteMixin._addressAs'.
  __cast_rituals__ = {
      'QGraphicsItem': 'ritual_cast_QGraphicsObject_QGraphicsItem',
  }

  #  A C++ QGraphicsObject Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QGraphicsObject'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QGraphicsObject::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsobject.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QGraphicsObject::metaObject() const
    address = self.uglySide.call('ritual_ZNK15QGraphicsObject10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
  @overload(QGraphicsItem)
  @overload(NoneType)
  def __init__(self, parent: Optional[QGraphicsItem] = None) -> None:
    """
    Notes what was given, for Qt's
    'QGraphicsObject::QGraphicsObject(QGraphicsItem *parent)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsobject.html#QGraphicsObject

    Parameters
    ----------

    parent : Optional[QGraphicsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QGraphicsObject::QGraphicsObject(QGraphicsItem *parent)
    self._noteCreation(QGraphicsObject, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN15QGraphicsObjectC1EP13QGraphicsItem',
        self._addressOf(parent, 'QGraphicsItem'),
    ))

  @overload(QGraphicsItemPrivate, QGraphicsItem)
  @overload(QGraphicsItemPrivate, NoneType)
  def __init__(
      self,
      dd: QGraphicsItemPrivate,
      parent: Optional[QGraphicsItem],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QGraphicsObject::QGraphicsObject(QGraphicsItemPrivate &dd, QGraphicsItem
    *parent)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsobject.html#QGraphicsObject

    Parameters
    ----------

    dd : QGraphicsItemPrivate
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    parent : Optional[QGraphicsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QGraphicsObject::QGraphicsObject(QGraphicsItemPrivate &dd,
    #      QGraphicsItem *parent)
    self._noteCreation(QGraphicsObject, lambda: Rituals.callFrom(
        'QtWidgets',
        'ritual_ZN15QGraphicsObjectC1ER20QGraphicsItemPrivateP13QGraphicsIt'
        'em',
        self._addressOf(dd), self._addressOf(parent, 'QGraphicsItem'),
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

  @overload(Qt.GestureType)
  @overload(Qt.GestureType, Qt.GestureFlags)
  def grabGesture(
      self,
      type: Qt.GestureType,
      flags: Qt.GestureFlags = Qt.GestureFlags(),
  ) -> None:
    """
    Calls Qt's 'void QGraphicsObject::grabGesture(Qt::GestureType type,
    Qt::GestureFlags flags)'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsobject.html#grabGesture

    Parameters
    ----------

    type : Qt.GestureType
      Passed on as its number.

    flags : Qt.GestureFlags
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.GestureFlags().
    """
    #  void QGraphicsObject::grabGesture(Qt::GestureType type,
    #      Qt::GestureFlags flags)
    self.uglySide.call(
        'ritual_ZN15QGraphicsObject11grabGestureEN2Qt11GestureTypeE6QFlagsI'
        'NS0_11GestureFlagEE',
        type.value, flags.value,
    )

  @overload(Qt.GestureType)
  def ungrabGesture(self, type: Qt.GestureType) -> None:
    """
    Calls Qt's 'void QGraphicsObject::ungrabGesture(Qt::GestureType type)'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsobject.html#ungrabGesture

    Parameters
    ----------

    type : Qt.GestureType
      Passed on as its number.
    """
    #  void QGraphicsObject::ungrabGesture(Qt::GestureType type)
    self.uglySide.call(
        'ritual_ZN15QGraphicsObject13ungrabGestureEN2Qt11GestureTypeE',
        type.value,
    )

  def updateMicroFocus(self) -> None:
    """
    Calls Qt's 'void QGraphicsObject::updateMicroFocus()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsobject.html#updateMicroFocus
    """
    #  void QGraphicsObject::updateMicroFocus()
    self.uglySide.call('ritual_ZN15QGraphicsObject16updateMicroFocusEv')

  def parentChanged(self) -> None:
    """
    Calls Qt's 'void QGraphicsObject::parentChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsobject.html#parentChanged
    """
    #  void QGraphicsObject::parentChanged()
    self.uglySide.call('ritual_ZN15QGraphicsObject13parentChangedEv')

  def opacityChanged(self) -> None:
    """
    Calls Qt's 'void QGraphicsObject::opacityChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsobject.html#opacityChanged
    """
    #  void QGraphicsObject::opacityChanged()
    self.uglySide.call('ritual_ZN15QGraphicsObject14opacityChangedEv')

  def visibleChanged(self) -> None:
    """
    Calls Qt's 'void QGraphicsObject::visibleChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsobject.html#visibleChanged
    """
    #  void QGraphicsObject::visibleChanged()
    self.uglySide.call('ritual_ZN15QGraphicsObject14visibleChangedEv')

  def enabledChanged(self) -> None:
    """
    Calls Qt's 'void QGraphicsObject::enabledChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsobject.html#enabledChanged
    """
    #  void QGraphicsObject::enabledChanged()
    self.uglySide.call('ritual_ZN15QGraphicsObject14enabledChangedEv')

  def xChanged(self) -> None:
    """
    Calls Qt's 'void QGraphicsObject::xChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsobject.html#xChanged
    """
    #  void QGraphicsObject::xChanged()
    self.uglySide.call('ritual_ZN15QGraphicsObject8xChangedEv')

  def yChanged(self) -> None:
    """
    Calls Qt's 'void QGraphicsObject::yChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsobject.html#yChanged
    """
    #  void QGraphicsObject::yChanged()
    self.uglySide.call('ritual_ZN15QGraphicsObject8yChangedEv')

  def zChanged(self) -> None:
    """
    Calls Qt's 'void QGraphicsObject::zChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsobject.html#zChanged
    """
    #  void QGraphicsObject::zChanged()
    self.uglySide.call('ritual_ZN15QGraphicsObject8zChangedEv')

  def rotationChanged(self) -> None:
    """
    Calls Qt's 'void QGraphicsObject::rotationChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsobject.html#rotationChanged
    """
    #  void QGraphicsObject::rotationChanged()
    self.uglySide.call('ritual_ZN15QGraphicsObject15rotationChangedEv')

  def scaleChanged(self) -> None:
    """
    Calls Qt's 'void QGraphicsObject::scaleChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsobject.html#scaleChanged
    """
    #  void QGraphicsObject::scaleChanged()
    self.uglySide.call('ritual_ZN15QGraphicsObject12scaleChangedEv')

  def childrenChanged(self) -> None:
    """
    Calls Qt's 'void QGraphicsObject::childrenChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsobject.html#childrenChanged
    """
    #  void QGraphicsObject::childrenChanged()
    self.uglySide.call('ritual_ZN15QGraphicsObject15childrenChangedEv')

  def widthChanged(self) -> None:
    """
    Calls Qt's 'void QGraphicsObject::widthChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsobject.html#widthChanged
    """
    #  void QGraphicsObject::widthChanged()
    self.uglySide.call('ritual_ZN15QGraphicsObject12widthChangedEv')

  def heightChanged(self) -> None:
    """
    Calls Qt's 'void QGraphicsObject::heightChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsobject.html#heightChanged
    """
    #  void QGraphicsObject::heightChanged()
    self.uglySide.call('ritual_ZN15QGraphicsObject13heightChangedEv')

  @overload(QEvent)
  @overload(NoneType)
  def event(self, ev: Optional[QEvent]) -> bool:
    """
    Calls Qt's 'bool QGraphicsObject::event(QEvent *ev)'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsobject.html#event

    Parameters
    ----------

    ev : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QGraphicsObject::event(QEvent *ev)
    ritual = 'ritual_ZN15QGraphicsObject5eventEP6QEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN15QGraphicsObject5eventEP6QEvent'
    return self.uglySide.call(ritual, self._addressOf(ev))


#  Qt's 'QList<QGraphicsObject *>': the list of QGraphicsObject, which
#  'QList[QGraphicsObject]' gives. It is made here, so that there is one as
#  soon as there can be a QGraphicsObject.
QList.createSpecialization(
    QGraphicsObject, 'address',
    make='ritual_list_make_QGraphicsObject_ptr',
    add='ritual_list_add_QGraphicsObject_ptr',
    size='ritual_list_size_QGraphicsObject_ptr',
    at='ritual_list_at_QGraphicsObject_ptr',
    drop='ritual_list_drop_QGraphicsObject_ptr',
)


#  Qt's 'QHash<QGesture *, QGraphicsObject *>', which 'QHash[QGesture,
#  QGraphicsObject]' gives. It is completed here, in the file of the class
#  whose rituals it has.
from . import QGesture
QHash.createSpecialization(
    QGesture, QGraphicsObject, 'address',
    keyCrossing='address',
    make='ritual_map_make_QHash_QGesture_ptr_QGraphicsObject_ptr',
    put='ritual_map_put_QHash_QGesture_ptr_QGraphicsObject_ptr',
    size='ritual_map_size_QHash_QGesture_ptr_QGraphicsObject_ptr',
    key='ritual_map_key_QHash_QGesture_ptr_QGraphicsObject_ptr',
    value='ritual_map_value_QHash_QGesture_ptr_QGraphicsObject_ptr',
    has='ritual_map_has_QHash_QGesture_ptr_QGraphicsObject_ptr',
    get='ritual_map_get_QHash_QGesture_ptr_QGraphicsObject_ptr',
    drop='ritual_map_drop_QHash_QGesture_ptr_QGraphicsObject_ptr',
)
