"""
QVirtualKeyboardObserver binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtVirtualKeyboard/qvirtualkeyboardobserver.h, Qt 6.12.0. Changes made here
#  are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin
from ..occult import Rituals
from ..QtCore import QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject, QVariant

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QVirtualKeyboardObserver(QObject):
  """
  The cute side of Qt's QVirtualKeyboardObserver: a plain Python object
  standing in front of one C++ QVirtualKeyboardObserver.

  It is built on the cute 'QObject', as Qt's QVirtualKeyboardObserver is
  built on Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QVirtualKeyboardObserver that has a ritual and that
  Python can call so far, 6 names in all: 'metaObject', 'tr', 'd_func',
  'layout', 'layoutChanged', 'invalidateLayout'. It can be made from Python,
  in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QVirtualKeyboardObserver::qt_metacast(const char *a0)': one
    of Qt's own inner workings.
  - Qt's 'int QVirtualKeyboardObserver::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'const QVirtualKeyboardObserverPrivate
    *QVirtualKeyboardObserver::d_func() const': takes in Python what
    'QVirtualKeyboardObserverPrivate *QVirtualKeyboardObserver::d_func()'
    takes.

  What has no ritual
  ------------------

  4 of the 14 functions Qt declares: 2 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QVirtualKeyboardObserver is created at the first use, not by
    'QVirtualKeyboardObserver(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QVirtualKeyboardObserver.
  - Qt tells when it has removed the C++ QVirtualKeyboardObserver. Every call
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
    Calls Qt's 'QString QVirtualKeyboardObserver::tr(const char *s, const
    char *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qvirtualkeyboardobserver.html#tr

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
    #  QString QVirtualKeyboardObserver::tr(const char *s, const char *c, int
    #      n)
    return Rituals.callFrom(
        'QtVirtualKeyboard',
        'ritual_ZN24QVirtualKeyboardObserver2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QVirtualKeyboardObserver'
  #  The signals Qt declares in QVirtualKeyboardObserver, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = ('layoutChanged',)

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QVirtualKeyboardObserver::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvirtualkeyboardobserver.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QVirtualKeyboardObserver::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK24QVirtualKeyboardObserver10metaObjectEv',
    )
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
  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject] = None) -> None:
    """
    Notes what was given, for Qt's
    'QVirtualKeyboardObserver::QVirtualKeyboardObserver(QObject *parent)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qvirtualkeyboardobserver.html

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QVirtualKeyboardObserver::QVirtualKeyboardObserver(QObject *parent)
    self._noteCreation(QVirtualKeyboardObserver, lambda: Rituals.callFrom(
        'QtVirtualKeyboard',
        'ritual_ZN24QVirtualKeyboardObserverC1EP7QObject',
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

  def d_func(self) -> Optional[int]:
    """
    Calls Qt's 'QVirtualKeyboardObserverPrivate
    *QVirtualKeyboardObserver::d_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvirtualkeyboardobserver.html#d_func

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'QVirtualKeyboardObserverPrivate *', as a
      number; None when Qt gave back no address.
    """
    #  QVirtualKeyboardObserverPrivate *QVirtualKeyboardObserver::d_func()
    return self.uglySide.call('ritual_ZN24QVirtualKeyboardObserver6d_funcEv')

  def layout(self) -> QVariant:
    """
    Calls Qt's 'QVariant QVirtualKeyboardObserver::layout()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvirtualkeyboardobserver.html#layout

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QVirtualKeyboardObserver::layout()
    address = self.uglySide.call(
        'ritual_ZN24QVirtualKeyboardObserver6layoutEv',
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  def layoutChanged(self) -> None:
    """
    Calls Qt's 'void QVirtualKeyboardObserver::layoutChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvirtualkeyboardobserver.html#layoutChanged
    """
    #  void QVirtualKeyboardObserver::layoutChanged()
    self.uglySide.call(
        'ritual_ZN24QVirtualKeyboardObserver13layoutChangedEv',
    )

  def invalidateLayout(self) -> None:
    """
    Calls Qt's 'void QVirtualKeyboardObserver::invalidateLayout()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvirtualkeyboardobserver.html#invalidateLayout
    """
    #  void QVirtualKeyboardObserver::invalidateLayout()
    self.uglySide.call(
        'ritual_ZN24QVirtualKeyboardObserver16invalidateLayoutEv',
    )
