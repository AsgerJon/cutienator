"""
QtTaskTree::QTimeoutTaskAdapter binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtTaskTree/qtasktree.h, Qt 6.12.0. Changes made here are lost,
#  save '__call__', written by hand on 2026-12-23 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from .. import QtTaskTree


class QTimeoutTaskAdapter(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtTaskTree::QTimeoutTaskAdapter: a plain Python
  object standing in front of one C++ QtTaskTree::QTimeoutTaskAdapter.

  Nothing of Qt takes a QtTaskTree::QTimeoutTaskAdapter over once a program
  made it, so the C++ QtTaskTree::QTimeoutTaskAdapter behind a cute one a
  program made is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes, and its destructor runs
  then, as it does in C++ at the end of a block. One handed to Qt by its
  address is Python's no more, and is never removed by Python.

  What exists
  -----------

  Every function of Qt's QtTaskTree::QTimeoutTaskAdapter that has a ritual
  and that Python can call so far, 1 name in all: '__call__'. It can be made
  from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtTaskTree::QTimeoutTaskAdapter::~QTimeoutTaskAdapter()': the
    destructor: Python removes its C++ QtTaskTree::QTimeoutTaskAdapter by it,
    and has no other use for it.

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
  - Python removes the C++ QtTaskTree::QTimeoutTaskAdapter a program made
    when its cute object goes, unless Qt was handed its address. One Qt made
    and handed out is Qt's, and stays.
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

  #  Qt's '~QtTaskTree::QTimeoutTaskAdapter()'. C++ cannot copy the class,
  #  and nothing of Qt takes one over, so Python owns the C++
  #  QtTaskTree::QTimeoutTaskAdapter behind a cute one a program made, and
  #  removes it by this ritual when the cute object goes.
  __delete_ritual__ = 'ritual_ZN10QtTaskTree19QTimeoutTaskAdapterD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
  def __call__(
      self,
      task: int,
      iface: QtTaskTree.QTaskInterface,
  ) -> None:
    """
    Calls Qt's 'void
    QtTaskTree::QTimeoutTaskAdapter::operator()(std::chrono::milliseconds
    *task, QTaskInterface *iface)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-qtimeouttaskadapter.html#operator()

    Parameters
    ----------

    task : int
      The address of a 'std::chrono::milliseconds', which no cute class
      stands for, as a number: an int, passed on as it is.

    iface : QtTaskTree.QTaskInterface
      Passed on as the address of its C++ object.

    Raises
    ------

    ValueError
      'task' is no address, as 0: Qt reads the time there at once.
    """
    #  void QtTaskTree::QTimeoutTaskAdapter::operator()(std::chrono::
    #      milliseconds *task, QTaskInterface *iface)
    self.uglySide.call(
        'ritual_ZN10QtTaskTree19QTimeoutTaskAdapterclEPNSt6chrono8durationI'
        'lSt5ratioILl1ELl1000EEEEPNS_14QTaskInterfaceE',
        self._anAddress(task, True), self._addressOf(iface),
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
