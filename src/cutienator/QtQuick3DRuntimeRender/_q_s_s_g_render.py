"""
QSSGRender binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendercommands_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGRender to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import WAIT
from ..occult import Rituals
from . import QSSGCommand

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QDebug
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDebug = WAIT['QDebug']


class QSSGRender(QSSGCommand):
  """
  The cute side of Qt's QSSGRender: a plain Python object standing in front
  of one C++ QSSGRender.

  It is built on the cute 'QSSGCommand', as Qt's QSSGRender is built on Qt's
  QSSGCommand, and has everything that class has.

  C++ hands a QSSGRender around as a copy, so every C++ QSSGRender behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSSGRender that has a ritual and that Python can
  call so far, 1 name in all: 'addDebug'. It can be made from Python, in 2
  ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGRender::~QSSGRender()': the destructor: Python removes its C++
    QSSGRender by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QSSGRender is created at the first use, not by 'QSSGRender(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGRender back gives a copy the ritual made for
    Python, in a new cute QSSGRender.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGRender'

  #  Qt's '~QSSGRender()'. Naming it makes this a value class: Python owns
  #  every C++ QSSGRender behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10QSSGRenderD1Ev'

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

  def __copy__(self) -> QSSGRender:
    """
    Gives a new QSSGRender made by Qt's copy constructor: a C++ QSSGRender of
    its own, which Python owns, holding what this one holds.
    """
    return QSSGRender(self)

  def __deepcopy__(self, memo: dict) -> QSSGRender:
    """As '__copy__': C++ copies a QSSGRender whole."""
    return QSSGRender(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QSSGRender::QSSGRender()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qssgrender.html#QSSGRender
    """
    #  QSSGRender::QSSGRender()
    self._noteCreation(QSSGRender, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN10QSSGRenderC1Ev',
    ))

  @overload(THIS)
  def __init__(self, a0: QSSGRender) -> None:
    """
    Notes what was given, for Qt's 'QSSGRender::QSSGRender(const QSSGRender
    &a0)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qssgrender.html#QSSGRender

    Parameters
    ----------

    a0 : QSSGRender
      Passed on as a value: Qt reads the C++ QSSGRender, which stays Python's
      own.
    """
    #  QSSGRender::QSSGRender(const QSSGRender &a0)
    self._noteCreation(QSSGRender, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN10QSSGRenderC1ERKS_',
        self._valueOf(a0),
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

  @overload(QDebug)
  def addDebug(self, stream: QDebug) -> None:
    """
    Calls Qt's 'void QSSGRender::addDebug(QDebug &stream) const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrender.html#addDebug

    Parameters
    ----------

    stream : QDebug
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSSGRender::addDebug(QDebug &stream) const
    self.uglySide.call(
        'ritual_ZNK10QSSGRender8addDebugER6QDebug', self._addressOf(stream),
    )
