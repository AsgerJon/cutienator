"""
IntermediateBuffer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qdrawhelper_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means IntermediateBuffer to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class IntermediateBuffer(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's IntermediateBuffer: a plain Python object standing in
  front of one C++ IntermediateBuffer.

  C++ hands a IntermediateBuffer around as a copy, so every C++
  IntermediateBuffer behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's IntermediateBuffer yet. It can be made from Python, in
  2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'IntermediateBuffer::~IntermediateBuffer()': the destructor: Python
    removes its C++ IntermediateBuffer by it, and has no other use for it.

  What to expect
  --------------

  - The C++ IntermediateBuffer is created at the first use, not by
    'IntermediateBuffer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a IntermediateBuffer back gives a copy the ritual made
    for Python, in a new cute IntermediateBuffer.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'IntermediateBuffer'

  #  Qt's '~IntermediateBuffer()'. Naming it makes this a value class: Python
  #  owns every C++ IntermediateBuffer behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18IntermediateBufferD1Ev'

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

  def __copy__(self) -> IntermediateBuffer:
    """
    Gives a new IntermediateBuffer made by Qt's copy constructor: a C++
    IntermediateBuffer of its own, which Python owns, holding what this one
    holds.
    """
    return IntermediateBuffer(self)

  def __deepcopy__(self, memo: dict) -> IntermediateBuffer:
    """As '__copy__': C++ copies a IntermediateBuffer whole."""
    return IntermediateBuffer(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'IntermediateBuffer::IntermediateBuffer()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/intermediatebuffer.html#IntermediateBuffer
    """
    #  IntermediateBuffer::IntermediateBuffer()
    self._noteCreation(IntermediateBuffer, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN18IntermediateBufferC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: IntermediateBuffer) -> None:
    """
    Notes what was given, for Qt's
    'IntermediateBuffer::IntermediateBuffer(const IntermediateBuffer
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/intermediatebuffer.html#IntermediateBuffer

    Parameters
    ----------

    other : IntermediateBuffer
      Passed on as a value: Qt reads the C++ IntermediateBuffer, which stays
      Python's own.
    """
    #  IntermediateBuffer::IntermediateBuffer(const IntermediateBuffer
    #      &other)
    self._noteCreation(IntermediateBuffer, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN18IntermediateBufferC1ERKS_',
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
