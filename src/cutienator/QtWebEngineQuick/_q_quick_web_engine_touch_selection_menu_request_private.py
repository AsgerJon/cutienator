"""
QQuickWebEngineTouchSelectionMenuRequestPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWebEngineQuick/6.12.0/QtWebEngineQuick/private/qquickwebenginetouchselectionmenurequest_p_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickWebEngineTouchSelectionMenuRequestPrivate to be private: it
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


class QQuickWebEngineTouchSelectionMenuRequestPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuickWebEngineTouchSelectionMenuRequestPrivate: a
  plain Python object standing in front of one C++
  QQuickWebEngineTouchSelectionMenuRequestPrivate.

  C++ hands a QQuickWebEngineTouchSelectionMenuRequestPrivate around as a
  copy, so every C++ QQuickWebEngineTouchSelectionMenuRequestPrivate behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QQuickWebEngineTouchSelectionMenuRequestPrivate yet. It
  can be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QQuickWebEngineTouchSelectionMenuRequestPrivate that Python can read are
  attributes, 4 in all: 'accepted', 'selectionBounds',
  'touchSelectionCommandFlags', 'buttonCount'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQuickWebEngineTouchSelectionMenuRequestPrivate::
    ~QQuickWebEngineTouchSelectionMenuRequestPrivate()': the destructor:
    Python removes its C++ QQuickWebEngineTouchSelectionMenuRequestPrivate by
    it, and has no other use for it.

  What has no ritual
  ------------------

  1 of the 3 functions Qt declares: 1 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ QQuickWebEngineTouchSelectionMenuRequestPrivate is created at the
    first use, not by 'QQuickWebEngineTouchSelectionMenuRequestPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQuickWebEngineTouchSelectionMenuRequestPrivate back
    gives a copy the ritual made for Python, in a new cute
    QQuickWebEngineTouchSelectionMenuRequestPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickWebEngineTouchSelectionMenuRequestPrivate'

  #  Qt's '~QQuickWebEngineTouchSelectionMenuRequestPrivate()'. Naming it
  #  makes this a value class: Python owns every C++
  #  QQuickWebEngineTouchSelectionMenuRequestPrivate behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN47QQuickWebEngineTouchSelectionMenuRequestPrivateD1Ev')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's
  #  QQuickWebEngineTouchSelectionMenuRequestPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  accepted = Field()
  selectionBounds = Field()
  touchSelectionCommandFlags = Field()
  buttonCount = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @accepted.GET
  def _getAccepted(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickWebEngineTouchSelectionMenuRequestPrivate::accepted'.
    """
    #  reads the data member bool
    #      QQuickWebEngineTouchSelectionMenuRequestPrivate::accepted
    return self.uglySide.call(
        'ritual_get_47QQuickWebEngineTouchSelectionMenuRequestPrivate8accep'
        'ted',
    )

  @selectionBounds.GET
  def _getSelectionBounds(self) -> QRect:
    """
    Reads Qt's data member 'QRect
    QQuickWebEngineTouchSelectionMenuRequestPrivate::selectionBounds' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickWebEngineTouchSelectionMenuRequestPrivate.
    It keeps this object alive while it is held.
    """
    #  reads the data member QRect
    #      QQuickWebEngineTouchSelectionMenuRequestPrivate::selectionBounds
    address = self.uglySide.call(
        'ritual_get_47QQuickWebEngineTouchSelectionMenuRequestPrivate15sele'
        'ctionBounds',
    )
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @touchSelectionCommandFlags.GET
  def _getTouchSelectionCommandFlags(self) -> int:
    """
    Reads Qt's data member 'uint
    QQuickWebEngineTouchSelectionMenuRequestPrivate::touchSelectionCommandFlags'.
    """
    #  reads the data member uint
    #      QQuickWebEngineTouchSelectionMenuRequestPrivate::
    #      touchSelectionCommandFlags
    return self.uglySide.call(
        'ritual_get_47QQuickWebEngineTouchSelectionMenuRequestPrivate26touc'
        'hSelectionCommandFlags',
    )

  @buttonCount.GET
  def _getButtonCount(self) -> int:
    """
    Reads Qt's data member 'int
    QQuickWebEngineTouchSelectionMenuRequestPrivate::buttonCount'.
    """
    #  reads the data member int
    #      QQuickWebEngineTouchSelectionMenuRequestPrivate::buttonCount
    return self.uglySide.call(
        'ritual_get_47QQuickWebEngineTouchSelectionMenuRequestPrivate11butt'
        'onCount',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @accepted.SET
  def _setAccepted(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickWebEngineTouchSelectionMenuRequestPrivate::accepted'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('accepted', value, bool)
    #  writes the data member bool
    #      QQuickWebEngineTouchSelectionMenuRequestPrivate::accepted
    self.uglySide.call(
        'ritual_set_47QQuickWebEngineTouchSelectionMenuRequestPrivate8accep'
        'ted',
        value,
    )

  @selectionBounds.SET
  def _setSelectionBounds(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect
    QQuickWebEngineTouchSelectionMenuRequestPrivate::selectionBounds'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('selectionBounds', value, QRect)
    #  writes the data member QRect
    #      QQuickWebEngineTouchSelectionMenuRequestPrivate::selectionBounds
    self.uglySide.call(
        'ritual_set_47QQuickWebEngineTouchSelectionMenuRequestPrivate15sele'
        'ctionBounds',
        self._valueOf(value),
    )

  @touchSelectionCommandFlags.SET
  def _setTouchSelectionCommandFlags(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    QQuickWebEngineTouchSelectionMenuRequestPrivate::touchSelectionCommandFlags'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('touchSelectionCommandFlags', value, int)
    #  writes the data member uint
    #      QQuickWebEngineTouchSelectionMenuRequestPrivate::
    #      touchSelectionCommandFlags
    self.uglySide.call(
        'ritual_set_47QQuickWebEngineTouchSelectionMenuRequestPrivate26touc'
        'hSelectionCommandFlags',
        value,
    )

  @buttonCount.SET
  def _setButtonCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QQuickWebEngineTouchSelectionMenuRequestPrivate::buttonCount'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('buttonCount', value, int)
    #  writes the data member int
    #      QQuickWebEngineTouchSelectionMenuRequestPrivate::buttonCount
    self.uglySide.call(
        'ritual_set_47QQuickWebEngineTouchSelectionMenuRequestPrivate11butt'
        'onCount',
        value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQuickWebEngineTouchSelectionMenuRequestPrivate:
    """
    Gives a new QQuickWebEngineTouchSelectionMenuRequestPrivate made by Qt's
    copy constructor: a C++ QQuickWebEngineTouchSelectionMenuRequestPrivate
    of its own, which Python owns, holding what this one holds.
    """
    return QQuickWebEngineTouchSelectionMenuRequestPrivate(self)

  def __deepcopy__(self, memo: dict) -> QQuickWebEngineTouchSelectionMenuRequestPrivate:
    """As '__copy__': C++ copies a QQuickWebEngineTouchSelectionMenuRequestPrivate whole."""
    return QQuickWebEngineTouchSelectionMenuRequestPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(
      self,
      other: QQuickWebEngineTouchSelectionMenuRequestPrivate,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQuickWebEngineTouchSelectionMenuRequestPrivate::
    QQuickWebEngineTouchSelectionMenuRequestPrivate(const
    QQuickWebEngineTouchSelectionMenuRequestPrivate &other)', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickwebenginetouchselectionmenurequestprivate.html

    Parameters
    ----------

    other : QQuickWebEngineTouchSelectionMenuRequestPrivate
      Passed on as a value: Qt reads the C++
      QQuickWebEngineTouchSelectionMenuRequestPrivate, which stays Python's
      own.
    """
    #  QQuickWebEngineTouchSelectionMenuRequestPrivate::
    #      QQuickWebEngineTouchSelectionMenuRequestPrivate(const
    #      QQuickWebEngineTouchSelectionMenuRequestPrivate &other)
    self._noteCreation(
        QQuickWebEngineTouchSelectionMenuRequestPrivate,
        lambda: Rituals.callFrom(
            'QtWebEngineQuick',
            'ritual_ZN47QQuickWebEngineTouchSelectionMenuRequestPrivateC1ER'
            'KS_',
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
