"""
QQuickStyledTextImgTag binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickstyledtext_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QQuickStyledTextImgTag to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals
from ..QtCore import QList


class QQuickStyledTextImgTag(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuickStyledTextImgTag: a plain Python object
  standing in front of one C++ QQuickStyledTextImgTag.

  What exists
  -----------

  No function of Qt's QQuickStyledTextImgTag yet. It can be made from Python,
  in 1 way; see '__init__'. The data members of Qt's QQuickStyledTextImgTag
  that Python can read are attributes, 5 in all: 'url', 'pos', 'size',
  'position', 'align'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQuickStyledTextImgTag::~QQuickStyledTextImgTag()': the destructor:
    Python never removes a C++ QQuickStyledTextImgTag.

  What to expect
  --------------

  - The C++ QQuickStyledTextImgTag is created at the first use, not by
    'QQuickStyledTextImgTag(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickStyledTextImgTag.
  """

  #  The enums Qt writes inside QQuickStyledTextImgTag, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class Align(CuteNum):
    """
    The enum 'QQuickStyledTextImgTag::Align' of Qt, with the 3 names Qt gives
    in it.
    """

    Bottom = Kee[int](0)
    Middle = Kee[int](1)
    Top = Kee[int](2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickStyledTextImgTag'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickStyledTextImgTag, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  url = Field()
  pos = Field()
  size = Field()
  position = Field()
  align = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @url.GET
  def _getUrl(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl QQuickStyledTextImgTag::url' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QQuickStyledTextImgTag. It keeps this object alive while it
    is held.
    """
    #  reads the data member QUrl QQuickStyledTextImgTag::url
    address = self.uglySide.call('ritual_get_22QQuickStyledTextImgTag3url')
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @pos.GET
  def _getPos(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QQuickStyledTextImgTag::pos' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQuickStyledTextImgTag. It keeps this object alive while it
    is held.
    """
    #  reads the data member QPointF QQuickStyledTextImgTag::pos
    address = self.uglySide.call('ritual_get_22QQuickStyledTextImgTag3pos')
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @size.GET
  def _getSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize QQuickStyledTextImgTag::size' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQuickStyledTextImgTag. It keeps this object alive while it
    is held.
    """
    #  reads the data member QSize QQuickStyledTextImgTag::size
    address = self.uglySide.call('ritual_get_22QQuickStyledTextImgTag4size')
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @position.GET
  def _getPosition(self) -> int:
    """
    Reads Qt's data member 'int QQuickStyledTextImgTag::position'.
    """
    #  reads the data member int QQuickStyledTextImgTag::position
    return self.uglySide.call('ritual_get_22QQuickStyledTextImgTag8position')

  @align.GET
  def _getAlign(self) -> Align:
    """
    Reads Qt's data member 'QQuickStyledTextImgTag::Align
    QQuickStyledTextImgTag::align'.
    """
    #  reads the data member Align QQuickStyledTextImgTag::align
    return QQuickStyledTextImgTag.Align(self.uglySide.call(
        'ritual_get_22QQuickStyledTextImgTag5align',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @url.SET
  def _setUrl(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl QQuickStyledTextImgTag::url'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('url', value, QUrl)
    #  writes the data member QUrl QQuickStyledTextImgTag::url
    self.uglySide.call(
        'ritual_set_22QQuickStyledTextImgTag3url', self._valueOf(value),
    )

  @pos.SET
  def _setPos(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QQuickStyledTextImgTag::pos'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('pos', value, QPointF)
    #  writes the data member QPointF QQuickStyledTextImgTag::pos
    self.uglySide.call(
        'ritual_set_22QQuickStyledTextImgTag3pos',
        self._valueOf(value, 'QPointF'),
    )

  @size.SET
  def _setSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QQuickStyledTextImgTag::size'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('size', value, QSize)
    #  writes the data member QSize QQuickStyledTextImgTag::size
    self.uglySide.call(
        'ritual_set_22QQuickStyledTextImgTag4size', self._valueOf(value),
    )

  @position.SET
  def _setPosition(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickStyledTextImgTag::position'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('position', value, int)
    #  writes the data member int QQuickStyledTextImgTag::position
    self.uglySide.call('ritual_set_22QQuickStyledTextImgTag8position', value)

  @align.SET
  def _setAlign(self, value: Align) -> None:
    """
    Writes Qt's data member 'QQuickStyledTextImgTag::Align
    QQuickStyledTextImgTag::align'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQuickStyledTextImgTag.Align):
      raise TypeException('align', value, QQuickStyledTextImgTag.Align)
    #  writes the data member Align QQuickStyledTextImgTag::align
    self.uglySide.call(
        'ritual_set_22QQuickStyledTextImgTag5align', value.value,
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
    'QQuickStyledTextImgTag::QQuickStyledTextImgTag()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstyledtextimgtag.html#QQuickStyledTextImgTag
    """
    #  QQuickStyledTextImgTag::QQuickStyledTextImgTag()
    self._noteCreation(QQuickStyledTextImgTag, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN22QQuickStyledTextImgTagC1Ev',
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


#  Qt's 'QList<QQuickStyledTextImgTag *>': the list of
#  QQuickStyledTextImgTag, which 'QList[QQuickStyledTextImgTag]' gives. It is
#  made here, so that there is one as soon as there can be a
#  QQuickStyledTextImgTag.
QList.createSpecialization(
    QQuickStyledTextImgTag, 'address',
    make='ritual_list_make_QQuickStyledTextImgTag_ptr',
    add='ritual_list_add_QQuickStyledTextImgTag_ptr',
    size='ritual_list_size_QQuickStyledTextImgTag_ptr',
    at='ritual_list_at_QQuickStyledTextImgTag_ptr',
    drop='ritual_list_drop_QQuickStyledTextImgTag_ptr',
)
