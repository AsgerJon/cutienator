"""
Qt3DAnimation::QAnimationClipLoaderData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DAnimation/6.12.0/Qt3DAnimation/private/qanimationcliploader_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means Qt3DAnimation::QAnimationClipLoaderData to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QAnimationClipLoaderData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DAnimation::QAnimationClipLoaderData: a plain
  Python object standing in front of one C++
  Qt3DAnimation::QAnimationClipLoaderData.

  C++ hands a Qt3DAnimation::QAnimationClipLoaderData around as a copy, so
  every C++ Qt3DAnimation::QAnimationClipLoaderData behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  No function of Qt's Qt3DAnimation::QAnimationClipLoaderData yet. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  Qt3DAnimation::QAnimationClipLoaderData that Python can read are
  attributes, 1 in all: 'source'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'Qt3DAnimation::QAnimationClipLoaderData::~QAnimationClipLoaderData()':
    the destructor: Python removes its C++
    Qt3DAnimation::QAnimationClipLoaderData by it, and has no other use for
    it.

  What to expect
  --------------

  - The C++ Qt3DAnimation::QAnimationClipLoaderData is created at the first
    use, not by 'Qt3DAnimation::QAnimationClipLoaderData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DAnimation::QAnimationClipLoaderData back gives a
    copy the ritual made for Python, in a new cute
    Qt3DAnimation::QAnimationClipLoaderData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DAnimation::QAnimationClipLoaderData'

  #  Qt's '~Qt3DAnimation::QAnimationClipLoaderData()'. Naming it makes this
  #  a value class: Python owns every C++
  #  Qt3DAnimation::QAnimationClipLoaderData behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN13Qt3DAnimation24QAnimationClipLoaderDataD1Ev')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DAnimation::QAnimationClipLoaderData, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  source = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @source.GET
  def _getSource(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl
    Qt3DAnimation::QAnimationClipLoaderData::source' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DAnimation::QAnimationClipLoaderData. It keeps this object alive while
    it is held.
    """
    #  reads the data member QUrl
    #      Qt3DAnimation::QAnimationClipLoaderData::source
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation24QAnimationClipLoaderData6source',
    )
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @source.SET
  def _setSource(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl
    Qt3DAnimation::QAnimationClipLoaderData::source'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('source', value, QUrl)
    #  writes the data member QUrl
    #      Qt3DAnimation::QAnimationClipLoaderData::source
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation24QAnimationClipLoaderData6source',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QAnimationClipLoaderData:
    """
    Gives a new Qt3DAnimation::QAnimationClipLoaderData made by Qt's copy
    constructor: a C++ Qt3DAnimation::QAnimationClipLoaderData of its own,
    which Python owns, holding what this one holds.
    """
    return QAnimationClipLoaderData(self)

  def __deepcopy__(self, memo: dict) -> QAnimationClipLoaderData:
    """As '__copy__': C++ copies a Qt3DAnimation::QAnimationClipLoaderData whole."""
    return QAnimationClipLoaderData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DAnimation::QAnimationClipLoaderData::QAnimationClipLoaderData()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qanimationcliploaderdata.html
    """
    #  Qt3DAnimation::QAnimationClipLoaderData::QAnimationClipLoaderData()
    self._noteCreation(QAnimationClipLoaderData, lambda: Rituals.callFrom(
        'Qt3DAnimation',
        'ritual_ZN13Qt3DAnimation24QAnimationClipLoaderDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QAnimationClipLoaderData) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DAnimation::QAnimationClipLoaderData::QAnimationClipLoaderData(const
    Qt3DAnimation::QAnimationClipLoaderData &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qanimationcliploaderdata.html

    Parameters
    ----------

    other : QAnimationClipLoaderData
      Passed on as a value: Qt reads the C++
      Qt3DAnimation::QAnimationClipLoaderData, which stays Python's own.
    """
    #  Qt3DAnimation::QAnimationClipLoaderData::QAnimationClipLoaderData(
    #      const Qt3DAnimation::QAnimationClipLoaderData &other)
    self._noteCreation(QAnimationClipLoaderData, lambda: Rituals.callFrom(
        'Qt3DAnimation',
        'ritual_ZN13Qt3DAnimation24QAnimationClipLoaderDataC1ERKS0_',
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
