"""
QGraphicsColorizeEffectPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qgraphicseffect_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QGraphicsColorizeEffectPrivate to be private: it declares the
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

  from . import QGraphicsColorizeEffect

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QGraphicsColorizeEffectPrivate(QGraphicsEffectPrivate):
  """
  The cute side of Qt's QGraphicsColorizeEffectPrivate: a plain Python object
  standing in front of one C++ QGraphicsColorizeEffectPrivate.

  It is built on the cute 'QGraphicsEffectPrivate', as Qt's
  QGraphicsColorizeEffectPrivate is built on Qt's QGraphicsEffectPrivate, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's QGraphicsColorizeEffectPrivate that has a ritual and
  that Python can call so far, 1 name in all: 'q_func'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QGraphicsColorizeEffectPrivate that Python can read are attributes, 3 in
  all: 'filter', 'opaque', 'padding'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QGraphicsColorizeEffect
    *QGraphicsColorizeEffectPrivate::q_func() const': takes in Python what
    'QGraphicsColorizeEffect *QGraphicsColorizeEffectPrivate::q_func()'
    takes.
  - Qt's 'QGraphicsColorizeEffectPrivate::~QGraphicsColorizeEffectPrivate()':
    the destructor: Python never removes a C++
    QGraphicsColorizeEffectPrivate.

  What to expect
  --------------

  - The C++ QGraphicsColorizeEffectPrivate is created at the first use, not
    by 'QGraphicsColorizeEffectPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QGraphicsColorizeEffectPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGraphicsColorizeEffectPrivate'

  #  A C++ QGraphicsColorizeEffectPrivate Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QGraphicsColorizeEffectPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGraphicsColorizeEffectPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  filter = Field()
  opaque = Field()
  padding = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @filter.GET
  def _getFilter(self) -> Optional[QPixmapColorizeFilter]:
    """
    Reads Qt's data member 'QPixmapColorizeFilter *
    QGraphicsColorizeEffectPrivate::filter'.
    """
    #  reads the data member QPixmapColorizeFilter *
    #      QGraphicsColorizeEffectPrivate::filter
    address = self.uglySide.call(
        'ritual_get_30QGraphicsColorizeEffectPrivate6filter',
    )
    from . import QPixmapColorizeFilter
    return QPixmapColorizeFilter._cuteAt(address)

  @opaque.GET
  def _getOpaque(self) -> int:
    """
    Reads Qt's data member 'quint32 QGraphicsColorizeEffectPrivate::opaque'.
    """
    #  reads the data member quint32 QGraphicsColorizeEffectPrivate::opaque
    return self.uglySide.call(
        'ritual_get_30QGraphicsColorizeEffectPrivate6opaque',
    )

  @padding.GET
  def _getPadding(self) -> int:
    """
    Reads Qt's data member 'quint32 QGraphicsColorizeEffectPrivate::padding'.
    """
    #  reads the data member quint32 QGraphicsColorizeEffectPrivate::padding
    return self.uglySide.call(
        'ritual_get_30QGraphicsColorizeEffectPrivate7padding',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @filter.SET
  def _setFilter(self, value: QPixmapColorizeFilter) -> None:
    """
    Writes Qt's data member 'QPixmapColorizeFilter *
    QGraphicsColorizeEffectPrivate::filter'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QPixmapColorizeFilter
    if not isinstance(value, (QPixmapColorizeFilter, NoneType)):
      raise TypeException('filter', value, QPixmapColorizeFilter, NoneType)
    #  writes the data member QPixmapColorizeFilter *
    #      QGraphicsColorizeEffectPrivate::filter
    self.uglySide.call(
        'ritual_set_30QGraphicsColorizeEffectPrivate6filter',
        self._addressOf(value),
    )

  @opaque.SET
  def _setOpaque(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QGraphicsColorizeEffectPrivate::opaque'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('opaque', value, int)
    #  writes the data member quint32 QGraphicsColorizeEffectPrivate::opaque
    self.uglySide.call(
        'ritual_set_30QGraphicsColorizeEffectPrivate6opaque', value,
    )

  @padding.SET
  def _setPadding(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QGraphicsColorizeEffectPrivate::padding'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('padding', value, int)
    #  writes the data member quint32 QGraphicsColorizeEffectPrivate::padding
    self.uglySide.call(
        'ritual_set_30QGraphicsColorizeEffectPrivate7padding', value,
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
    'QGraphicsColorizeEffectPrivate::QGraphicsColorizeEffectPrivate()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicscolorizeeffectprivate.html
    """
    #  QGraphicsColorizeEffectPrivate::QGraphicsColorizeEffectPrivate()
    self._noteCreation(
        QGraphicsColorizeEffectPrivate, lambda: Rituals.callFrom(
            'QtWidgets', 'ritual_ZN30QGraphicsColorizeEffectPrivateC1Ev',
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

  def q_func(self) -> Optional[QGraphicsColorizeEffect]:
    """
    Calls Qt's 'QGraphicsColorizeEffect
    *QGraphicsColorizeEffectPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicscolorizeeffectprivate.html#q_func

    Returns
    -------

    Optional[QGraphicsColorizeEffect]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGraphicsColorizeEffect *QGraphicsColorizeEffectPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN30QGraphicsColorizeEffectPrivate6q_funcEv',
    )
    from . import QGraphicsColorizeEffect
    return QGraphicsColorizeEffect._cuteAt(address)
