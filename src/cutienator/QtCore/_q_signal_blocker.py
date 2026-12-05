"""
QSignalBlocker binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qobject.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QObject
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QObject = WAIT['QObject']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSignalBlocker(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSignalBlocker: a plain Python object standing in
  front of one C++ QSignalBlocker.

  What exists
  -----------

  Every function of Qt's QSignalBlocker that has a ritual and that Python can
  call so far, 3 names in all: 'reblock', 'unblock', 'dismiss'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  QSignalBlocker that Python can read are attributes, 3 in all: 'm_o',
  'm_blocked', 'm_inhibited'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSignalBlocker::QSignalBlocker(QObject &o)': takes in Python what
    'QSignalBlocker::QSignalBlocker(QObject *o)' takes.
  - Qt's 'QSignalBlocker::~QSignalBlocker()': the destructor: Python never
    removes a C++ QSignalBlocker.
  - Qt's 'QSignalBlocker::QSignalBlocker(QSignalBlocker &&other)': takes a
    type Python has no way to hand over yet.
  - Qt's 'QSignalBlocker &QSignalBlocker::operator=(QSignalBlocker &&other)':
    assignment: Python binds a name and has no operator for it.

  What has no ritual
  ------------------

  2 of the 10 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QSignalBlocker is created at the first use, not by
    'QSignalBlocker(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSignalBlocker.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSignalBlocker'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSignalBlocker, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_o = Field()
  m_blocked = Field()
  m_inhibited = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_o.GET
  def _getM_o(self) -> Optional[QObject]:
    """
    Reads Qt's data member 'QObject * QSignalBlocker::m_o'.
    """
    #  reads the data member QObject * QSignalBlocker::m_o
    address = self.uglySide.call('ritual_get_14QSignalBlocker3m_o')
    from . import QObject
    return QObject._cuteAt(address)

  @m_blocked.GET
  def _getM_blocked(self) -> bool:
    """
    Reads Qt's data member 'bool QSignalBlocker::m_blocked'.
    """
    #  reads the data member bool QSignalBlocker::m_blocked
    return self.uglySide.call('ritual_get_14QSignalBlocker9m_blocked')

  @m_inhibited.GET
  def _getM_inhibited(self) -> bool:
    """
    Reads Qt's data member 'bool QSignalBlocker::m_inhibited'.
    """
    #  reads the data member bool QSignalBlocker::m_inhibited
    return self.uglySide.call('ritual_get_14QSignalBlocker11m_inhibited')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_o.SET
  def _setM_o(self, value: QObject) -> None:
    """
    Writes Qt's data member 'QObject * QSignalBlocker::m_o'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QObject
    if not isinstance(value, (QObject, NoneType)):
      raise TypeException('m_o', value, QObject, NoneType)
    #  writes the data member QObject * QSignalBlocker::m_o
    self.uglySide.call(
        'ritual_set_14QSignalBlocker3m_o', self._addressOf(value, 'QObject'),
    )

  @m_blocked.SET
  def _setM_blocked(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSignalBlocker::m_blocked'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_blocked', value, bool)
    #  writes the data member bool QSignalBlocker::m_blocked
    self.uglySide.call('ritual_set_14QSignalBlocker9m_blocked', value)

  @m_inhibited.SET
  def _setM_inhibited(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSignalBlocker::m_inhibited'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_inhibited', value, bool)
    #  writes the data member bool QSignalBlocker::m_inhibited
    self.uglySide.call('ritual_set_14QSignalBlocker11m_inhibited', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QObject)
  @overload(NoneType)
  def __init__(self, o: Optional[QObject]) -> None:
    """
    Notes what was given, for Qt's 'QSignalBlocker::QSignalBlocker(QObject
    *o)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qsignalblocker.html#QSignalBlocker

    Parameters
    ----------

    o : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QSignalBlocker::QSignalBlocker(QObject *o)
    self._noteCreation(QSignalBlocker, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN14QSignalBlockerC1EP7QObject',
        self._addressOf(o, 'QObject'),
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

  def reblock(self) -> None:
    """
    Calls Qt's 'void QSignalBlocker::reblock()'.

    Qt's own words: https://doc.qt.io/qt-6/qsignalblocker.html#reblock
    """
    #  void QSignalBlocker::reblock()
    self.uglySide.call('ritual_ZN14QSignalBlocker7reblockEv')

  def unblock(self) -> None:
    """
    Calls Qt's 'void QSignalBlocker::unblock()'.

    Qt's own words: https://doc.qt.io/qt-6/qsignalblocker.html#unblock
    """
    #  void QSignalBlocker::unblock()
    self.uglySide.call('ritual_ZN14QSignalBlocker7unblockEv')

  def dismiss(self) -> None:
    """
    Calls Qt's 'void QSignalBlocker::dismiss()'.

    Qt's own words: https://doc.qt.io/qt-6/qsignalblocker.html#dismiss
    """
    #  void QSignalBlocker::dismiss()
    self.uglySide.call('ritual_ZN14QSignalBlocker7dismissEv')
