"""
QSGClipNode binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/qsgnode.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import QSGBasicGeometryNode

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QRectF
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QRectF = WAIT['QRectF']


class QSGClipNode(QSGBasicGeometryNode):
  """
  The cute side of Qt's QSGClipNode: a plain Python object standing in front
  of one C++ QSGClipNode.

  It is built on the cute 'QSGBasicGeometryNode', as Qt's QSGClipNode is
  built on Qt's QSGBasicGeometryNode, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSGClipNode that has a ritual and that Python can
  call so far, 4 names in all: 'setIsRectangular', 'isRectangular',
  'setClipRect', 'clipRect'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QSGClipNode that Python can read are
  attributes, 3 in all: 'm_is_rectangular', 'm_reserved', 'm_clip_rect'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSGClipNode::~QSGClipNode()': the destructor: Python never removes
    a C++ QSGClipNode.

  What to expect
  --------------

  - The C++ QSGClipNode is created at the first use, not by
    'QSGClipNode(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSGClipNode.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSGClipNode'

  #  A C++ QSGClipNode Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSGClipNode'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSGClipNode, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_is_rectangular = Field()
  m_reserved = Field()
  m_clip_rect = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_is_rectangular.GET
  def _getM_is_rectangular(self) -> int:
    """
    Reads Qt's data member 'uint QSGClipNode::m_is_rectangular'.
    """
    #  reads the data member uint QSGClipNode::m_is_rectangular
    return self.uglySide.call('ritual_get_11QSGClipNode16m_is_rectangular')

  @m_reserved.GET
  def _getM_reserved(self) -> int:
    """
    Reads Qt's data member 'uint QSGClipNode::m_reserved'.
    """
    #  reads the data member uint QSGClipNode::m_reserved
    return self.uglySide.call('ritual_get_11QSGClipNode10m_reserved')

  @m_clip_rect.GET
  def _getM_clip_rect(self) -> QRectF:
    """
    Reads Qt's data member 'QRectF QSGClipNode::m_clip_rect' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QSGClipNode. It keeps this object alive while it is held.
    """
    #  reads the data member QRectF QSGClipNode::m_clip_rect
    address = self.uglySide.call('ritual_get_11QSGClipNode11m_clip_rect')
    from ..QtCore import QRectF
    return QRectF._cuteInside(address, self)

  def isRectangular(self) -> bool:
    """
    Calls Qt's 'bool QSGClipNode::isRectangular() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgclipnode.html#isRectangular
    """
    #  bool QSGClipNode::isRectangular() const
    return self.uglySide.call('ritual_ZNK11QSGClipNode13isRectangularEv')

  def clipRect(self) -> QRectF:
    """
    Calls Qt's 'QRectF QSGClipNode::clipRect() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgclipnode.html#clipRect

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    #  QRectF QSGClipNode::clipRect() const
    address = self.uglySide.call('ritual_ZNK11QSGClipNode8clipRectEv')
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_is_rectangular.SET
  def _setM_is_rectangular(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QSGClipNode::m_is_rectangular'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_is_rectangular', value, int)
    #  writes the data member uint QSGClipNode::m_is_rectangular
    self.uglySide.call('ritual_set_11QSGClipNode16m_is_rectangular', value)

  @m_reserved.SET
  def _setM_reserved(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QSGClipNode::m_reserved'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_reserved', value, int)
    #  writes the data member uint QSGClipNode::m_reserved
    self.uglySide.call('ritual_set_11QSGClipNode10m_reserved', value)

  @m_clip_rect.SET
  def _setM_clip_rect(self, value: QRectF) -> None:
    """
    Writes Qt's data member 'QRectF QSGClipNode::m_clip_rect'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRectF
    if not isinstance(value, QRectF):
      raise TypeException('m_clip_rect', value, QRectF)
    #  writes the data member QRectF QSGClipNode::m_clip_rect
    self.uglySide.call(
        'ritual_set_11QSGClipNode11m_clip_rect', self._valueOf(value),
    )

  @overload(bool)
  def setIsRectangular(self, rectHint: bool) -> None:
    """
    Calls Qt's 'void QSGClipNode::setIsRectangular(bool rectHint)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgclipnode.html#setIsRectangular

    Parameters
    ----------

    rectHint : bool
      Passed on as it is.
    """
    #  void QSGClipNode::setIsRectangular(bool rectHint)
    self.uglySide.call(
        'ritual_ZN11QSGClipNode16setIsRectangularEb', rectHint,
    )

  @overload(QRectF)
  def setClipRect(self, rect: QRectF) -> None:
    """
    Calls Qt's 'void QSGClipNode::setClipRect(const QRectF &a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgclipnode.html#setClipRect

    Parameters
    ----------

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void QSGClipNode::setClipRect(const QRectF &a0)
    self.uglySide.call(
        'ritual_ZN11QSGClipNode11setClipRectERK6QRectF', self._valueOf(rect),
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
    Notes what was given, for Qt's 'QSGClipNode::QSGClipNode()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qsgclipnode.html#QSGClipNode
    """
    #  QSGClipNode::QSGClipNode()
    self._noteCreation(QSGClipNode, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN11QSGClipNodeC1Ev',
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
