"""
QGraphicsDropShadowEffectPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qgraphicseffect_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QGraphicsDropShadowEffectPrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from . import QGraphicsEffectPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QGraphicsDropShadowEffect

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QGraphicsDropShadowEffectPrivate(QGraphicsEffectPrivate):
  """
  The cute side of Qt's QGraphicsDropShadowEffectPrivate: a plain Python
  object standing in front of one C++ QGraphicsDropShadowEffectPrivate.

  It is built on the cute 'QGraphicsEffectPrivate', as Qt's
  QGraphicsDropShadowEffectPrivate is built on Qt's QGraphicsEffectPrivate,
  and has everything that class has.

  What exists
  -----------

  Every function of Qt's QGraphicsDropShadowEffectPrivate that has a ritual
  and that Python can call so far, 1 name in all: 'q_func'. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  QGraphicsDropShadowEffectPrivate that Python can read are attributes, 1 in
  all: 'filter'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QGraphicsDropShadowEffect
    *QGraphicsDropShadowEffectPrivate::q_func() const': takes in Python what
    'QGraphicsDropShadowEffect *QGraphicsDropShadowEffectPrivate::q_func()'
    takes.
  - Qt's
    'QGraphicsDropShadowEffectPrivate::~QGraphicsDropShadowEffectPrivate()':
    the destructor: Python never removes a C++
    QGraphicsDropShadowEffectPrivate.

  What to expect
  --------------

  - The C++ QGraphicsDropShadowEffectPrivate is created at the first use, not
    by 'QGraphicsDropShadowEffectPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QGraphicsDropShadowEffectPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGraphicsDropShadowEffectPrivate'

  #  A C++ QGraphicsDropShadowEffectPrivate Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QGraphicsDropShadowEffectPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGraphicsDropShadowEffectPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  filter = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @filter.GET
  def _getFilter(self) -> Optional[QPixmapDropShadowFilter]:
    """
    Reads Qt's data member 'QPixmapDropShadowFilter *
    QGraphicsDropShadowEffectPrivate::filter'.
    """
    #  reads the data member QPixmapDropShadowFilter *
    #      QGraphicsDropShadowEffectPrivate::filter
    address = self.uglySide.call(
        'ritual_get_32QGraphicsDropShadowEffectPrivate6filter',
    )
    from . import QPixmapDropShadowFilter
    return QPixmapDropShadowFilter._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @filter.SET
  def _setFilter(self, value: QPixmapDropShadowFilter) -> None:
    """
    Writes Qt's data member 'QPixmapDropShadowFilter *
    QGraphicsDropShadowEffectPrivate::filter'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QPixmapDropShadowFilter
    if not isinstance(value, (QPixmapDropShadowFilter, NoneType)):
      raise TypeException('filter', value, QPixmapDropShadowFilter, NoneType)
    #  writes the data member QPixmapDropShadowFilter *
    #      QGraphicsDropShadowEffectPrivate::filter
    self.uglySide.call(
        'ritual_set_32QGraphicsDropShadowEffectPrivate6filter',
        self._addressOf(value),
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
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QGraphicsDropShadowEffectPrivate::QGraphicsDropShadowEffectPrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsdropshadoweffectprivate.html
    """
    #  QGraphicsDropShadowEffectPrivate::QGraphicsDropShadowEffectPrivate()
    self._noteCreation(
        QGraphicsDropShadowEffectPrivate, lambda: Rituals.callFrom(
            'QtWidgets', 'ritual_ZN32QGraphicsDropShadowEffectPrivateC1Ev',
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

  def q_func(self) -> Optional[QGraphicsDropShadowEffect]:
    """
    Calls Qt's 'QGraphicsDropShadowEffect
    *QGraphicsDropShadowEffectPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsdropshadoweffectprivate.html#q_func

    Returns
    -------

    Optional[QGraphicsDropShadowEffect]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGraphicsDropShadowEffect *QGraphicsDropShadowEffectPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN32QGraphicsDropShadowEffectPrivate6q_funcEv',
    )
    from . import QGraphicsDropShadowEffect
    return QGraphicsDropShadowEffect._cuteAt(address)
