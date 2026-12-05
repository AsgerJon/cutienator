"""
QQuickPopupAnchors binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickTemplates2/6.12.0/QtQuickTemplates2/private/qquickpopupanchors_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickPopupAnchors to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QObject
from ..QtQuick import QQuickItemChangeListener

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject
  from ..QtQuick import QQuickItem
  from . import QQuickPopup, QQuickPopupAnchorsPrivate
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuickItem = WAIT['QQuickItem']
  QQuickPopup = WAIT['QQuickPopup']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickPopupAnchors(QObject, QQuickItemChangeListener):
  """
  The cute side of Qt's QQuickPopupAnchors: a plain Python object standing in
  front of one C++ QQuickPopupAnchors.

  It is built on the cute 'QObject', as Qt's QQuickPopupAnchors is built on
  Qt's QObject, and has everything that class has. It is built on the cute
  'QQuickItemChangeListener' as well, as Qt's QQuickPopupAnchors is built on
  Qt's QQuickItemChangeListener too, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickPopupAnchors that has a ritual and that Python
  can call so far, 8 names in all: 'metaObject', 'tr', 'centerIn',
  'setCenterIn', 'resetCenterIn', 'centerInChanged', 'itemDestroyed',
  'd_func'. It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuickPopupAnchors::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int QQuickPopupAnchors::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'void QQuickPopupAnchors::qt_qmlMarker_anonymous()': one of Qt's own
    inner workings.
  - Qt's 'QQuickPopupAnchors::~QQuickPopupAnchors()': the destructor: Python
    never removes a C++ QQuickPopupAnchors.
  - Qt's 'const QQuickPopupAnchorsPrivate *QQuickPopupAnchors::d_func()
    const': takes in Python what 'QQuickPopupAnchorsPrivate
    *QQuickPopupAnchors::d_func()' takes.

  What has no ritual
  ------------------

  4 of the 18 functions Qt declares: 2 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QQuickPopupAnchors is created at the first use, not by
    'QQuickPopupAnchors(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickPopupAnchors.
  - Qt tells when it has removed the C++ QQuickPopupAnchors. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  #  The enums Qt writes inside QQuickPopupAnchors, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class QmlIsAnonymous(CuteNum, scoped=True):
    """
    The enum 'QQuickPopupAnchors::QmlIsAnonymous' of Qt, with the 1 names Qt
    gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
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
    Calls Qt's 'QString QQuickPopupAnchors::tr(const char *s, const char *c,
    int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpopupanchors.html#tr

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
    #  QString QQuickPopupAnchors::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtQuickTemplates2', 'ritual_ZN18QQuickPopupAnchors2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickPopupAnchors'
  #  The signals Qt declares in QQuickPopupAnchors, by name; 'MetaCute' makes
  #  each a 'Signal'.
  __qt_signals__ = ('centerInChanged',)

  #  Qt's QQuickPopupAnchors is built on more than one class. The part of a
  #  C++ QQuickPopupAnchors that belongs to a class after the first begins
  #  somewhere inside the object, and the ritual named for that class gives
  #  where; see 'CuteMixin._addressAs'.
  __cast_rituals__ = {
      'QQuickItemChangeListener':
          'ritual_cast_QQuickPopupAnchors_QQuickItemChangeListener',
  }

  #  A C++ QQuickPopupAnchors Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickPopupAnchors'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuickPopupAnchors::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpopupanchors.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuickPopupAnchors::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK18QQuickPopupAnchors10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def centerIn(self) -> Optional[QQuickItem]:
    """
    Calls Qt's 'QQuickItem *QQuickPopupAnchors::centerIn() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpopupanchors.html#centerIn

    Returns
    -------

    Optional[QQuickItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickItem *QQuickPopupAnchors::centerIn() const
    address = self.uglySide.call('ritual_ZNK18QQuickPopupAnchors8centerInEv')
    from ..QtQuick import QQuickItem
    return QQuickItem._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QQuickItem)
  @overload(NoneType)
  def setCenterIn(self, item: Optional[QQuickItem]) -> None:
    """
    Calls Qt's 'void QQuickPopupAnchors::setCenterIn(QQuickItem *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpopupanchors.html#setCenterIn

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickPopupAnchors::setCenterIn(QQuickItem *item)
    self.uglySide.call(
        'ritual_ZN18QQuickPopupAnchors11setCenterInEP10QQuickItem',
        self._addressOf(item),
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

  @overload(QQuickPopup)
  @overload(NoneType)
  def __init__(self, popup: Optional[QQuickPopup]) -> None:
    """
    Notes what was given, for Qt's
    'QQuickPopupAnchors::QQuickPopupAnchors(QQuickPopup *popup)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpopupanchors.html#QQuickPopupAnchors

    Parameters
    ----------

    popup : Optional[QQuickPopup]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQuickPopupAnchors::QQuickPopupAnchors(QQuickPopup *popup)
    self._noteCreation(QQuickPopupAnchors, lambda: Rituals.callFrom(
        'QtQuickTemplates2',
        'ritual_ZN18QQuickPopupAnchorsC1EP11QQuickPopup',
        self._addressOf(popup),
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

  def resetCenterIn(self) -> None:
    """
    Calls Qt's 'void QQuickPopupAnchors::resetCenterIn()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpopupanchors.html#resetCenterIn
    """
    #  void QQuickPopupAnchors::resetCenterIn()
    self.uglySide.call('ritual_ZN18QQuickPopupAnchors13resetCenterInEv')

  def centerInChanged(self) -> None:
    """
    Calls Qt's 'void QQuickPopupAnchors::centerInChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpopupanchors.html#centerInChanged
    """
    #  void QQuickPopupAnchors::centerInChanged()
    self.uglySide.call('ritual_ZN18QQuickPopupAnchors15centerInChangedEv')

  @overload(QQuickItem)
  @overload(NoneType)
  def itemDestroyed(self, item: Optional[QQuickItem]) -> None:
    """
    Calls Qt's 'void QQuickPopupAnchors::itemDestroyed(QQuickItem *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpopupanchors.html#itemDestroyed

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickPopupAnchors::itemDestroyed(QQuickItem *item)
    ritual = 'ritual_ZN18QQuickPopupAnchors13itemDestroyedEP10QQuickItem'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18QQuickPopupAnchors13itemDestroyedEP10QQuickItem')
    self.uglySide.call(ritual, self._addressOf(item))

  def d_func(self) -> Optional[QQuickPopupAnchorsPrivate]:
    """
    Calls Qt's 'QQuickPopupAnchorsPrivate *QQuickPopupAnchors::d_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpopupanchors.html#d_func

    Returns
    -------

    Optional[QQuickPopupAnchorsPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickPopupAnchorsPrivate *QQuickPopupAnchors::d_func()
    address = self.uglySide.call('ritual_ZN18QQuickPopupAnchors6d_funcEv')
    from . import QQuickPopupAnchorsPrivate
    return QQuickPopupAnchorsPrivate._cuteAt(address)
