"""
Qt3DAnimation::Animation::ClipFormat binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DAnimation/6.12.0/Qt3DAnimation/private/animationutils_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DAnimation::Animation::ClipFormat to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList


class ClipFormat(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DAnimation::Animation::ClipFormat: a plain Python
  object standing in front of one C++ Qt3DAnimation::Animation::ClipFormat.

  C++ hands a Qt3DAnimation::Animation::ClipFormat around as a copy, so every
  C++ Qt3DAnimation::Animation::ClipFormat behind a cute one is Python's own:
  it is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  No function of Qt's Qt3DAnimation::Animation::ClipFormat yet. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  Qt3DAnimation::Animation::ClipFormat that Python can read are attributes, 4
  in all: 'sourceClipIndices', 'sourceClipMask', 'namesAndTypes',
  'defaultComponentValues'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DAnimation::Animation::ClipFormat::~ClipFormat()': the
    destructor: Python removes its C++ Qt3DAnimation::Animation::ClipFormat
    by it, and has no other use for it.

  What to expect
  --------------

  - The C++ Qt3DAnimation::Animation::ClipFormat is created at the first use,
    not by 'Qt3DAnimation::Animation::ClipFormat(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DAnimation::Animation::ClipFormat back gives a
    copy the ritual made for Python, in a new cute
    Qt3DAnimation::Animation::ClipFormat.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DAnimation::Animation::ClipFormat'

  #  Qt's '~Qt3DAnimation::Animation::ClipFormat()'. Naming it makes this a
  #  value class: Python owns every C++ Qt3DAnimation::Animation::ClipFormat
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN13Qt3DAnimation9Animation10ClipFormatD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DAnimation::Animation::ClipFormat, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  sourceClipIndices = Field()
  sourceClipMask = Field()
  namesAndTypes = Field()
  defaultComponentValues = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @sourceClipIndices.GET
  def _getSourceClipIndices(self) -> QList['qint64']:
    """
    Reads Qt's data member 'Qt3DAnimation::Animation::ComponentIndices
    Qt3DAnimation::Animation::ClipFormat::sourceClipIndices' in place: what
    it gives stands for the member itself, and a change made through it
    changes this Qt3DAnimation::Animation::ClipFormat. It keeps this object
    alive while it is held.
    """
    #  reads the data member ComponentIndices
    #      Qt3DAnimation::Animation::ClipFormat::sourceClipIndices
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation10ClipFormat17sourceClipIndice'
        's',
    )
    return QList['qint64']._cuteInside(address, self)

  @sourceClipMask.GET
  def _getSourceClipMask(self) -> QList[QBitArray]:
    """
    Reads Qt's data member 'QVector<QBitArray>
    Qt3DAnimation::Animation::ClipFormat::sourceClipMask' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DAnimation::Animation::ClipFormat. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVector<QBitArray>
    #      Qt3DAnimation::Animation::ClipFormat::sourceClipMask
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation10ClipFormat14sourceClipMask',
    )
    from ..QtCore import QBitArray
    return QList[QBitArray]._cuteInside(address, self)

  @namesAndTypes.GET
  def _getNamesAndTypes(
      self,
  ) -> QList[Qt3DAnimation.Animation.ChannelNameAndType]:
    """
    Reads Qt's data member
    'QVector<Qt3DAnimation::Animation::ChannelNameAndType>
    Qt3DAnimation::Animation::ClipFormat::namesAndTypes' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DAnimation::Animation::ClipFormat. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVector<ChannelNameAndType>
    #      Qt3DAnimation::Animation::ClipFormat::namesAndTypes
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation10ClipFormat13namesAndTypes',
    )
    return QList[Qt3DAnimation.Animation.ChannelNameAndType]._cuteInside(address, self)

  @defaultComponentValues.GET
  def _getDefaultComponentValues(
      self,
  ) -> QList[Qt3DAnimation.Animation.ComponentValue]:
    """
    Reads Qt's data member 'QVector<Qt3DAnimation::Animation::ComponentValue>
    Qt3DAnimation::Animation::ClipFormat::defaultComponentValues' in place:
    what it gives stands for the member itself, and a change made through it
    changes this Qt3DAnimation::Animation::ClipFormat. It keeps this object
    alive while it is held.
    """
    #  reads the data member QVector<ComponentValue>
    #      Qt3DAnimation::Animation::ClipFormat::defaultComponentValues
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation10ClipFormat22defaultComponent'
        'Values',
    )
    return QList[Qt3DAnimation.Animation.ComponentValue]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @sourceClipIndices.SET
  def _setSourceClipIndices(self, value: QList['qint64']) -> None:
    """
    Writes Qt's data member 'Qt3DAnimation::Animation::ComponentIndices
    Qt3DAnimation::Animation::ClipFormat::sourceClipIndices'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList['qint64'](value)
    if not isinstance(value, QList['qint64']):
      raise TypeException('sourceClipIndices', value, QList['qint64'])
    #  writes the data member ComponentIndices
    #      Qt3DAnimation::Animation::ClipFormat::sourceClipIndices
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation10ClipFormat17sourceClipIndice'
        's',
        self._valueOf(value),
    )

  @sourceClipMask.SET
  def _setSourceClipMask(self, value: QList[QBitArray]) -> None:
    """
    Writes Qt's data member 'QVector<QBitArray>
    Qt3DAnimation::Animation::ClipFormat::sourceClipMask'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QBitArray
    if isinstance(value, (list, tuple)):
      value = QList[QBitArray](value)
    if not isinstance(value, QList[QBitArray]):
      raise TypeException('sourceClipMask', value, QList[QBitArray])
    #  writes the data member QVector<QBitArray>
    #      Qt3DAnimation::Animation::ClipFormat::sourceClipMask
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation10ClipFormat14sourceClipMask',
        self._valueOf(value),
    )

  @namesAndTypes.SET
  def _setNamesAndTypes(
      self,
      value: QList[Qt3DAnimation.Animation.ChannelNameAndType],
  ) -> None:
    """
    Writes Qt's data member
    'QVector<Qt3DAnimation::Animation::ChannelNameAndType>
    Qt3DAnimation::Animation::ClipFormat::namesAndTypes'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DAnimation.Animation.ChannelNameAndType](value)
    if not isinstance(value, QList[Qt3DAnimation.Animation.ChannelNameAndType]):
      raise TypeException(
          'namesAndTypes', value, QList[Qt3DAnimation.Animation.ChannelNameAndType])
    #  writes the data member QVector<ChannelNameAndType>
    #      Qt3DAnimation::Animation::ClipFormat::namesAndTypes
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation10ClipFormat13namesAndTypes',
        self._valueOf(value),
    )

  @defaultComponentValues.SET
  def _setDefaultComponentValues(
      self,
      value: QList[Qt3DAnimation.Animation.ComponentValue],
  ) -> None:
    """
    Writes Qt's data member
    'QVector<Qt3DAnimation::Animation::ComponentValue>
    Qt3DAnimation::Animation::ClipFormat::defaultComponentValues'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DAnimation.Animation.ComponentValue](value)
    if not isinstance(value, QList[Qt3DAnimation.Animation.ComponentValue]):
      raise TypeException(
          'defaultComponentValues', value, QList[Qt3DAnimation.Animation.ComponentValue])
    #  writes the data member QVector<ComponentValue>
    #      Qt3DAnimation::Animation::ClipFormat::defaultComponentValues
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation10ClipFormat22defaultComponent'
        'Values',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> ClipFormat:
    """
    Gives a new Qt3DAnimation::Animation::ClipFormat made by Qt's copy
    constructor: a C++ Qt3DAnimation::Animation::ClipFormat of its own, which
    Python owns, holding what this one holds.
    """
    return ClipFormat(self)

  def __deepcopy__(self, memo: dict) -> ClipFormat:
    """As '__copy__': C++ copies a Qt3DAnimation::Animation::ClipFormat whole."""
    return ClipFormat(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DAnimation::Animation::ClipFormat::ClipFormat()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-clipformat.html#ClipFormat
    """
    #  Qt3DAnimation::Animation::ClipFormat::ClipFormat()
    self._noteCreation(ClipFormat, lambda: Rituals.callFrom(
        'Qt3DAnimation',
        'ritual_ZN13Qt3DAnimation9Animation10ClipFormatC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: ClipFormat) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DAnimation::Animation::ClipFormat::ClipFormat(const
    Qt3DAnimation::Animation::ClipFormat &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-clipformat.html#ClipFormat

    Parameters
    ----------

    other : ClipFormat
      Passed on as a value: Qt reads the C++
      Qt3DAnimation::Animation::ClipFormat, which stays Python's own.
    """
    #  Qt3DAnimation::Animation::ClipFormat::ClipFormat(const
    #      Qt3DAnimation::Animation::ClipFormat &other)
    self._noteCreation(ClipFormat, lambda: Rituals.callFrom(
        'Qt3DAnimation',
        'ritual_ZN13Qt3DAnimation9Animation10ClipFormatC1ERKS1_',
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


#  Qt's 'QList<Qt3DAnimation::Animation::ClipFormat>': the list of
#  Qt3DAnimation::Animation::ClipFormat, which 'QList[ClipFormat]' gives. It
#  is made here, so that there is one as soon as there can be a
#  Qt3DAnimation::Animation::ClipFormat.
QList.createSpecialization(
    ClipFormat, 'value',
    make='ritual_list_make_Qt3DAnimation__Animation__ClipFormat',
    add='ritual_list_add_Qt3DAnimation__Animation__ClipFormat',
    size='ritual_list_size_Qt3DAnimation__Animation__ClipFormat',
    at='ritual_list_at_Qt3DAnimation__Animation__ClipFormat',
    drop='ritual_list_drop_Qt3DAnimation__Animation__ClipFormat',
)
