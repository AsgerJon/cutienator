"""
QQuickScrollBarAttached binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickTemplates2/6.12.0/QtQuickTemplates2/private/qquickscrollbar_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QQuickScrollBarAttached to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject
  from . import QQuickScrollBar, QQuickScrollBarAttachedPrivate
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuickScrollBar = WAIT['QQuickScrollBar']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickScrollBarAttached(QObject):
  """
  The cute side of Qt's QQuickScrollBarAttached: a plain Python object
  standing in front of one C++ QQuickScrollBarAttached.

  It is built on the cute 'QObject', as Qt's QQuickScrollBarAttached is built
  on Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickScrollBarAttached that has a ritual and that
  Python can call so far, 9 names in all: 'metaObject', 'tr', 'horizontal',
  'setHorizontal', 'vertical', 'setVertical', 'horizontalChanged',
  'verticalChanged', 'd_func'. It can be made from Python, in 1 way; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuickScrollBarAttached::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QQuickScrollBarAttached::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QQuickScrollBarAttached::~QQuickScrollBarAttached()': the
    destructor: Python never removes a C++ QQuickScrollBarAttached.
  - Qt's 'const QQuickScrollBarAttachedPrivate
    *QQuickScrollBarAttached::d_func() const': takes in Python what
    'QQuickScrollBarAttachedPrivate *QQuickScrollBarAttached::d_func()'
    takes.

  What has no ritual
  ------------------

  4 of the 18 functions Qt declares: 2 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QQuickScrollBarAttached is created at the first use, not by
    'QQuickScrollBarAttached(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickScrollBarAttached.
  - Qt tells when it has removed the C++ QQuickScrollBarAttached. Every call
    on the cute object, and every use of it as an argument, then raises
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
    Calls Qt's 'QString QQuickScrollBarAttached::tr(const char *s, const char
    *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickscrollbarattached.html#tr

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
    #  QString QQuickScrollBarAttached::tr(const char *s, const char *c, int
    #      n)
    return Rituals.callFrom(
        'QtQuickTemplates2', 'ritual_ZN23QQuickScrollBarAttached2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickScrollBarAttached'
  #  The signals Qt declares in QQuickScrollBarAttached, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = ('horizontalChanged', 'verticalChanged')

  #  A C++ QQuickScrollBarAttached Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickScrollBarAttached'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuickScrollBarAttached::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickscrollbarattached.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuickScrollBarAttached::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK23QQuickScrollBarAttached10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def horizontal(self) -> Optional[QQuickScrollBar]:
    """
    Calls Qt's 'QQuickScrollBar *QQuickScrollBarAttached::horizontal()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickscrollbarattached.html#horizontal

    Returns
    -------

    Optional[QQuickScrollBar]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickScrollBar *QQuickScrollBarAttached::horizontal() const
    address = self.uglySide.call(
        'ritual_ZNK23QQuickScrollBarAttached10horizontalEv',
    )
    from . import QQuickScrollBar
    return QQuickScrollBar._cuteAt(address)

  def vertical(self) -> Optional[QQuickScrollBar]:
    """
    Calls Qt's 'QQuickScrollBar *QQuickScrollBarAttached::vertical() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickscrollbarattached.html#vertical

    Returns
    -------

    Optional[QQuickScrollBar]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickScrollBar *QQuickScrollBarAttached::vertical() const
    address = self.uglySide.call(
        'ritual_ZNK23QQuickScrollBarAttached8verticalEv',
    )
    from . import QQuickScrollBar
    return QQuickScrollBar._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QQuickScrollBar)
  @overload(NoneType)
  def setHorizontal(self, horizontal: Optional[QQuickScrollBar]) -> None:
    """
    Calls Qt's 'void QQuickScrollBarAttached::setHorizontal(QQuickScrollBar
    *horizontal)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickscrollbarattached.html#setHorizontal

    Parameters
    ----------

    horizontal : Optional[QQuickScrollBar]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickScrollBarAttached::setHorizontal(QQuickScrollBar
    #      *horizontal)
    self.uglySide.call(
        'ritual_ZN23QQuickScrollBarAttached13setHorizontalEP15QQuickScrollB'
        'ar',
        self._addressOf(horizontal),
    )

  @overload(QQuickScrollBar)
  @overload(NoneType)
  def setVertical(self, vertical: Optional[QQuickScrollBar]) -> None:
    """
    Calls Qt's 'void QQuickScrollBarAttached::setVertical(QQuickScrollBar
    *vertical)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickscrollbarattached.html#setVertical

    Parameters
    ----------

    vertical : Optional[QQuickScrollBar]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickScrollBarAttached::setVertical(QQuickScrollBar *vertical)
    self.uglySide.call(
        'ritual_ZN23QQuickScrollBarAttached11setVerticalEP15QQuickScrollBar',
        self._addressOf(vertical),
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
    Notes what was given, for Qt's
    'QQuickScrollBarAttached::QQuickScrollBarAttached(QObject *parent)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickscrollbarattached.html

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQuickScrollBarAttached::QQuickScrollBarAttached(QObject *parent)
    self._noteCreation(QQuickScrollBarAttached, lambda: Rituals.callFrom(
        'QtQuickTemplates2',
        'ritual_ZN23QQuickScrollBarAttachedC1EP7QObject',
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

  def horizontalChanged(self) -> None:
    """
    Calls Qt's 'void QQuickScrollBarAttached::horizontalChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickscrollbarattached.html#horizontalChanged
    """
    #  void QQuickScrollBarAttached::horizontalChanged()
    self.uglySide.call(
        'ritual_ZN23QQuickScrollBarAttached17horizontalChangedEv',
    )

  def verticalChanged(self) -> None:
    """
    Calls Qt's 'void QQuickScrollBarAttached::verticalChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickscrollbarattached.html#verticalChanged
    """
    #  void QQuickScrollBarAttached::verticalChanged()
    self.uglySide.call(
        'ritual_ZN23QQuickScrollBarAttached15verticalChangedEv',
    )

  def d_func(self) -> Optional[QQuickScrollBarAttachedPrivate]:
    """
    Calls Qt's 'QQuickScrollBarAttachedPrivate
    *QQuickScrollBarAttached::d_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickscrollbarattached.html#d_func

    Returns
    -------

    Optional[QQuickScrollBarAttachedPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickScrollBarAttachedPrivate *QQuickScrollBarAttached::d_func()
    address = self.uglySide.call(
        'ritual_ZN23QQuickScrollBarAttached6d_funcEv',
    )
    from . import QQuickScrollBarAttachedPrivate
    return QQuickScrollBarAttachedPrivate._cuteAt(address)
