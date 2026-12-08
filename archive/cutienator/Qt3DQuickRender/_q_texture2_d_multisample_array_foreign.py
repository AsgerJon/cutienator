"""
QTexture2DMultisampleArrayForeign binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/qt3dquick3drenderforeign_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QTexture2DMultisampleArrayForeign to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QTexture2DMultisampleArrayForeign(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QTexture2DMultisampleArrayForeign: a plain Python
  object standing in front of one C++ QTexture2DMultisampleArrayForeign.

  C++ hands a QTexture2DMultisampleArrayForeign around as a copy, so every
  C++ QTexture2DMultisampleArrayForeign behind a cute one is Python's own: it
  is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  No function of Qt's QTexture2DMultisampleArrayForeign yet. It can be made
  from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QTexture2DMultisampleArrayForeign::qt_qmlMarker_foreign()':
    one of Qt's own inner workings.
  - Qt's 'void QTexture2DMultisampleArrayForeign::qt_qmlMarker_extended()':
    one of Qt's own inner workings.
  - Qt's
    'QTexture2DMultisampleArrayForeign::~QTexture2DMultisampleArrayForeign(
    )': the destructor: Python removes its C++
    QTexture2DMultisampleArrayForeign by it, and has no other use for it.

  What has no ritual
  ------------------

  3 of the 8 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QTexture2DMultisampleArrayForeign is created at the first use,
    not by 'QTexture2DMultisampleArrayForeign(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QTexture2DMultisampleArrayForeign back gives a copy
    the ritual made for Python, in a new cute
    QTexture2DMultisampleArrayForeign.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTexture2DMultisampleArrayForeign'

  #  Qt's '~QTexture2DMultisampleArrayForeign()'. Naming it makes this a
  #  value class: Python owns every C++ QTexture2DMultisampleArrayForeign
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN33QTexture2DMultisampleArrayForeignD1Ev'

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

  def __copy__(self) -> QTexture2DMultisampleArrayForeign:
    """
    Gives a new QTexture2DMultisampleArrayForeign made by Qt's copy
    constructor: a C++ QTexture2DMultisampleArrayForeign of its own, which
    Python owns, holding what this one holds.
    """
    return QTexture2DMultisampleArrayForeign(self)

  def __deepcopy__(self, memo: dict) -> QTexture2DMultisampleArrayForeign:
    """As '__copy__': C++ copies a QTexture2DMultisampleArrayForeign whole."""
    return QTexture2DMultisampleArrayForeign(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QTexture2DMultisampleArrayForeign::QTexture2DMultisampleArrayForeign()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexture2dmultisamplearrayforeign.html
    """
    #  QTexture2DMultisampleArrayForeign::QTexture2DMultisampleArrayForeign()
    self._noteCreation(
        QTexture2DMultisampleArrayForeign, lambda: Rituals.callFrom(
            'Qt3DQuickRender',
            'ritual_ZN33QTexture2DMultisampleArrayForeignC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QTexture2DMultisampleArrayForeign) -> None:
    """
    Notes what was given, for Qt's
    'QTexture2DMultisampleArrayForeign::QTexture2DMultisampleArrayForeign(
    const QTexture2DMultisampleArrayForeign &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexture2dmultisamplearrayforeign.html

    Parameters
    ----------

    other : QTexture2DMultisampleArrayForeign
      Passed on as a value: Qt reads the C++
      QTexture2DMultisampleArrayForeign, which stays Python's own.
    """
    #  QTexture2DMultisampleArrayForeign::
    #      QTexture2DMultisampleArrayForeign(const
    #      QTexture2DMultisampleArrayForeign &other)
    self._noteCreation(
        QTexture2DMultisampleArrayForeign, lambda: Rituals.callFrom(
            'Qt3DQuickRender',
            'ritual_ZN33QTexture2DMultisampleArrayForeignC1ERKS_',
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
