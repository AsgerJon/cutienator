"""
QCanvasPainterItemPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCanvasPainter/6.12.0/QtCanvasPainter/private/qcanvaspainteritem_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QCanvasPainterItemPrivate to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QMap

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QCanvasPainterItem

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QCanvasPainterItemPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QCanvasPainterItemPrivate: a plain Python object
  standing in front of one C++ QCanvasPainterItemPrivate.

  What exists
  -----------

  Every function of Qt's QCanvasPainterItemPrivate that has a ritual and that
  Python can call so far, 2 names in all: 'q_func', 'updateDebug'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  QCanvasPainterItemPrivate that Python can read are attributes, 4 in all:
  'm_renderer', 'm_fillColor', 'm_debugData', 'm_debugDataChanged'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QCanvasPainterItem *QCanvasPainterItemPrivate::q_func()
    const': takes in Python what 'QCanvasPainterItem
    *QCanvasPainterItemPrivate::q_func()' takes.

  What has no ritual
  ------------------

  2 of the 6 functions Qt declares: 2 leans on
  'QCanvasPainterDebugCounterUtils.

  What to expect
  --------------

  - The C++ QCanvasPainterItemPrivate is created at the first use, not by
    'QCanvasPainterItemPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QCanvasPainterItemPrivate.
  - Each name of Qt's QCanvasPainterItemPrivate that has no cute function
    yet, 'updateDebugData', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCanvasPainterItemPrivate'

  #  A C++ QCanvasPainterItemPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QCanvasPainterItemPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCanvasPainterItemPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_renderer = Field()
  m_fillColor = Field()
  m_debugData = Field()
  m_debugDataChanged = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_renderer.GET
  def _getM_renderer(self) -> Optional[QCanvasPainterItemRenderer]:
    """
    Reads Qt's data member 'QCanvasPainterItemRenderer *
    QCanvasPainterItemPrivate::m_renderer'.
    """
    #  reads the data member QCanvasPainterItemRenderer *
    #      QCanvasPainterItemPrivate::m_renderer
    address = self.uglySide.call(
        'ritual_get_25QCanvasPainterItemPrivate10m_renderer',
    )
    from . import QCanvasPainterItemRenderer
    return QCanvasPainterItemRenderer._cuteAt(address)

  @m_fillColor.GET
  def _getM_fillColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor QCanvasPainterItemPrivate::m_fillColor' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QCanvasPainterItemPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QColor QCanvasPainterItemPrivate::m_fillColor
    address = self.uglySide.call(
        'ritual_get_25QCanvasPainterItemPrivate11m_fillColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_debugData.GET
  def _getM_debugData(self) -> QMap[str, QVariant]:
    """
    Reads Qt's data member 'QVariantMap
    QCanvasPainterItemPrivate::m_debugData' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QCanvasPainterItemPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QVariantMap
    #      QCanvasPainterItemPrivate::m_debugData
    address = self.uglySide.call(
        'ritual_get_25QCanvasPainterItemPrivate11m_debugData',
    )
    from ..QtCore import QVariant
    return QMap[str, QVariant]._cuteInside(address, self)

  @m_debugDataChanged.GET
  def _getM_debugDataChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    QCanvasPainterItemPrivate::m_debugDataChanged'.
    """
    #  reads the data member bool
    #      QCanvasPainterItemPrivate::m_debugDataChanged
    return self.uglySide.call(
        'ritual_get_25QCanvasPainterItemPrivate18m_debugDataChanged',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_renderer.SET
  def _setM_renderer(self, value: QCanvasPainterItemRenderer) -> None:
    """
    Writes Qt's data member 'QCanvasPainterItemRenderer *
    QCanvasPainterItemPrivate::m_renderer'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QCanvasPainterItemRenderer
    if not isinstance(value, (QCanvasPainterItemRenderer, NoneType)):
      raise TypeException(
          'm_renderer', value, QCanvasPainterItemRenderer, NoneType)
    #  writes the data member QCanvasPainterItemRenderer *
    #      QCanvasPainterItemPrivate::m_renderer
    self.uglySide.call(
        'ritual_set_25QCanvasPainterItemPrivate10m_renderer',
        self._addressOf(value),
    )

  @m_fillColor.SET
  def _setM_fillColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor QCanvasPainterItemPrivate::m_fillColor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_fillColor', value, QColor)
    #  writes the data member QColor QCanvasPainterItemPrivate::m_fillColor
    self.uglySide.call(
        'ritual_set_25QCanvasPainterItemPrivate11m_fillColor',
        self._valueOf(value),
    )

  @m_debugData.SET
  def _setM_debugData(self, value: QMap[str, QVariant]) -> None:
    """
    Writes Qt's data member 'QVariantMap
    QCanvasPainterItemPrivate::m_debugData'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if isinstance(value, (list, tuple)):
      value = QMap[str, QVariant](value)
    if not isinstance(value, QMap[str, QVariant]):
      raise TypeException('m_debugData', value, QMap[str, QVariant])
    #  writes the data member QVariantMap
    #      QCanvasPainterItemPrivate::m_debugData
    self.uglySide.call(
        'ritual_set_25QCanvasPainterItemPrivate11m_debugData',
        self._valueOf(value),
    )

  @m_debugDataChanged.SET
  def _setM_debugDataChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QCanvasPainterItemPrivate::m_debugDataChanged'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_debugDataChanged', value, bool)
    #  writes the data member bool
    #      QCanvasPainterItemPrivate::m_debugDataChanged
    self.uglySide.call(
        'ritual_set_25QCanvasPainterItemPrivate18m_debugDataChanged', value,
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
    'QCanvasPainterItemPrivate::QCanvasPainterItemPrivate()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvaspainteritemprivate.html
    """
    #  QCanvasPainterItemPrivate::QCanvasPainterItemPrivate()
    self._noteCreation(QCanvasPainterItemPrivate, lambda: Rituals.callFrom(
        'QtCanvasPainter', 'ritual_ZN25QCanvasPainterItemPrivateC1Ev',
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

  def q_func(self) -> Optional[QCanvasPainterItem]:
    """
    Calls Qt's 'QCanvasPainterItem *QCanvasPainterItemPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvaspainteritemprivate.html#q_func

    Returns
    -------

    Optional[QCanvasPainterItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QCanvasPainterItem *QCanvasPainterItemPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN25QCanvasPainterItemPrivate6q_funcEv',
    )
    from . import QCanvasPainterItem
    return QCanvasPainterItem._cuteAt(address)

  def updateDebug(self) -> None:
    """
    Calls Qt's 'void QCanvasPainterItemPrivate::updateDebug()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvaspainteritemprivate.html#updateDebug
    """
    #  void QCanvasPainterItemPrivate::updateDebug()
    self.uglySide.call('ritual_ZN25QCanvasPainterItemPrivate11updateDebugEv')

  @staticmethod
  def updateDebugData(*__, **_) -> Never:
    """
    Qt's 'void QCanvasPainterItemPrivate::updateDebugData(const
    QCDebugCounters &debugCounters)': leans on
    'QCanvasPainterDebugCounterUtils::fillDebugCounters(QMap<QString,
    QVariant>*, QCDebugCounters const&)', which Qt's source does not mark for
    use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QCanvasPainterItemPrivate.updateDebugData' has no cute function "
        "yet. Qt's 'void QCanvasPainterItemPrivate::updateDebugData(const "
        "QCDebugCounters &debugCounters)': leans on "
        "'QCanvasPainterDebugCounterUtils::fillDebugCounters(QMap<QString, "
        "QVariant>*, QCDebugCounters const&)', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")
