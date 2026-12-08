"""
QSGRenderNodePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qsgrendernode_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QSGRenderNodePrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QSGRenderNode
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QSGRenderNode = WAIT['QSGRenderNode']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSGRenderNodePrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSGRenderNodePrivate: a plain Python object standing
  in front of one C++ QSGRenderNodePrivate.

  C++ hands a QSGRenderNodePrivate around as a copy, so every C++
  QSGRenderNodePrivate behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSGRenderNodePrivate that has a ritual and that
  Python can call so far, 1 name in all: 'get'. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's QSGRenderNodePrivate
  that Python can read are attributes, 5 in all: 'm_matrix', 'm_clip_list',
  'm_opacity', 'm_rt', 'm_localMatrix'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSGRenderNodePrivate::~QSGRenderNodePrivate()': the destructor:
    Python removes its C++ QSGRenderNodePrivate by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QSGRenderNodePrivate is created at the first use, not by
    'QSGRenderNodePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSGRenderNodePrivate back gives a copy the ritual
    made for Python, in a new cute QSGRenderNodePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QSGRenderNode)
  @overload(NoneType)
  def get(node: Optional[QSGRenderNode]) -> Optional[QSGRenderNodePrivate]:
    """
    Calls Qt's 'QSGRenderNodePrivate *QSGRenderNodePrivate::get(QSGRenderNode
    *node)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgrendernodeprivate.html#get

    Parameters
    ----------

    node : Optional[QSGRenderNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QSGRenderNodePrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGRenderNodePrivate *QSGRenderNodePrivate::get(QSGRenderNode *node)
    address = Rituals.callFrom(
        'QtQuick', 'ritual_ZN20QSGRenderNodePrivate3getEP13QSGRenderNode',
        CuteMixin._addressOf(node),
    )
    return QSGRenderNodePrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSGRenderNodePrivate'

  #  Qt's '~QSGRenderNodePrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QSGRenderNodePrivate behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN20QSGRenderNodePrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSGRenderNodePrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_matrix = Field()
  m_clip_list = Field()
  m_opacity = Field()
  m_rt = Field()
  m_localMatrix = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_matrix.GET
  def _getM_matrix(self) -> Optional[QMatrix4x4]:
    """
    Reads Qt's data member 'const QMatrix4x4 *
    QSGRenderNodePrivate::m_matrix'.
    """
    #  reads the data member const QMatrix4x4 *
    #      QSGRenderNodePrivate::m_matrix
    address = self.uglySide.call(
        'ritual_get_20QSGRenderNodePrivate8m_matrix',
    )
    from ..QtGui import QMatrix4x4
    return QMatrix4x4._cuteAt(address)

  @m_clip_list.GET
  def _getM_clip_list(self) -> Optional[QSGClipNode]:
    """
    Reads Qt's data member 'const QSGClipNode *
    QSGRenderNodePrivate::m_clip_list'.
    """
    #  reads the data member const QSGClipNode *
    #      QSGRenderNodePrivate::m_clip_list
    address = self.uglySide.call(
        'ritual_get_20QSGRenderNodePrivate11m_clip_list',
    )
    from . import QSGClipNode
    return QSGClipNode._cuteAt(address)

  @m_opacity.GET
  def _getM_opacity(self) -> float:
    """
    Reads Qt's data member 'qreal QSGRenderNodePrivate::m_opacity'.
    """
    #  reads the data member qreal QSGRenderNodePrivate::m_opacity
    return self.uglySide.call('ritual_get_20QSGRenderNodePrivate9m_opacity')

  @m_rt.GET
  def _getM_rt(self) -> QSGRenderTarget:
    """
    Reads Qt's data member 'QSGRenderTarget QSGRenderNodePrivate::m_rt' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSGRenderNodePrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QSGRenderTarget QSGRenderNodePrivate::m_rt
    address = self.uglySide.call('ritual_get_20QSGRenderNodePrivate4m_rt')
    from . import QSGRenderTarget
    return QSGRenderTarget._cuteInside(address, self)

  @m_localMatrix.GET
  def _getM_localMatrix(self) -> QMatrix4x4:
    """
    Reads Qt's data member 'QMatrix4x4 QSGRenderNodePrivate::m_localMatrix'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QSGRenderNodePrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QMatrix4x4 QSGRenderNodePrivate::m_localMatrix
    address = self.uglySide.call(
        'ritual_get_20QSGRenderNodePrivate13m_localMatrix',
    )
    from ..QtGui import QMatrix4x4
    return QMatrix4x4._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_matrix.SET
  def _setM_matrix(self, value: QMatrix4x4) -> None:
    """
    Writes Qt's data member 'const QMatrix4x4 *
    QSGRenderNodePrivate::m_matrix'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtGui import QMatrix4x4
    if not isinstance(value, (QMatrix4x4, NoneType)):
      raise TypeException('m_matrix', value, QMatrix4x4, NoneType)
    #  writes the data member const QMatrix4x4 *
    #      QSGRenderNodePrivate::m_matrix
    self.uglySide.call(
        'ritual_set_20QSGRenderNodePrivate8m_matrix', self._addressOf(value),
    )

  @m_clip_list.SET
  def _setM_clip_list(self, value: QSGClipNode) -> None:
    """
    Writes Qt's data member 'const QSGClipNode *
    QSGRenderNodePrivate::m_clip_list'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSGClipNode
    if not isinstance(value, (QSGClipNode, NoneType)):
      raise TypeException('m_clip_list', value, QSGClipNode, NoneType)
    #  writes the data member const QSGClipNode *
    #      QSGRenderNodePrivate::m_clip_list
    self.uglySide.call(
        'ritual_set_20QSGRenderNodePrivate11m_clip_list',
        self._addressOf(value),
    )

  @m_opacity.SET
  def _setM_opacity(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QSGRenderNodePrivate::m_opacity'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_opacity', value, int, float)
    #  writes the data member qreal QSGRenderNodePrivate::m_opacity
    self.uglySide.call('ritual_set_20QSGRenderNodePrivate9m_opacity', value)

  @m_rt.SET
  def _setM_rt(self, value: QSGRenderTarget) -> None:
    """
    Writes Qt's data member 'QSGRenderTarget QSGRenderNodePrivate::m_rt'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSGRenderTarget
    if not isinstance(value, QSGRenderTarget):
      raise TypeException('m_rt', value, QSGRenderTarget)
    #  writes the data member QSGRenderTarget QSGRenderNodePrivate::m_rt
    self.uglySide.call(
        'ritual_set_20QSGRenderNodePrivate4m_rt', self._valueOf(value),
    )

  @m_localMatrix.SET
  def _setM_localMatrix(self, value: QMatrix4x4) -> None:
    """
    Writes Qt's data member 'QMatrix4x4 QSGRenderNodePrivate::m_localMatrix'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QMatrix4x4
    if not isinstance(value, QMatrix4x4):
      raise TypeException('m_localMatrix', value, QMatrix4x4)
    #  writes the data member QMatrix4x4 QSGRenderNodePrivate::m_localMatrix
    self.uglySide.call(
        'ritual_set_20QSGRenderNodePrivate13m_localMatrix',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSGRenderNodePrivate:
    """
    Gives a new QSGRenderNodePrivate made by Qt's copy constructor: a C++
    QSGRenderNodePrivate of its own, which Python owns, holding what this one
    holds.
    """
    return QSGRenderNodePrivate(self)

  def __deepcopy__(self, memo: dict) -> QSGRenderNodePrivate:
    """As '__copy__': C++ copies a QSGRenderNodePrivate whole."""
    return QSGRenderNodePrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSGRenderNodePrivate::QSGRenderNodePrivate()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrendernodeprivate.html#QSGRenderNodePrivate
    """
    #  QSGRenderNodePrivate::QSGRenderNodePrivate()
    self._noteCreation(QSGRenderNodePrivate, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN20QSGRenderNodePrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSGRenderNodePrivate) -> None:
    """
    Notes what was given, for Qt's
    'QSGRenderNodePrivate::QSGRenderNodePrivate(const QSGRenderNodePrivate
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrendernodeprivate.html#QSGRenderNodePrivate

    Parameters
    ----------

    other : QSGRenderNodePrivate
      Passed on as a value: Qt reads the C++ QSGRenderNodePrivate, which
      stays Python's own.
    """
    #  QSGRenderNodePrivate::QSGRenderNodePrivate(const QSGRenderNodePrivate
    #      &other)
    self._noteCreation(QSGRenderNodePrivate, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN20QSGRenderNodePrivateC1ERKS_',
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
