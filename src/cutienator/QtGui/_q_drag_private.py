"""
QDragPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qdnd_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QDragPrivate to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtCore import Qt, QObjectPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QDragPrivate(QObjectPrivate):
  """
  The cute side of Qt's QDragPrivate: a plain Python object standing in front
  of one C++ QDragPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QDragPrivate is built on
  Qt's QObjectPrivate, and has everything that class has.

  What exists
  -----------

  No function of Qt's QDragPrivate yet. It can be made from Python, in 1 way;
  see '__init__'. The data members of Qt's QDragPrivate that Python can read
  are attributes, 8 in all: 'source', 'target', 'data', 'pixmap', 'hotspot',
  'executed_action', 'supported_actions', 'default_action'; see the section
  'NAMESPACE'.

  What to expect
  --------------

  - The C++ QDragPrivate is created at the first use, not by
    'QDragPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QDragPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDragPrivate'

  #  A C++ QDragPrivate Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QDragPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QDragPrivate, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  source = Field()
  target = Field()
  data = Field()
  pixmap = Field()
  hotspot = Field()
  executed_action = Field()
  supported_actions = Field()
  default_action = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @source.GET
  def _getSource(self) -> Optional[QObject]:
    """
    Reads Qt's data member 'QObject * QDragPrivate::source'.
    """
    #  reads the data member QObject * QDragPrivate::source
    address = self.uglySide.call('ritual_get_12QDragPrivate6source')
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  @target.GET
  def _getTarget(self) -> Optional[QObject]:
    """
    Reads Qt's data member 'QObject * QDragPrivate::target'.
    """
    #  reads the data member QObject * QDragPrivate::target
    address = self.uglySide.call('ritual_get_12QDragPrivate6target')
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  @data.GET
  def _getData(self) -> Optional[QMimeData]:
    """
    Reads Qt's data member 'QMimeData * QDragPrivate::data'.
    """
    #  reads the data member QMimeData * QDragPrivate::data
    address = self.uglySide.call('ritual_get_12QDragPrivate4data')
    from ..QtCore import QMimeData
    return QMimeData._cuteAt(address)

  @pixmap.GET
  def _getPixmap(self) -> QPixmap:
    """
    Reads Qt's data member 'QPixmap QDragPrivate::pixmap' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QDragPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QPixmap QDragPrivate::pixmap
    address = self.uglySide.call('ritual_get_12QDragPrivate6pixmap')
    from . import QPixmap
    return QPixmap._cuteInside(address, self)

  @hotspot.GET
  def _getHotspot(self) -> QPoint:
    """
    Reads Qt's data member 'QPoint QDragPrivate::hotspot' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QDragPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QPoint QDragPrivate::hotspot
    address = self.uglySide.call('ritual_get_12QDragPrivate7hotspot')
    from ..QtCore import QPoint
    return QPoint._cuteInside(address, self)

  @executed_action.GET
  def _getExecuted_action(self) -> Qt.DropAction:
    """
    Reads Qt's data member 'Qt::DropAction QDragPrivate::executed_action'.
    """
    #  reads the data member Qt::DropAction QDragPrivate::executed_action
    return Qt.DropAction(self.uglySide.call(
        'ritual_get_12QDragPrivate15executed_action',
    ))

  @supported_actions.GET
  def _getSupported_actions(self) -> Qt.DropActions:
    """
    Reads Qt's data member 'Qt::DropActions QDragPrivate::supported_actions'.
    """
    #  reads the data member Qt::DropActions QDragPrivate::supported_actions
    return Qt.DropActions(self.uglySide.call(
        'ritual_get_12QDragPrivate17supported_actions',
    ))

  @default_action.GET
  def _getDefault_action(self) -> Qt.DropAction:
    """
    Reads Qt's data member 'Qt::DropAction QDragPrivate::default_action'.
    """
    #  reads the data member Qt::DropAction QDragPrivate::default_action
    return Qt.DropAction(self.uglySide.call(
        'ritual_get_12QDragPrivate14default_action',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @source.SET
  def _setSource(self, value: QObject) -> None:
    """
    Writes Qt's data member 'QObject * QDragPrivate::source'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QObject
    if not isinstance(value, (QObject, NoneType)):
      raise TypeException('source', value, QObject, NoneType)
    #  writes the data member QObject * QDragPrivate::source
    self.uglySide.call(
        'ritual_set_12QDragPrivate6source',
        self._addressOf(value, 'QObject'),
    )

  @target.SET
  def _setTarget(self, value: QObject) -> None:
    """
    Writes Qt's data member 'QObject * QDragPrivate::target'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QObject
    if not isinstance(value, (QObject, NoneType)):
      raise TypeException('target', value, QObject, NoneType)
    #  writes the data member QObject * QDragPrivate::target
    self.uglySide.call(
        'ritual_set_12QDragPrivate6target',
        self._addressOf(value, 'QObject'),
    )

  @data.SET
  def _setData(self, value: QMimeData) -> None:
    """
    Writes Qt's data member 'QMimeData * QDragPrivate::data'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QMimeData
    if not isinstance(value, (QMimeData, NoneType)):
      raise TypeException('data', value, QMimeData, NoneType)
    #  writes the data member QMimeData * QDragPrivate::data
    self.uglySide.call(
        'ritual_set_12QDragPrivate4data', self._addressOf(value),
    )

  @pixmap.SET
  def _setPixmap(self, value: QPixmap) -> None:
    """
    Writes Qt's data member 'QPixmap QDragPrivate::pixmap'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QPixmap
    if not isinstance(value, QPixmap):
      raise TypeException('pixmap', value, QPixmap)
    #  writes the data member QPixmap QDragPrivate::pixmap
    self.uglySide.call(
        'ritual_set_12QDragPrivate6pixmap', self._valueOf(value),
    )

  @hotspot.SET
  def _setHotspot(self, value: QPoint) -> None:
    """
    Writes Qt's data member 'QPoint QDragPrivate::hotspot'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPoint
    if not isinstance(value, QPoint):
      raise TypeException('hotspot', value, QPoint)
    #  writes the data member QPoint QDragPrivate::hotspot
    self.uglySide.call(
        'ritual_set_12QDragPrivate7hotspot', self._valueOf(value),
    )

  @executed_action.SET
  def _setExecuted_action(self, value: Qt.DropAction) -> None:
    """
    Writes Qt's data member 'Qt::DropAction QDragPrivate::executed_action'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.DropAction):
      raise TypeException('executed_action', value, Qt.DropAction)
    #  writes the data member Qt::DropAction QDragPrivate::executed_action
    self.uglySide.call(
        'ritual_set_12QDragPrivate15executed_action', value.value,
    )

  @supported_actions.SET
  def _setSupported_actions(self, value: Qt.DropActions) -> None:
    """
    Writes Qt's data member 'Qt::DropActions
    QDragPrivate::supported_actions'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, Qt.DropActions):
      raise TypeException('supported_actions', value, Qt.DropActions)
    #  writes the data member Qt::DropActions QDragPrivate::supported_actions
    self.uglySide.call(
        'ritual_set_12QDragPrivate17supported_actions', value.value,
    )

  @default_action.SET
  def _setDefault_action(self, value: Qt.DropAction) -> None:
    """
    Writes Qt's data member 'Qt::DropAction QDragPrivate::default_action'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.DropAction):
      raise TypeException('default_action', value, Qt.DropAction)
    #  writes the data member Qt::DropAction QDragPrivate::default_action
    self.uglySide.call(
        'ritual_set_12QDragPrivate14default_action', value.value,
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
    Notes what was given, for Qt's 'QDragPrivate::QDragPrivate()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qdragprivate.html#QDragPrivate
    """
    #  QDragPrivate::QDragPrivate()
    self._noteCreation(QDragPrivate, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN12QDragPrivateC1Ev',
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
