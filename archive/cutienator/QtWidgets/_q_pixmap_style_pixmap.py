"""
QPixmapStylePixmap binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qpixmapstyle_p_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QPixmapStylePixmap to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QHash


class QPixmapStylePixmap(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QPixmapStylePixmap: a plain Python object standing in
  front of one C++ QPixmapStylePixmap.

  C++ hands a QPixmapStylePixmap around as a copy, so every C++
  QPixmapStylePixmap behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QPixmapStylePixmap yet. It can be made from Python, in
  2 ways; see '__init__'. The data members of Qt's QPixmapStylePixmap that
  Python can read are attributes, 2 in all: 'pixmap', 'margins'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QPixmapStylePixmap::~QPixmapStylePixmap()': the destructor: Python
    removes its C++ QPixmapStylePixmap by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QPixmapStylePixmap is created at the first use, not by
    'QPixmapStylePixmap(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QPixmapStylePixmap back gives a copy the ritual made
    for Python, in a new cute QPixmapStylePixmap.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPixmapStylePixmap'

  #  Qt's '~QPixmapStylePixmap()'. Naming it makes this a value class: Python
  #  owns every C++ QPixmapStylePixmap behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18QPixmapStylePixmapD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPixmapStylePixmap, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  pixmap = Field()
  margins = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @pixmap.GET
  def _getPixmap(self) -> QPixmap:
    """
    Reads Qt's data member 'QPixmap QPixmapStylePixmap::pixmap' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QPixmapStylePixmap. It keeps this object alive while it is
    held.
    """
    #  reads the data member QPixmap QPixmapStylePixmap::pixmap
    address = self.uglySide.call('ritual_get_18QPixmapStylePixmap6pixmap')
    from ..QtGui import QPixmap
    return QPixmap._cuteInside(address, self)

  @margins.GET
  def _getMargins(self) -> QMargins:
    """
    Reads Qt's data member 'QMargins QPixmapStylePixmap::margins' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QPixmapStylePixmap. It keeps this object alive while it is
    held.
    """
    #  reads the data member QMargins QPixmapStylePixmap::margins
    address = self.uglySide.call('ritual_get_18QPixmapStylePixmap7margins')
    from ..QtCore import QMargins
    return QMargins._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @pixmap.SET
  def _setPixmap(self, value: QPixmap) -> None:
    """
    Writes Qt's data member 'QPixmap QPixmapStylePixmap::pixmap'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QPixmap
    if not isinstance(value, QPixmap):
      raise TypeException('pixmap', value, QPixmap)
    #  writes the data member QPixmap QPixmapStylePixmap::pixmap
    self.uglySide.call(
        'ritual_set_18QPixmapStylePixmap6pixmap', self._valueOf(value),
    )

  @margins.SET
  def _setMargins(self, value: QMargins) -> None:
    """
    Writes Qt's data member 'QMargins QPixmapStylePixmap::margins'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QMargins
    if not isinstance(value, QMargins):
      raise TypeException('margins', value, QMargins)
    #  writes the data member QMargins QPixmapStylePixmap::margins
    self.uglySide.call(
        'ritual_set_18QPixmapStylePixmap7margins',
        self._valueOf(value, 'QMargins'),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QPixmapStylePixmap:
    """
    Gives a new QPixmapStylePixmap made by Qt's copy constructor: a C++
    QPixmapStylePixmap of its own, which Python owns, holding what this one
    holds.
    """
    return QPixmapStylePixmap(self)

  def __deepcopy__(self, memo: dict) -> QPixmapStylePixmap:
    """As '__copy__': C++ copies a QPixmapStylePixmap whole."""
    return QPixmapStylePixmap(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QPixmapStylePixmap::QPixmapStylePixmap()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpixmapstylepixmap.html#QPixmapStylePixmap
    """
    #  QPixmapStylePixmap::QPixmapStylePixmap()
    self._noteCreation(QPixmapStylePixmap, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN18QPixmapStylePixmapC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QPixmapStylePixmap) -> None:
    """
    Notes what was given, for Qt's
    'QPixmapStylePixmap::QPixmapStylePixmap(const QPixmapStylePixmap
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpixmapstylepixmap.html#QPixmapStylePixmap

    Parameters
    ----------

    other : QPixmapStylePixmap
      Passed on as a value: Qt reads the C++ QPixmapStylePixmap, which stays
      Python's own.
    """
    #  QPixmapStylePixmap::QPixmapStylePixmap(const QPixmapStylePixmap
    #      &other)
    self._noteCreation(QPixmapStylePixmap, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN18QPixmapStylePixmapC1ERKS_',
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


#  Qt's 'QHash<QPixmapStyle::ControlPixmap, QPixmapStylePixmap>', which
#  'QHash[QPixmapStyle.ControlPixmap, QPixmapStylePixmap]' gives. It is
#  completed here, in the file of the class whose rituals it has.
from . import QPixmapStyle
QHash.createSpecialization(
    QPixmapStyle.ControlPixmap, QPixmapStylePixmap, 'value',
    keyCrossing='enum',
    make='ritual_map_make_QHash_QPixmapStyle__ControlPixmap_QPixmapStylePixmap',
    put='ritual_map_put_QHash_QPixmapStyle__ControlPixmap_QPixmapStylePixmap',
    size='ritual_map_size_QHash_QPixmapStyle__ControlPixmap_QPixmapStylePixmap',
    key='ritual_map_key_QHash_QPixmapStyle__ControlPixmap_QPixmapStylePixmap',
    value='ritual_map_value_QHash_QPixmapStyle__ControlPixmap_QPixmapStylePixmap',
    has='ritual_map_has_QHash_QPixmapStyle__ControlPixmap_QPixmapStylePixmap',
    get='ritual_map_get_QHash_QPixmapStyle__ControlPixmap_QPixmapStylePixmap',
    drop='ritual_map_drop_QHash_QPixmapStyle__ControlPixmap_QPixmapStylePixmap',
)
