"""
QQmlObjectCreatorSharedState binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlobjectcreator_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QQmlObjectCreatorSharedState to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlObjectCreatorSharedState(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlObjectCreatorSharedState: a plain Python object
  standing in front of one C++ QQmlObjectCreatorSharedState.

  What exists
  -----------

  No function of Qt's QQmlObjectCreatorSharedState yet. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QQmlObjectCreatorSharedState that Python can read are attributes, 8 in all:
  'allJavaScriptObjects', 'componentAttached', 'finalizeHooks', 'profiler',
  'recursionNode', 'requiredProperties', 'allQPropertyBindings',
  'hadTopLevelRequiredProperties'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QQmlObjectCreatorSharedState is created at the first use, not by
    'QQmlObjectCreatorSharedState(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlObjectCreatorSharedState.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlObjectCreatorSharedState'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlObjectCreatorSharedState, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  allJavaScriptObjects = Field()
  componentAttached = Field()
  finalizeHooks = Field()
  profiler = Field()
  recursionNode = Field()
  requiredProperties = Field()
  allQPropertyBindings = Field()
  hadTopLevelRequiredProperties = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @allJavaScriptObjects.GET
  def _getAllJavaScriptObjects(self) -> ObjectInCreationGCAnchorList:
    """
    Reads Qt's data member 'ObjectInCreationGCAnchorList
    QQmlObjectCreatorSharedState::allJavaScriptObjects' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QQmlObjectCreatorSharedState. It keeps this object alive while it is
    held.
    """
    #  reads the data member ObjectInCreationGCAnchorList
    #      QQmlObjectCreatorSharedState::allJavaScriptObjects
    address = self.uglySide.call(
        'ritual_get_28QQmlObjectCreatorSharedState20allJavaScriptObjects',
    )
    from . import ObjectInCreationGCAnchorList
    return ObjectInCreationGCAnchorList._cuteInside(address, self)

  @componentAttached.GET
  def _getComponentAttached(self) -> Optional[QQmlComponentAttached]:
    """
    Reads Qt's data member 'QQmlComponentAttached *
    QQmlObjectCreatorSharedState::componentAttached'.
    """
    #  reads the data member QQmlComponentAttached *
    #      QQmlObjectCreatorSharedState::componentAttached
    address = self.uglySide.call(
        'ritual_get_28QQmlObjectCreatorSharedState17componentAttached',
    )
    from . import QQmlComponentAttached
    return QQmlComponentAttached._cuteAt(address)

  @finalizeHooks.GET
  def _getFinalizeHooks(self) -> QList[QQmlFinalizerHook]:
    """
    Reads Qt's data member 'QList<QQmlFinalizerHook *>
    QQmlObjectCreatorSharedState::finalizeHooks' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlObjectCreatorSharedState. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<QQmlFinalizerHook *>
    #      QQmlObjectCreatorSharedState::finalizeHooks
    address = self.uglySide.call(
        'ritual_get_28QQmlObjectCreatorSharedState13finalizeHooks',
    )
    from . import QQmlFinalizerHook
    return QList[QQmlFinalizerHook]._cuteInside(address, self)

  @profiler.GET
  def _getProfiler(self) -> QQmlVmeProfiler:
    """
    Reads Qt's data member 'QQmlVmeProfiler
    QQmlObjectCreatorSharedState::profiler' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQmlObjectCreatorSharedState. It keeps this object alive while it is
    held.
    """
    #  reads the data member QQmlVmeProfiler
    #      QQmlObjectCreatorSharedState::profiler
    address = self.uglySide.call(
        'ritual_get_28QQmlObjectCreatorSharedState8profiler',
    )
    from . import QQmlVmeProfiler
    return QQmlVmeProfiler._cuteInside(address, self)

  @recursionNode.GET
  def _getRecursionNode(self) -> QRecursionNode:
    """
    Reads Qt's data member 'QRecursionNode
    QQmlObjectCreatorSharedState::recursionNode' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlObjectCreatorSharedState. It keeps this object alive while it is
    held.
    """
    #  reads the data member QRecursionNode
    #      QQmlObjectCreatorSharedState::recursionNode
    address = self.uglySide.call(
        'ritual_get_28QQmlObjectCreatorSharedState13recursionNode',
    )
    from . import QRecursionNode
    return QRecursionNode._cuteInside(address, self)

  @requiredProperties.GET
  def _getRequiredProperties(self) -> RequiredProperties:
    """
    Reads Qt's data member 'RequiredProperties
    QQmlObjectCreatorSharedState::requiredProperties' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlObjectCreatorSharedState. It keeps this object alive while it is
    held.
    """
    #  reads the data member RequiredProperties
    #      QQmlObjectCreatorSharedState::requiredProperties
    address = self.uglySide.call(
        'ritual_get_28QQmlObjectCreatorSharedState18requiredProperties',
    )
    from . import RequiredProperties
    return RequiredProperties._cuteInside(address, self)

  @allQPropertyBindings.GET
  def _getAllQPropertyBindings(self) -> QList[DeferredQPropertyBinding]:
    """
    Reads Qt's data member 'QList<DeferredQPropertyBinding>
    QQmlObjectCreatorSharedState::allQPropertyBindings' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QQmlObjectCreatorSharedState. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<DeferredQPropertyBinding>
    #      QQmlObjectCreatorSharedState::allQPropertyBindings
    address = self.uglySide.call(
        'ritual_get_28QQmlObjectCreatorSharedState20allQPropertyBindings',
    )
    from . import DeferredQPropertyBinding
    return QList[DeferredQPropertyBinding]._cuteInside(address, self)

  @hadTopLevelRequiredProperties.GET
  def _getHadTopLevelRequiredProperties(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQmlObjectCreatorSharedState::hadTopLevelRequiredProperties'.
    """
    #  reads the data member bool
    #      QQmlObjectCreatorSharedState::hadTopLevelRequiredProperties
    return self.uglySide.call(
        'ritual_get_28QQmlObjectCreatorSharedState29hadTopLevelRequiredProp'
        'erties',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @allJavaScriptObjects.SET
  def _setAllJavaScriptObjects(
      self,
      value: ObjectInCreationGCAnchorList,
  ) -> None:
    """
    Writes Qt's data member 'ObjectInCreationGCAnchorList
    QQmlObjectCreatorSharedState::allJavaScriptObjects'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import ObjectInCreationGCAnchorList
    if not isinstance(value, ObjectInCreationGCAnchorList):
      raise TypeException(
          'allJavaScriptObjects', value, ObjectInCreationGCAnchorList)
    #  writes the data member ObjectInCreationGCAnchorList
    #      QQmlObjectCreatorSharedState::allJavaScriptObjects
    self.uglySide.call(
        'ritual_set_28QQmlObjectCreatorSharedState20allJavaScriptObjects',
        self._valueOf(value),
    )

  @componentAttached.SET
  def _setComponentAttached(self, value: QQmlComponentAttached) -> None:
    """
    Writes Qt's data member 'QQmlComponentAttached *
    QQmlObjectCreatorSharedState::componentAttached'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QQmlComponentAttached
    if not isinstance(value, (QQmlComponentAttached, NoneType)):
      raise TypeException(
          'componentAttached', value, QQmlComponentAttached, NoneType)
    #  writes the data member QQmlComponentAttached *
    #      QQmlObjectCreatorSharedState::componentAttached
    self.uglySide.call(
        'ritual_set_28QQmlObjectCreatorSharedState17componentAttached',
        self._addressOf(value),
    )

  @finalizeHooks.SET
  def _setFinalizeHooks(self, value: QList[QQmlFinalizerHook]) -> None:
    """
    Writes Qt's data member 'QList<QQmlFinalizerHook *>
    QQmlObjectCreatorSharedState::finalizeHooks'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QQmlFinalizerHook
    if isinstance(value, (list, tuple)):
      value = QList[QQmlFinalizerHook](value)
    if not isinstance(value, QList[QQmlFinalizerHook]):
      raise TypeException('finalizeHooks', value, QList[QQmlFinalizerHook])
    #  writes the data member QList<QQmlFinalizerHook *>
    #      QQmlObjectCreatorSharedState::finalizeHooks
    self.uglySide.call(
        'ritual_set_28QQmlObjectCreatorSharedState13finalizeHooks',
        self._valueOf(value),
    )

  @profiler.SET
  def _setProfiler(self, value: QQmlVmeProfiler) -> None:
    """
    Writes Qt's data member 'QQmlVmeProfiler
    QQmlObjectCreatorSharedState::profiler'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQmlVmeProfiler
    if not isinstance(value, QQmlVmeProfiler):
      raise TypeException('profiler', value, QQmlVmeProfiler)
    #  writes the data member QQmlVmeProfiler
    #      QQmlObjectCreatorSharedState::profiler
    self.uglySide.call(
        'ritual_set_28QQmlObjectCreatorSharedState8profiler',
        self._valueOf(value),
    )

  @recursionNode.SET
  def _setRecursionNode(self, value: QRecursionNode) -> None:
    """
    Writes Qt's data member 'QRecursionNode
    QQmlObjectCreatorSharedState::recursionNode'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QRecursionNode
    if not isinstance(value, QRecursionNode):
      raise TypeException('recursionNode', value, QRecursionNode)
    #  writes the data member QRecursionNode
    #      QQmlObjectCreatorSharedState::recursionNode
    self.uglySide.call(
        'ritual_set_28QQmlObjectCreatorSharedState13recursionNode',
        self._valueOf(value),
    )

  @requiredProperties.SET
  def _setRequiredProperties(self, value: RequiredProperties) -> None:
    """
    Writes Qt's data member 'RequiredProperties
    QQmlObjectCreatorSharedState::requiredProperties'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import RequiredProperties
    if not isinstance(value, RequiredProperties):
      raise TypeException('requiredProperties', value, RequiredProperties)
    #  writes the data member RequiredProperties
    #      QQmlObjectCreatorSharedState::requiredProperties
    self.uglySide.call(
        'ritual_set_28QQmlObjectCreatorSharedState18requiredProperties',
        self._valueOf(value),
    )

  @allQPropertyBindings.SET
  def _setAllQPropertyBindings(
      self,
      value: QList[DeferredQPropertyBinding],
  ) -> None:
    """
    Writes Qt's data member 'QList<DeferredQPropertyBinding>
    QQmlObjectCreatorSharedState::allQPropertyBindings'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import DeferredQPropertyBinding
    if isinstance(value, (list, tuple)):
      value = QList[DeferredQPropertyBinding](value)
    if not isinstance(value, QList[DeferredQPropertyBinding]):
      raise TypeException(
          'allQPropertyBindings', value, QList[DeferredQPropertyBinding])
    #  writes the data member QList<DeferredQPropertyBinding>
    #      QQmlObjectCreatorSharedState::allQPropertyBindings
    self.uglySide.call(
        'ritual_set_28QQmlObjectCreatorSharedState20allQPropertyBindings',
        self._valueOf(value),
    )

  @hadTopLevelRequiredProperties.SET
  def _setHadTopLevelRequiredProperties(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQmlObjectCreatorSharedState::hadTopLevelRequiredProperties'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hadTopLevelRequiredProperties', value, bool)
    #  writes the data member bool
    #      QQmlObjectCreatorSharedState::hadTopLevelRequiredProperties
    self.uglySide.call(
        'ritual_set_28QQmlObjectCreatorSharedState29hadTopLevelRequiredProp'
        'erties',
        value,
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
    'QQmlObjectCreatorSharedState::QQmlObjectCreatorSharedState()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlobjectcreatorsharedstate.html
    """
    #  QQmlObjectCreatorSharedState::QQmlObjectCreatorSharedState()
    self._noteCreation(
        QQmlObjectCreatorSharedState, lambda: Rituals.callFrom(
            'QtQml', 'ritual_ZN28QQmlObjectCreatorSharedStateC1Ev',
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
