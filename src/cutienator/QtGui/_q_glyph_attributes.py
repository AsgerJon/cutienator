"""
QGlyphAttributes binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qtextengine_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QGlyphAttributes to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QGlyphAttributes(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QGlyphAttributes: a plain Python object standing in
  front of one C++ QGlyphAttributes.

  C++ hands a QGlyphAttributes around as a copy, so every C++
  QGlyphAttributes behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QGlyphAttributes yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QGlyphAttributes that Python
  can read are attributes, 4 in all: 'clusterStart', 'dontPrint',
  'justification', 'reserved'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QGlyphAttributes::~QGlyphAttributes()': the destructor: Python
    removes its C++ QGlyphAttributes by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QGlyphAttributes is created at the first use, not by
    'QGlyphAttributes(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QGlyphAttributes back gives a copy the ritual made
    for Python, in a new cute QGlyphAttributes.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGlyphAttributes'

  #  Qt's '~QGlyphAttributes()'. Naming it makes this a value class: Python
  #  owns every C++ QGlyphAttributes behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN16QGlyphAttributesD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGlyphAttributes, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  clusterStart = Field()
  dontPrint = Field()
  justification = Field()
  reserved = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @clusterStart.GET
  def _getClusterStart(self) -> int:
    """
    Reads Qt's data member 'uchar QGlyphAttributes::clusterStart'.
    """
    #  reads the data member uchar QGlyphAttributes::clusterStart
    return self.uglySide.call('ritual_get_16QGlyphAttributes12clusterStart')

  @dontPrint.GET
  def _getDontPrint(self) -> int:
    """
    Reads Qt's data member 'uchar QGlyphAttributes::dontPrint'.
    """
    #  reads the data member uchar QGlyphAttributes::dontPrint
    return self.uglySide.call('ritual_get_16QGlyphAttributes9dontPrint')

  @justification.GET
  def _getJustification(self) -> int:
    """
    Reads Qt's data member 'uchar QGlyphAttributes::justification'.
    """
    #  reads the data member uchar QGlyphAttributes::justification
    return self.uglySide.call('ritual_get_16QGlyphAttributes13justification')

  @reserved.GET
  def _getReserved(self) -> int:
    """
    Reads Qt's data member 'uchar QGlyphAttributes::reserved'.
    """
    #  reads the data member uchar QGlyphAttributes::reserved
    return self.uglySide.call('ritual_get_16QGlyphAttributes8reserved')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @clusterStart.SET
  def _setClusterStart(self, value: int) -> None:
    """
    Writes Qt's data member 'uchar QGlyphAttributes::clusterStart'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('clusterStart', value, int)
    #  writes the data member uchar QGlyphAttributes::clusterStart
    self.uglySide.call('ritual_set_16QGlyphAttributes12clusterStart', value)

  @dontPrint.SET
  def _setDontPrint(self, value: int) -> None:
    """
    Writes Qt's data member 'uchar QGlyphAttributes::dontPrint'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('dontPrint', value, int)
    #  writes the data member uchar QGlyphAttributes::dontPrint
    self.uglySide.call('ritual_set_16QGlyphAttributes9dontPrint', value)

  @justification.SET
  def _setJustification(self, value: int) -> None:
    """
    Writes Qt's data member 'uchar QGlyphAttributes::justification'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('justification', value, int)
    #  writes the data member uchar QGlyphAttributes::justification
    self.uglySide.call('ritual_set_16QGlyphAttributes13justification', value)

  @reserved.SET
  def _setReserved(self, value: int) -> None:
    """
    Writes Qt's data member 'uchar QGlyphAttributes::reserved'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('reserved', value, int)
    #  writes the data member uchar QGlyphAttributes::reserved
    self.uglySide.call('ritual_set_16QGlyphAttributes8reserved', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QGlyphAttributes:
    """
    Gives a new QGlyphAttributes made by Qt's copy constructor: a C++
    QGlyphAttributes of its own, which Python owns, holding what this one
    holds.
    """
    return QGlyphAttributes(self)

  def __deepcopy__(self, memo: dict) -> QGlyphAttributes:
    """As '__copy__': C++ copies a QGlyphAttributes whole."""
    return QGlyphAttributes(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QGlyphAttributes::QGlyphAttributes()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qglyphattributes.html#QGlyphAttributes
    """
    #  QGlyphAttributes::QGlyphAttributes()
    self._noteCreation(QGlyphAttributes, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN16QGlyphAttributesC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QGlyphAttributes) -> None:
    """
    Notes what was given, for Qt's 'QGlyphAttributes::QGlyphAttributes(const
    QGlyphAttributes &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qglyphattributes.html#QGlyphAttributes

    Parameters
    ----------

    other : QGlyphAttributes
      Passed on as a value: Qt reads the C++ QGlyphAttributes, which stays
      Python's own.
    """
    #  QGlyphAttributes::QGlyphAttributes(const QGlyphAttributes &other)
    self._noteCreation(QGlyphAttributes, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN16QGlyphAttributesC1ERKS_', self._valueOf(other),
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
