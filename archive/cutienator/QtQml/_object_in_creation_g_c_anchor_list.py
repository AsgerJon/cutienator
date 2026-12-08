"""
ObjectInCreationGCAnchorList binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlobjectcreator_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means ObjectInCreationGCAnchorList to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QV4

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QObject
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QObject = WAIT['QObject']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class ObjectInCreationGCAnchorList(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's ObjectInCreationGCAnchorList: a plain Python object
  standing in front of one C++ ObjectInCreationGCAnchorList.

  C++ hands a ObjectInCreationGCAnchorList around as a copy, so every C++
  ObjectInCreationGCAnchorList behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's ObjectInCreationGCAnchorList that has a ritual and
  that Python can call so far, 2 names in all: 'trackObject', 'canTrack'. It
  can be made from Python, in 3 ways; see '__init__'. The data members of
  Qt's ObjectInCreationGCAnchorList that Python can read are attributes, 1 in
  all: 'allocationScope'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'ObjectInCreationGCAnchorList::~ObjectInCreationGCAnchorList()': the
    destructor: Python removes its C++ ObjectInCreationGCAnchorList by it,
    and has no other use for it.

  What to expect
  --------------

  - The C++ ObjectInCreationGCAnchorList is created at the first use, not by
    'ObjectInCreationGCAnchorList(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a ObjectInCreationGCAnchorList back gives a copy the
    ritual made for Python, in a new cute ObjectInCreationGCAnchorList.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'ObjectInCreationGCAnchorList'

  #  What C++ makes a ObjectInCreationGCAnchorList of, unasked, where a
  #  ObjectInCreationGCAnchorList is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a ObjectInCreationGCAnchorList is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QV4.Scope',)

  #  Qt's '~ObjectInCreationGCAnchorList()'. Naming it makes this a value
  #  class: Python owns every C++ ObjectInCreationGCAnchorList behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN28ObjectInCreationGCAnchorListD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's ObjectInCreationGCAnchorList, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  allocationScope = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @allocationScope.GET
  def _getAllocationScope(self) -> Optional[QV4.Scope]:
    """
    Reads Qt's data member 'const QV4::Scope *
    ObjectInCreationGCAnchorList::allocationScope'.
    """
    #  reads the data member const QV4::Scope *
    #      ObjectInCreationGCAnchorList::allocationScope
    address = self.uglySide.call(
        'ritual_get_28ObjectInCreationGCAnchorList15allocationScope',
    )
    return QV4.Scope._cuteAt(address)

  def canTrack(self) -> bool:
    """
    Calls Qt's 'bool ObjectInCreationGCAnchorList::canTrack() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/objectincreationgcanchorlist.html#canTrack
    """
    #  bool ObjectInCreationGCAnchorList::canTrack() const
    return self.uglySide.call(
        'ritual_ZNK28ObjectInCreationGCAnchorList8canTrackEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @allocationScope.SET
  def _setAllocationScope(self, value: QV4.Scope) -> None:
    """
    Writes Qt's data member 'const QV4::Scope *
    ObjectInCreationGCAnchorList::allocationScope'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.Scope, NoneType)):
      raise TypeException('allocationScope', value, QV4.Scope, NoneType)
    #  writes the data member const QV4::Scope *
    #      ObjectInCreationGCAnchorList::allocationScope
    self.uglySide.call(
        'ritual_set_28ObjectInCreationGCAnchorList15allocationScope',
        self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> ObjectInCreationGCAnchorList:
    """
    Gives a new ObjectInCreationGCAnchorList made by Qt's copy constructor: a
    C++ ObjectInCreationGCAnchorList of its own, which Python owns, holding
    what this one holds.
    """
    return ObjectInCreationGCAnchorList(self)

  def __deepcopy__(self, memo: dict) -> ObjectInCreationGCAnchorList:
    """As '__copy__': C++ copies a ObjectInCreationGCAnchorList whole."""
    return ObjectInCreationGCAnchorList(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'ObjectInCreationGCAnchorList::ObjectInCreationGCAnchorList()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/objectincreationgcanchorlist.html
    """
    #  ObjectInCreationGCAnchorList::ObjectInCreationGCAnchorList()
    self._noteCreation(
        ObjectInCreationGCAnchorList, lambda: Rituals.callFrom(
            'QtQml', 'ritual_ZN28ObjectInCreationGCAnchorListC1Ev',
        ))

  @overload(WAIT['QV4.Scope'])
  def __init__(self, scope: QV4.Scope) -> None:
    """
    Notes what was given, for Qt's
    'ObjectInCreationGCAnchorList::ObjectInCreationGCAnchorList(const
    QV4::Scope &scope)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/objectincreationgcanchorlist.html

    Parameters
    ----------

    scope : QV4.Scope
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  ObjectInCreationGCAnchorList::ObjectInCreationGCAnchorList(const
    #      QV4::Scope &scope)
    self._noteCreation(
        ObjectInCreationGCAnchorList, lambda: Rituals.callFrom(
            'QtQml',
            'ritual_ZN28ObjectInCreationGCAnchorListC1ERKN3QV45ScopeE',
            self._addressOf(scope),
        ))

  @overload(THIS)
  def __init__(self, other: ObjectInCreationGCAnchorList) -> None:
    """
    Notes what was given, for Qt's
    'ObjectInCreationGCAnchorList::ObjectInCreationGCAnchorList(const
    ObjectInCreationGCAnchorList &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/objectincreationgcanchorlist.html

    Parameters
    ----------

    other : ObjectInCreationGCAnchorList
      Passed on as a value: Qt reads the C++ ObjectInCreationGCAnchorList,
      which stays Python's own.
    """
    #  ObjectInCreationGCAnchorList::ObjectInCreationGCAnchorList(const
    #      ObjectInCreationGCAnchorList &other)
    self._noteCreation(
        ObjectInCreationGCAnchorList, lambda: Rituals.callFrom(
            'QtQml', 'ritual_ZN28ObjectInCreationGCAnchorListC1ERKS_',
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

  @overload(WAIT['QV4.ExecutionEngine'], QObject)
  @overload(WAIT['QV4.ExecutionEngine'], NoneType)
  @overload(NoneType, QObject)
  @overload(NoneType, NoneType)
  def trackObject(
      self,
      engine: Optional[QV4.ExecutionEngine],
      instance: Optional[QObject],
  ) -> None:
    """
    Calls Qt's 'void
    ObjectInCreationGCAnchorList::trackObject(QV4::ExecutionEngine *engine,
    QObject *instance)'.

    Qt's own words:
    https://doc.qt.io/qt-6/objectincreationgcanchorlist.html#trackObject

    Parameters
    ----------

    engine : Optional[QV4.ExecutionEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    instance : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void ObjectInCreationGCAnchorList::trackObject(QV4::ExecutionEngine
    #      *engine, QObject *instance)
    self.uglySide.call(
        'ritual_ZN28ObjectInCreationGCAnchorList11trackObjectEPN3QV415Execu'
        'tionEngineEP7QObject',
        self._addressOf(engine), self._addressOf(instance, 'QObject'),
    )
