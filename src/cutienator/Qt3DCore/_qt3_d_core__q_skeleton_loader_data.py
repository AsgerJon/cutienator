"""
Qt3DCore::QSkeletonLoaderData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DCore/6.12.0/Qt3DCore/private/qskeletonloader_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DCore::QSkeletonLoaderData to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QSkeletonLoaderData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DCore::QSkeletonLoaderData: a plain Python object
  standing in front of one C++ Qt3DCore::QSkeletonLoaderData.

  C++ hands a Qt3DCore::QSkeletonLoaderData around as a copy, so every C++
  Qt3DCore::QSkeletonLoaderData behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's Qt3DCore::QSkeletonLoaderData yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  Qt3DCore::QSkeletonLoaderData that Python can read are attributes, 2 in
  all: 'source', 'createJoints'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DCore::QSkeletonLoaderData::~QSkeletonLoaderData()': the
    destructor: Python removes its C++ Qt3DCore::QSkeletonLoaderData by it,
    and has no other use for it.

  What to expect
  --------------

  - The C++ Qt3DCore::QSkeletonLoaderData is created at the first use, not by
    'Qt3DCore::QSkeletonLoaderData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DCore::QSkeletonLoaderData back gives a copy the
    ritual made for Python, in a new cute Qt3DCore::QSkeletonLoaderData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DCore::QSkeletonLoaderData'

  #  Qt's '~Qt3DCore::QSkeletonLoaderData()'. Naming it makes this a value
  #  class: Python owns every C++ Qt3DCore::QSkeletonLoaderData behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN8Qt3DCore19QSkeletonLoaderDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DCore::QSkeletonLoaderData, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  source = Field()
  createJoints = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @source.GET
  def _getSource(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl Qt3DCore::QSkeletonLoaderData::source' in
    place: what it gives stands for the member itself, and a change made
    through it changes this Qt3DCore::QSkeletonLoaderData. It keeps this
    object alive while it is held.
    """
    #  reads the data member QUrl Qt3DCore::QSkeletonLoaderData::source
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore19QSkeletonLoaderData6source',
    )
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @createJoints.GET
  def _getCreateJoints(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DCore::QSkeletonLoaderData::createJoints'.
    """
    #  reads the data member bool Qt3DCore::QSkeletonLoaderData::createJoints
    return self.uglySide.call(
        'ritual_get_8Qt3DCore19QSkeletonLoaderData12createJoints',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @source.SET
  def _setSource(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl Qt3DCore::QSkeletonLoaderData::source'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('source', value, QUrl)
    #  writes the data member QUrl Qt3DCore::QSkeletonLoaderData::source
    self.uglySide.call(
        'ritual_set_8Qt3DCore19QSkeletonLoaderData6source',
        self._valueOf(value),
    )

  @createJoints.SET
  def _setCreateJoints(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DCore::QSkeletonLoaderData::createJoints'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('createJoints', value, bool)
    #  writes the data member bool
    #      Qt3DCore::QSkeletonLoaderData::createJoints
    self.uglySide.call(
        'ritual_set_8Qt3DCore19QSkeletonLoaderData12createJoints', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSkeletonLoaderData:
    """
    Gives a new Qt3DCore::QSkeletonLoaderData made by Qt's copy constructor:
    a C++ Qt3DCore::QSkeletonLoaderData of its own, which Python owns,
    holding what this one holds.
    """
    return QSkeletonLoaderData(self)

  def __deepcopy__(self, memo: dict) -> QSkeletonLoaderData:
    """As '__copy__': C++ copies a Qt3DCore::QSkeletonLoaderData whole."""
    return QSkeletonLoaderData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DCore::QSkeletonLoaderData::QSkeletonLoaderData()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qskeletonloaderdata.html
    """
    #  Qt3DCore::QSkeletonLoaderData::QSkeletonLoaderData()
    self._noteCreation(QSkeletonLoaderData, lambda: Rituals.callFrom(
        'Qt3DCore', 'ritual_ZN8Qt3DCore19QSkeletonLoaderDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSkeletonLoaderData) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DCore::QSkeletonLoaderData::QSkeletonLoaderData(const
    Qt3DCore::QSkeletonLoaderData &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qskeletonloaderdata.html

    Parameters
    ----------

    other : QSkeletonLoaderData
      Passed on as a value: Qt reads the C++ Qt3DCore::QSkeletonLoaderData,
      which stays Python's own.
    """
    #  Qt3DCore::QSkeletonLoaderData::QSkeletonLoaderData(const
    #      Qt3DCore::QSkeletonLoaderData &other)
    self._noteCreation(QSkeletonLoaderData, lambda: Rituals.callFrom(
        'Qt3DCore', 'ritual_ZN8Qt3DCore19QSkeletonLoaderDataC1ERKS0_',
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
