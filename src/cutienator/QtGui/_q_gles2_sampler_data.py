"""
QGles2SamplerData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qrhigles2_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QGles2SamplerData to be private: it declares the class in a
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


class QGles2SamplerData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QGles2SamplerData: a plain Python object standing in
  front of one C++ QGles2SamplerData.

  C++ hands a QGles2SamplerData around as a copy, so every C++
  QGles2SamplerData behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QGles2SamplerData yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QGles2SamplerData that
  Python can read are attributes, 6 in all: 'glminfilter', 'glmagfilter',
  'glwraps', 'glwrapt', 'glwrapr', 'gltexcomparefunc'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QGles2SamplerData::~QGles2SamplerData()': the destructor: Python
    removes its C++ QGles2SamplerData by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QGles2SamplerData is created at the first use, not by
    'QGles2SamplerData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QGles2SamplerData back gives a copy the ritual made
    for Python, in a new cute QGles2SamplerData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGles2SamplerData'

  #  Qt's '~QGles2SamplerData()'. Naming it makes this a value class: Python
  #  owns every C++ QGles2SamplerData behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN17QGles2SamplerDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGles2SamplerData, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  glminfilter = Field()
  glmagfilter = Field()
  glwraps = Field()
  glwrapt = Field()
  glwrapr = Field()
  gltexcomparefunc = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @glminfilter.GET
  def _getGlminfilter(self) -> int:
    """
    Reads Qt's data member 'GLenum QGles2SamplerData::glminfilter'.
    """
    #  reads the data member GLenum QGles2SamplerData::glminfilter
    return self.uglySide.call('ritual_get_17QGles2SamplerData11glminfilter')

  @glmagfilter.GET
  def _getGlmagfilter(self) -> int:
    """
    Reads Qt's data member 'GLenum QGles2SamplerData::glmagfilter'.
    """
    #  reads the data member GLenum QGles2SamplerData::glmagfilter
    return self.uglySide.call('ritual_get_17QGles2SamplerData11glmagfilter')

  @glwraps.GET
  def _getGlwraps(self) -> int:
    """
    Reads Qt's data member 'GLenum QGles2SamplerData::glwraps'.
    """
    #  reads the data member GLenum QGles2SamplerData::glwraps
    return self.uglySide.call('ritual_get_17QGles2SamplerData7glwraps')

  @glwrapt.GET
  def _getGlwrapt(self) -> int:
    """
    Reads Qt's data member 'GLenum QGles2SamplerData::glwrapt'.
    """
    #  reads the data member GLenum QGles2SamplerData::glwrapt
    return self.uglySide.call('ritual_get_17QGles2SamplerData7glwrapt')

  @glwrapr.GET
  def _getGlwrapr(self) -> int:
    """
    Reads Qt's data member 'GLenum QGles2SamplerData::glwrapr'.
    """
    #  reads the data member GLenum QGles2SamplerData::glwrapr
    return self.uglySide.call('ritual_get_17QGles2SamplerData7glwrapr')

  @gltexcomparefunc.GET
  def _getGltexcomparefunc(self) -> int:
    """
    Reads Qt's data member 'GLenum QGles2SamplerData::gltexcomparefunc'.
    """
    #  reads the data member GLenum QGles2SamplerData::gltexcomparefunc
    return self.uglySide.call(
        'ritual_get_17QGles2SamplerData16gltexcomparefunc',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @glminfilter.SET
  def _setGlminfilter(self, value: int) -> None:
    """
    Writes Qt's data member 'GLenum QGles2SamplerData::glminfilter'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('glminfilter', value, int)
    #  writes the data member GLenum QGles2SamplerData::glminfilter
    self.uglySide.call('ritual_set_17QGles2SamplerData11glminfilter', value)

  @glmagfilter.SET
  def _setGlmagfilter(self, value: int) -> None:
    """
    Writes Qt's data member 'GLenum QGles2SamplerData::glmagfilter'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('glmagfilter', value, int)
    #  writes the data member GLenum QGles2SamplerData::glmagfilter
    self.uglySide.call('ritual_set_17QGles2SamplerData11glmagfilter', value)

  @glwraps.SET
  def _setGlwraps(self, value: int) -> None:
    """
    Writes Qt's data member 'GLenum QGles2SamplerData::glwraps'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('glwraps', value, int)
    #  writes the data member GLenum QGles2SamplerData::glwraps
    self.uglySide.call('ritual_set_17QGles2SamplerData7glwraps', value)

  @glwrapt.SET
  def _setGlwrapt(self, value: int) -> None:
    """
    Writes Qt's data member 'GLenum QGles2SamplerData::glwrapt'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('glwrapt', value, int)
    #  writes the data member GLenum QGles2SamplerData::glwrapt
    self.uglySide.call('ritual_set_17QGles2SamplerData7glwrapt', value)

  @glwrapr.SET
  def _setGlwrapr(self, value: int) -> None:
    """
    Writes Qt's data member 'GLenum QGles2SamplerData::glwrapr'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('glwrapr', value, int)
    #  writes the data member GLenum QGles2SamplerData::glwrapr
    self.uglySide.call('ritual_set_17QGles2SamplerData7glwrapr', value)

  @gltexcomparefunc.SET
  def _setGltexcomparefunc(self, value: int) -> None:
    """
    Writes Qt's data member 'GLenum QGles2SamplerData::gltexcomparefunc'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('gltexcomparefunc', value, int)
    #  writes the data member GLenum QGles2SamplerData::gltexcomparefunc
    self.uglySide.call(
        'ritual_set_17QGles2SamplerData16gltexcomparefunc', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QGles2SamplerData:
    """
    Gives a new QGles2SamplerData made by Qt's copy constructor: a C++
    QGles2SamplerData of its own, which Python owns, holding what this one
    holds.
    """
    return QGles2SamplerData(self)

  def __deepcopy__(self, memo: dict) -> QGles2SamplerData:
    """As '__copy__': C++ copies a QGles2SamplerData whole."""
    return QGles2SamplerData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QGles2SamplerData::QGles2SamplerData()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgles2samplerdata.html#QGles2SamplerData
    """
    #  QGles2SamplerData::QGles2SamplerData()
    self._noteCreation(QGles2SamplerData, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN17QGles2SamplerDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QGles2SamplerData) -> None:
    """
    Notes what was given, for Qt's
    'QGles2SamplerData::QGles2SamplerData(const QGles2SamplerData &other)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgles2samplerdata.html#QGles2SamplerData

    Parameters
    ----------

    other : QGles2SamplerData
      Passed on as a value: Qt reads the C++ QGles2SamplerData, which stays
      Python's own.
    """
    #  QGles2SamplerData::QGles2SamplerData(const QGles2SamplerData &other)
    self._noteCreation(QGles2SamplerData, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN17QGles2SamplerDataC1ERKS_', self._valueOf(other),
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
