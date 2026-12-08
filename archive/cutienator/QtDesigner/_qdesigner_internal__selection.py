"""
qdesigner_internal::Selection binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/qdesigner_objectinspector_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means qdesigner_internal::Selection to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QObject


class Selection(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's qdesigner_internal::Selection: a plain Python object
  standing in front of one C++ qdesigner_internal::Selection.

  C++ hands a qdesigner_internal::Selection around as a copy, so every C++
  qdesigner_internal::Selection behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's qdesigner_internal::Selection that has a ritual and
  that Python can call so far, 3 names in all: 'empty', 'clear', 'selection'.
  It can be made from Python, in 2 ways; see '__init__'. The data members of
  Qt's qdesigner_internal::Selection that Python can read are attributes, 3
  in all: 'managed', 'unmanaged', 'objects'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'qdesigner_internal::Selection::~Selection()': the destructor:
    Python removes its C++ qdesigner_internal::Selection by it, and has no
    other use for it.

  What to expect
  --------------

  - The C++ qdesigner_internal::Selection is created at the first use, not by
    'qdesigner_internal::Selection(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a qdesigner_internal::Selection back gives a copy the
    ritual made for Python, in a new cute qdesigner_internal::Selection.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'qdesigner_internal::Selection'

  #  Qt's '~qdesigner_internal::Selection()'. Naming it makes this a value
  #  class: Python owns every C++ qdesigner_internal::Selection behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN18qdesigner_internal9SelectionD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's qdesigner_internal::Selection, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  managed = Field()
  unmanaged = Field()
  objects = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @managed.GET
  def _getManaged(self) -> QList[QWidget]:
    """
    Reads Qt's data member 'QWidgetList
    qdesigner_internal::Selection::managed' in place: what it gives stands
    for the member itself, and a change made through it changes this
    qdesigner_internal::Selection. It keeps this object alive while it is
    held.
    """
    #  reads the data member QWidgetList
    #      qdesigner_internal::Selection::managed
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal9Selection7managed',
    )
    from ..QtWidgets import QWidget
    return QList[QWidget]._cuteInside(address, self)

  @unmanaged.GET
  def _getUnmanaged(self) -> QList[QWidget]:
    """
    Reads Qt's data member 'QWidgetList
    qdesigner_internal::Selection::unmanaged' in place: what it gives stands
    for the member itself, and a change made through it changes this
    qdesigner_internal::Selection. It keeps this object alive while it is
    held.
    """
    #  reads the data member QWidgetList
    #      qdesigner_internal::Selection::unmanaged
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal9Selection9unmanaged',
    )
    from ..QtWidgets import QWidget
    return QList[QWidget]._cuteInside(address, self)

  @objects.GET
  def _getObjects(self) -> QList[QObject]:
    """
    Reads Qt's data member 'QObjectList
    qdesigner_internal::Selection::objects' in place: what it gives stands
    for the member itself, and a change made through it changes this
    qdesigner_internal::Selection. It keeps this object alive while it is
    held.
    """
    #  reads the data member QObjectList
    #      qdesigner_internal::Selection::objects
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal9Selection7objects',
    )
    from ..QtCore import QObject
    return QList[QObject]._cuteInside(address, self)

  def empty(self) -> bool:
    """
    Calls Qt's 'bool qdesigner_internal::Selection::empty() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-selection.html#empty
    """
    #  bool qdesigner_internal::Selection::empty() const
    return self.uglySide.call(
        'ritual_ZNK18qdesigner_internal9Selection5emptyEv',
    )

  def selection(self) -> QList[QObject]:
    """
    Calls Qt's 'QObjectList qdesigner_internal::Selection::selection()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-selection.html#selection

    Returns
    -------

    QList[QObject]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QObjectList qdesigner_internal::Selection::selection() const
    address = self.uglySide.call(
        'ritual_ZNK18qdesigner_internal9Selection9selectionEv',
    )
    from ..QtCore import QObject
    return QList[QObject]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @managed.SET
  def _setManaged(self, value: QList[QWidget]) -> None:
    """
    Writes Qt's data member 'QWidgetList
    qdesigner_internal::Selection::managed'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtWidgets import QWidget
    if isinstance(value, (list, tuple)):
      value = QList[QWidget](value)
    if not isinstance(value, QList[QWidget]):
      raise TypeException('managed', value, QList[QWidget])
    #  writes the data member QWidgetList
    #      qdesigner_internal::Selection::managed
    self.uglySide.call(
        'ritual_set_18qdesigner_internal9Selection7managed',
        self._valueOf(value),
    )

  @unmanaged.SET
  def _setUnmanaged(self, value: QList[QWidget]) -> None:
    """
    Writes Qt's data member 'QWidgetList
    qdesigner_internal::Selection::unmanaged'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtWidgets import QWidget
    if isinstance(value, (list, tuple)):
      value = QList[QWidget](value)
    if not isinstance(value, QList[QWidget]):
      raise TypeException('unmanaged', value, QList[QWidget])
    #  writes the data member QWidgetList
    #      qdesigner_internal::Selection::unmanaged
    self.uglySide.call(
        'ritual_set_18qdesigner_internal9Selection9unmanaged',
        self._valueOf(value),
    )

  @objects.SET
  def _setObjects(self, value: QList[QObject]) -> None:
    """
    Writes Qt's data member 'QObjectList
    qdesigner_internal::Selection::objects'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QObject
    if isinstance(value, (list, tuple)):
      value = QList[QObject](value)
    if not isinstance(value, QList[QObject]):
      raise TypeException('objects', value, QList[QObject])
    #  writes the data member QObjectList
    #      qdesigner_internal::Selection::objects
    self.uglySide.call(
        'ritual_set_18qdesigner_internal9Selection7objects',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> Selection:
    """
    Gives a new qdesigner_internal::Selection made by Qt's copy constructor:
    a C++ qdesigner_internal::Selection of its own, which Python owns,
    holding what this one holds.
    """
    return Selection(self)

  def __deepcopy__(self, memo: dict) -> Selection:
    """As '__copy__': C++ copies a qdesigner_internal::Selection whole."""
    return Selection(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'qdesigner_internal::Selection::Selection()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-selection.html#Selection
    """
    #  qdesigner_internal::Selection::Selection()
    self._noteCreation(Selection, lambda: Rituals.callFrom(
        'QtDesigner', 'ritual_ZN18qdesigner_internal9SelectionC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: Selection) -> None:
    """
    Notes what was given, for Qt's
    'qdesigner_internal::Selection::Selection(const
    qdesigner_internal::Selection &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-selection.html#Selection

    Parameters
    ----------

    other : Selection
      Passed on as a value: Qt reads the C++ qdesigner_internal::Selection,
      which stays Python's own.
    """
    #  qdesigner_internal::Selection::Selection(const
    #      qdesigner_internal::Selection &other)
    self._noteCreation(Selection, lambda: Rituals.callFrom(
        'QtDesigner', 'ritual_ZN18qdesigner_internal9SelectionC1ERKS0_',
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

  def clear(self) -> None:
    """
    Calls Qt's 'void qdesigner_internal::Selection::clear()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-selection.html#clear
    """
    #  void qdesigner_internal::Selection::clear()
    self.uglySide.call('ritual_ZN18qdesigner_internal9Selection5clearEv')
