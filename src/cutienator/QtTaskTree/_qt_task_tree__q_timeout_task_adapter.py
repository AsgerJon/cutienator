"""
QtTaskTree::QTimeoutTaskAdapter binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtTaskTree/qtasktree.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QtTaskTree

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QTimeoutTaskAdapter(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtTaskTree::QTimeoutTaskAdapter: a plain Python
  object standing in front of one C++ QtTaskTree::QTimeoutTaskAdapter.

  What exists
  -----------

  Every function of Qt's QtTaskTree::QTimeoutTaskAdapter that has a ritual
  and that Python can call so far, 1 name in all: '__call__'. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  QtTaskTree::QTimeoutTaskAdapter that Python can read are attributes, 1 in
  all: 'm_timerId'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtTaskTree::QTimeoutTaskAdapter::~QTimeoutTaskAdapter()': the
    destructor: Python never removes a C++ QtTaskTree::QTimeoutTaskAdapter.
  - Qt's 'writes the data member std::optional<size_t>
    QtTaskTree::QTimeoutTaskAdapter::m_timerId': a data member of a type
    Python has no way to hand over yet.

  What has no ritual
  ------------------

  4 of the 7 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ QtTaskTree::QTimeoutTaskAdapter is created at the first use, not
    by 'QtTaskTree::QTimeoutTaskAdapter(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QtTaskTree::QTimeoutTaskAdapter.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtTaskTree::QTimeoutTaskAdapter'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QtTaskTree::QTimeoutTaskAdapter, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_timerId = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_timerId.GET
  def _getM_timerId(self) -> Optional[int]:
    """
    Reads Qt's data member 'std::optional<size_t>
    QtTaskTree::QTimeoutTaskAdapter::m_timerId'.
    """
    #  reads the data member std::optional<size_t>
    #      QtTaskTree::QTimeoutTaskAdapter::m_timerId
    address = self.uglySide.call(
        'ritual_get_10QtTaskTree19QTimeoutTaskAdapter9m_timerId',
    )
    if address is None:
      return None
    found = ctypes.c_ulonglong.from_address(address).value
    return found

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int, WAIT['QtTaskTree.QTaskInterface'])
  @overload(int, NoneType)
  @overload(NoneType, WAIT['QtTaskTree.QTaskInterface'])
  @overload(NoneType, NoneType)
  def __call__(
      self,
      task: Optional[int],
      iface: Optional[QtTaskTree.QTaskInterface],
  ) -> None:
    """
    Calls Qt's 'void
    QtTaskTree::QTimeoutTaskAdapter::operator()(std::chrono::milliseconds
    *task, QTaskInterface *iface)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-qtimeouttaskadapter.html#operator()

    Parameters
    ----------

    task : Optional[int]
      The address of a 'std::chrono::milliseconds', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.

    iface : Optional[QtTaskTree.QTaskInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QtTaskTree::QTimeoutTaskAdapter::operator()(std::chrono::
    #      milliseconds *task, QTaskInterface *iface)
    self.uglySide.call(
        'ritual_ZN10QtTaskTree19QTimeoutTaskAdapterclEPNSt6chrono8durationI'
        'lSt5ratioILl1ELl1000EEEEPNS_14QTaskInterfaceE',
        task, self._addressOf(iface),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QtTaskTree::QTimeoutTaskAdapter::QTimeoutTaskAdapter()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-qtimeouttaskadapter.html
    """
    #  QtTaskTree::QTimeoutTaskAdapter::QTimeoutTaskAdapter()
    self._noteCreation(QTimeoutTaskAdapter, lambda: Rituals.callFrom(
        'QtTaskTree', 'ritual_ZN10QtTaskTree19QTimeoutTaskAdapterC1Ev',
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
