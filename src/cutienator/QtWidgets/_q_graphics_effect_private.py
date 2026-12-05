"""
QGraphicsEffectPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qgraphicseffect_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QGraphicsEffectPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QObjectPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QGraphicsEffect, QGraphicsEffectSource
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QGraphicsEffectSource = WAIT['QGraphicsEffectSource']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QGraphicsEffectPrivate(QObjectPrivate):
  """
  The cute side of Qt's QGraphicsEffectPrivate: a plain Python object
  standing in front of one C++ QGraphicsEffectPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QGraphicsEffectPrivate is
  built on Qt's QObjectPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QGraphicsEffectPrivate that has a ritual and that
  Python can call so far, 2 names in all: 'q_func',
  'setGraphicsEffectSource'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QGraphicsEffectPrivate that Python can
  read are attributes, 4 in all: 'source', 'boundingRect', 'isEnabled',
  'padding'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QGraphicsEffect *QGraphicsEffectPrivate::q_func() const':
    takes in Python what 'QGraphicsEffect *QGraphicsEffectPrivate::q_func()'
    takes.
  - Qt's 'QGraphicsEffectPrivate::~QGraphicsEffectPrivate()': the destructor:
    Python never removes a C++ QGraphicsEffectPrivate.

  What to expect
  --------------

  - The C++ QGraphicsEffectPrivate is created at the first use, not by
    'QGraphicsEffectPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QGraphicsEffectPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGraphicsEffectPrivate'

  #  A C++ QGraphicsEffectPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QGraphicsEffectPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGraphicsEffectPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  source = Field()
  boundingRect = Field()
  isEnabled = Field()
  padding = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @source.GET
  def _getSource(self) -> Optional[QGraphicsEffectSource]:
    """
    Reads Qt's data member 'QGraphicsEffectSource *
    QGraphicsEffectPrivate::source'.
    """
    #  reads the data member QGraphicsEffectSource *
    #      QGraphicsEffectPrivate::source
    address = self.uglySide.call(
        'ritual_get_22QGraphicsEffectPrivate6source',
    )
    from . import QGraphicsEffectSource
    return QGraphicsEffectSource._cuteAt(address)

  @boundingRect.GET
  def _getBoundingRect(self) -> QRectF:
    """
    Reads Qt's data member 'QRectF QGraphicsEffectPrivate::boundingRect' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QGraphicsEffectPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QRectF QGraphicsEffectPrivate::boundingRect
    address = self.uglySide.call(
        'ritual_get_22QGraphicsEffectPrivate12boundingRect',
    )
    from ..QtCore import QRectF
    return QRectF._cuteInside(address, self)

  @isEnabled.GET
  def _getIsEnabled(self) -> int:
    """
    Reads Qt's data member 'quint32 QGraphicsEffectPrivate::isEnabled'.
    """
    #  reads the data member quint32 QGraphicsEffectPrivate::isEnabled
    return self.uglySide.call(
        'ritual_get_22QGraphicsEffectPrivate9isEnabled',
    )

  @padding.GET
  def _getPadding(self) -> int:
    """
    Reads Qt's data member 'quint32 QGraphicsEffectPrivate::padding'.
    """
    #  reads the data member quint32 QGraphicsEffectPrivate::padding
    return self.uglySide.call('ritual_get_22QGraphicsEffectPrivate7padding')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @source.SET
  def _setSource(self, value: QGraphicsEffectSource) -> None:
    """
    Writes Qt's data member 'QGraphicsEffectSource *
    QGraphicsEffectPrivate::source'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QGraphicsEffectSource
    if not isinstance(value, (QGraphicsEffectSource, NoneType)):
      raise TypeException('source', value, QGraphicsEffectSource, NoneType)
    #  writes the data member QGraphicsEffectSource *
    #      QGraphicsEffectPrivate::source
    self.uglySide.call(
        'ritual_set_22QGraphicsEffectPrivate6source', self._addressOf(value),
    )

  @boundingRect.SET
  def _setBoundingRect(self, value: QRectF) -> None:
    """
    Writes Qt's data member 'QRectF QGraphicsEffectPrivate::boundingRect'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRectF
    if not isinstance(value, QRectF):
      raise TypeException('boundingRect', value, QRectF)
    #  writes the data member QRectF QGraphicsEffectPrivate::boundingRect
    self.uglySide.call(
        'ritual_set_22QGraphicsEffectPrivate12boundingRect',
        self._valueOf(value),
    )

  @isEnabled.SET
  def _setIsEnabled(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QGraphicsEffectPrivate::isEnabled'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('isEnabled', value, int)
    #  writes the data member quint32 QGraphicsEffectPrivate::isEnabled
    self.uglySide.call(
        'ritual_set_22QGraphicsEffectPrivate9isEnabled', value,
    )

  @padding.SET
  def _setPadding(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QGraphicsEffectPrivate::padding'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('padding', value, int)
    #  writes the data member quint32 QGraphicsEffectPrivate::padding
    self.uglySide.call('ritual_set_22QGraphicsEffectPrivate7padding', value)

  @overload(QGraphicsEffectSource)
  @overload(NoneType)
  def setGraphicsEffectSource(
      self,
      newSource: Optional[QGraphicsEffectSource],
  ) -> None:
    """
    Calls Qt's 'void
    QGraphicsEffectPrivate::setGraphicsEffectSource(QGraphicsEffectSource
    *newSource)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicseffectprivate.html

    Parameters
    ----------

    newSource : Optional[QGraphicsEffectSource]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGraphicsEffectPrivate::setGraphicsEffectSource(
    #      QGraphicsEffectSource *newSource)
    self.uglySide.call(
        'ritual_ZN22QGraphicsEffectPrivate23setGraphicsEffectSourceEP21QGra'
        'phicsEffectSource',
        self._addressOf(newSource),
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
    'QGraphicsEffectPrivate::QGraphicsEffectPrivate()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicseffectprivate.html#QGraphicsEffectPrivate
    """
    #  QGraphicsEffectPrivate::QGraphicsEffectPrivate()
    self._noteCreation(QGraphicsEffectPrivate, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN22QGraphicsEffectPrivateC1Ev',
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

  def q_func(self) -> Optional[QGraphicsEffect]:
    """
    Calls Qt's 'QGraphicsEffect *QGraphicsEffectPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicseffectprivate.html#q_func

    Returns
    -------

    Optional[QGraphicsEffect]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGraphicsEffect *QGraphicsEffectPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN22QGraphicsEffectPrivate6q_funcEv',
    )
    from . import QGraphicsEffect
    return QGraphicsEffect._cuteAt(address)
