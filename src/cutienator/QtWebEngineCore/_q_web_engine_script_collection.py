"""
QWebEngineScriptCollection binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWebEngineCore/qwebenginescriptcollection.h, Qt 6.12.0. Changes made here
#  are lost, save '__ugly_class__', written by hand on 2026-12-24, and kept
#  by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import SoughtUgly
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from . import QWebEngineScript
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QWebEngineScript = WAIT['QWebEngineScript']


class QWebEngineScriptCollection(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QWebEngineScriptCollection: a plain Python object
  standing in front of one C++ QWebEngineScriptCollection.

  Nothing of Qt takes a QWebEngineScriptCollection over once a program made
  it, so the C++ QWebEngineScriptCollection behind a cute one a program made
  is Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes, and its destructor runs then, as it does in C++
  at the end of a block. One handed to Qt by its address is Python's no more,
  and is never removed by Python.

  What exists
  -----------

  Every function of Qt's QWebEngineScriptCollection that has a ritual and
  that Python can call so far, 8 names in all: 'isEmpty', 'count',
  'contains', 'find', 'insert', 'remove', 'clear', 'toList'. None can be made
  from Python: one comes out of a function of another class that gives one
  back.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QWebEngineScriptCollection::~QWebEngineScriptCollection()': the
    destructor: Python removes its C++ QWebEngineScriptCollection by it, and
    has no other use for it.

  What has no ritual
  ------------------

  3 of the 13 functions Qt declares: 2 forbidden; 1 not a gap.

  What to expect
  --------------

  - The C++ QWebEngineScriptCollection is created at the first use, not by
    'QWebEngineScriptCollection(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python removes the C++ QWebEngineScriptCollection a program made when its
    cute object goes, unless Qt was handed its address. One Qt made and
    handed out is Qt's, and stays.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWebEngineScriptCollection'
  #  It goes with its page or its profile, and nobody is told: it is looked
  #  for before each use (2026-12-24, the ledger's P269).
  __ugly_class__ = SoughtUgly

  #  Qt's '~QWebEngineScriptCollection()'. C++ cannot copy the class, and
  #  nothing of Qt takes one over, so Python owns the C++
  #  QWebEngineScriptCollection behind a cute one a program made, and removes
  #  it by this ritual when the cute object goes.
  __delete_ritual__ = 'ritual_ZN26QWebEngineScriptCollectionD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def isEmpty(self) -> bool:
    """
    Calls Qt's 'bool QWebEngineScriptCollection::isEmpty() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginescriptcollection.html#isEmpty
    """
    #  bool QWebEngineScriptCollection::isEmpty() const
    return self.uglySide.call(
        'ritual_ZNK26QWebEngineScriptCollection7isEmptyEv',
    )

  def count(self) -> int:
    """
    Calls Qt's 'int QWebEngineScriptCollection::count() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginescriptcollection.html#count
    """
    #  int QWebEngineScriptCollection::count() const
    return self.uglySide.call(
        'ritual_ZNK26QWebEngineScriptCollection5countEv',
    )

  @overload(QWebEngineScript)
  def contains(self, value: QWebEngineScript) -> bool:
    """
    Calls Qt's 'bool QWebEngineScriptCollection::contains(const
    QWebEngineScript &value) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginescriptcollection.html#contains

    Parameters
    ----------

    value : QWebEngineScript
      Passed on as a value: Qt reads the C++ QWebEngineScript, which stays
      Python's own.
    """
    #  bool QWebEngineScriptCollection::contains(const QWebEngineScript
    #      &value) const
    return self.uglySide.call(
        'ritual_ZNK26QWebEngineScriptCollection8containsERK16QWebEngineScri'
        'pt',
        self._valueOf(value),
    )

  @overload(str)
  def find(self, name: str) -> QList[QWebEngineScript]:
    """
    Calls Qt's 'QList<QWebEngineScript>
    QWebEngineScriptCollection::find(const QString &name) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginescriptcollection.html#find

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QList[QWebEngineScript]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QWebEngineScript> QWebEngineScriptCollection::find(const QString
    #      &name) const
    address = self.uglySide.call(
        'ritual_ZNK26QWebEngineScriptCollection4findERK7QString', name,
    )
    from . import QWebEngineScript
    return QList[QWebEngineScript]._cuteOwning(address)

  def toList(self) -> QList[QWebEngineScript]:
    """
    Calls Qt's 'QList<QWebEngineScript> QWebEngineScriptCollection::toList()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginescriptcollection.html#toList

    Returns
    -------

    QList[QWebEngineScript]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QWebEngineScript> QWebEngineScriptCollection::toList() const
    address = self.uglySide.call(
        'ritual_ZNK26QWebEngineScriptCollection6toListEv',
    )
    from . import QWebEngineScript
    return QList[QWebEngineScript]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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

  @overload(QWebEngineScript)
  def insert(self, a0: QWebEngineScript) -> None:
    """
    Calls Qt's 'void QWebEngineScriptCollection::insert(const
    QWebEngineScript &a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginescriptcollection.html#insert

    Parameters
    ----------

    a0 : QWebEngineScript
      Passed on as a value: Qt reads the C++ QWebEngineScript, which stays
      Python's own.
    """
    #  void QWebEngineScriptCollection::insert(const QWebEngineScript &a0)
    self.uglySide.call(
        'ritual_ZN26QWebEngineScriptCollection6insertERK16QWebEngineScript',
        self._valueOf(a0),
    )

  @overload(QList[QWebEngineScript])
  def insert(self, list: QList[QWebEngineScript]) -> None:
    """
    Calls Qt's 'void QWebEngineScriptCollection::insert(const
    QList<QWebEngineScript> &list)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginescriptcollection.html#insert

    Parameters
    ----------

    list : QList[QWebEngineScript]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QWebEngineScriptCollection::insert(const QList<QWebEngineScript>
    #      &list)
    self.uglySide.call(
        'ritual_ZN26QWebEngineScriptCollection6insertERK5QListI16QWebEngine'
        'ScriptE',
        self._valueOf(list),
    )

  @overload(QWebEngineScript)
  def remove(self, script: QWebEngineScript) -> bool:
    """
    Calls Qt's 'bool QWebEngineScriptCollection::remove(const
    QWebEngineScript &a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginescriptcollection.html#remove

    Parameters
    ----------

    script : QWebEngineScript
      Passed on as a value: Qt reads the C++ QWebEngineScript, which stays
      Python's own.
    """
    #  bool QWebEngineScriptCollection::remove(const QWebEngineScript &a0)
    return self.uglySide.call(
        'ritual_ZN26QWebEngineScriptCollection6removeERK16QWebEngineScript',
        self._valueOf(script),
    )

  def clear(self) -> None:
    """
    Calls Qt's 'void QWebEngineScriptCollection::clear()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginescriptcollection.html#clear
    """
    #  void QWebEngineScriptCollection::clear()
    self.uglySide.call('ritual_ZN26QWebEngineScriptCollection5clearEv')
