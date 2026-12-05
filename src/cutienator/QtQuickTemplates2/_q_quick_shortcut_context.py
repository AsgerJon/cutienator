"""
QQuickShortcutContext binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickTemplates2/6.12.0/QtQuickTemplates2/private/qquickshortcutcontext_p_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickShortcutContext to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import Qt

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QObject
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QObject = WAIT['QObject']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickShortcutContext(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuickShortcutContext: a plain Python object standing
  in front of one C++ QQuickShortcutContext.

  C++ hands a QQuickShortcutContext around as a copy, so every C++
  QQuickShortcutContext behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQuickShortcutContext that has a ritual and that
  Python can call so far, 1 name in all: 'matcher'. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQuickShortcutContext::~QQuickShortcutContext()': the destructor:
    Python removes its C++ QQuickShortcutContext by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QQuickShortcutContext is created at the first use, not by
    'QQuickShortcutContext(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQuickShortcutContext back gives a copy the ritual
    made for Python, in a new cute QQuickShortcutContext.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QObject, Qt.ShortcutContext)
  @overload(NoneType, Qt.ShortcutContext)
  def matcher(
      object: Optional[QObject],
      context: Qt.ShortcutContext,
  ) -> bool:
    """
    Calls Qt's 'bool QQuickShortcutContext::matcher(QObject *object,
    Qt::ShortcutContext context)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickshortcutcontext.html#matcher

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    context : Qt.ShortcutContext
      Passed on as its number.
    """
    #  bool QQuickShortcutContext::matcher(QObject *object,
    #      Qt::ShortcutContext context)
    return Rituals.callFrom(
        'QtQuickTemplates2',
        'ritual_ZN21QQuickShortcutContext7matcherEP7QObjectN2Qt15ShortcutCo'
        'ntextE',
        CuteMixin._addressOf(object, 'QObject'), context.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickShortcutContext'

  #  Qt's '~QQuickShortcutContext()'. Naming it makes this a value class:
  #  Python owns every C++ QQuickShortcutContext behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN21QQuickShortcutContextD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQuickShortcutContext:
    """
    Gives a new QQuickShortcutContext made by Qt's copy constructor: a C++
    QQuickShortcutContext of its own, which Python owns, holding what this
    one holds.
    """
    return QQuickShortcutContext(self)

  def __deepcopy__(self, memo: dict) -> QQuickShortcutContext:
    """As '__copy__': C++ copies a QQuickShortcutContext whole."""
    return QQuickShortcutContext(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQuickShortcutContext::QQuickShortcutContext()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshortcutcontext.html#QQuickShortcutContext
    """
    #  QQuickShortcutContext::QQuickShortcutContext()
    self._noteCreation(QQuickShortcutContext, lambda: Rituals.callFrom(
        'QtQuickTemplates2', 'ritual_ZN21QQuickShortcutContextC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QQuickShortcutContext) -> None:
    """
    Notes what was given, for Qt's
    'QQuickShortcutContext::QQuickShortcutContext(const QQuickShortcutContext
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshortcutcontext.html#QQuickShortcutContext

    Parameters
    ----------

    other : QQuickShortcutContext
      Passed on as a value: Qt reads the C++ QQuickShortcutContext, which
      stays Python's own.
    """
    #  QQuickShortcutContext::QQuickShortcutContext(const
    #      QQuickShortcutContext &other)
    self._noteCreation(QQuickShortcutContext, lambda: Rituals.callFrom(
        'QtQuickTemplates2', 'ritual_ZN21QQuickShortcutContextC1ERKS_',
        self._valueOf(other),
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
