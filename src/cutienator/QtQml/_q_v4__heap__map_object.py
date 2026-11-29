"""
QV4::Heap::MapObject binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4mapobject_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QV4::Heap::MapObject to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from . import QV4

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class MapObject(QV4.Heap.Object):
  """
  The cute side of Qt's QV4::Heap::MapObject: a plain Python object standing
  in front of one C++ QV4::Heap::MapObject.

  It is built on the cute 'QV4::Heap::Object', as Qt's QV4::Heap::MapObject
  is built on Qt's QV4::Heap::Object, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QV4::Heap::MapObject that has a ritual and that
  Python can call so far, 4 names in all: 'markObjects', 'init', 'destroy',
  'removeUnmarkedKeys'. None can be made from Python: one comes out of a
  function of another class that gives one back. The data members of Qt's
  QV4::Heap::MapObject that Python can read are attributes, 3 in all:
  'nextWeakMap', 'esTable', 'isWeakMap'; see the section 'NAMESPACE'.

  What has no ritual
  ------------------

  1 of the 5 functions Qt declares: 1 the compiler refuses its ritual as it
  would be written here.

  What to expect
  --------------

  - The C++ QV4::Heap::MapObject is created at the first use, not by
    'QV4::Heap::MapObject(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QV4::Heap::MapObject.
  - Each name of Qt's QV4::Heap::MapObject that has no cute function yet,
    '__init__', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QV4.Heap.Base, WAIT['QV4.MarkStack'])
  @overload(QV4.Heap.Base, NoneType)
  @overload(NoneType, WAIT['QV4.MarkStack'])
  @overload(NoneType, NoneType)
  def markObjects(
      that: Optional[QV4.Heap.Base],
      markStack: Optional[QV4.MarkStack],
  ) -> None:
    """
    Calls Qt's 'void QV4::Heap::MapObject::markObjects(Heap::Base *that,
    MarkStack *markStack)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-mapobject.html#markObjects

    Parameters
    ----------

    that : Optional[QV4.Heap.Base]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    markStack : Optional[QV4.MarkStack]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QV4::Heap::MapObject::markObjects(Heap::Base *that, MarkStack
    #      *markStack)
    Rituals.call(
        'ritual_ZN3QV44Heap9MapObject11markObjectsEPNS0_4BaseEPNS_9MarkStac'
        'kE',
        CuteMixin._addressOf(that), CuteMixin._addressOf(markStack),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::Heap::MapObject'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::Heap::MapObject, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  nextWeakMap = Field()
  esTable = Field()
  isWeakMap = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @nextWeakMap.GET
  def _getNextWeakMap(self) -> Optional[MapObject]:
    """
    Reads Qt's data member 'QV4::Heap::MapObject *
    QV4::Heap::MapObject::nextWeakMap'.
    """
    #  reads the data member MapObject * QV4::Heap::MapObject::nextWeakMap
    address = self.uglySide.call(
        'ritual_get_3QV44Heap9MapObject11nextWeakMap',
    )
    return MapObject._cuteAt(address)

  @esTable.GET
  def _getEsTable(self) -> Optional[QV4.ESTable]:
    """
    Reads Qt's data member 'QV4::ESTable * QV4::Heap::MapObject::esTable'.
    """
    #  reads the data member ESTable * QV4::Heap::MapObject::esTable
    address = self.uglySide.call('ritual_get_3QV44Heap9MapObject7esTable')
    return QV4.ESTable._cuteAt(address)

  @isWeakMap.GET
  def _getIsWeakMap(self) -> bool:
    """
    Reads Qt's data member 'bool QV4::Heap::MapObject::isWeakMap'.
    """
    #  reads the data member bool QV4::Heap::MapObject::isWeakMap
    return self.uglySide.call('ritual_get_3QV44Heap9MapObject9isWeakMap')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @nextWeakMap.SET
  def _setNextWeakMap(self, value: MapObject) -> None:
    """
    Writes Qt's data member 'QV4::Heap::MapObject *
    QV4::Heap::MapObject::nextWeakMap'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (MapObject, NoneType)):
      raise TypeException('nextWeakMap', value, MapObject, NoneType)
    #  writes the data member MapObject * QV4::Heap::MapObject::nextWeakMap
    self.uglySide.call(
        'ritual_set_3QV44Heap9MapObject11nextWeakMap',
        self._addressOf(value),
    )

  @esTable.SET
  def _setEsTable(self, value: QV4.ESTable) -> None:
    """
    Writes Qt's data member 'QV4::ESTable * QV4::Heap::MapObject::esTable'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.ESTable, NoneType)):
      raise TypeException('esTable', value, QV4.ESTable, NoneType)
    #  writes the data member ESTable * QV4::Heap::MapObject::esTable
    self.uglySide.call(
        'ritual_set_3QV44Heap9MapObject7esTable', self._addressOf(value),
    )

  @isWeakMap.SET
  def _setIsWeakMap(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QV4::Heap::MapObject::isWeakMap'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isWeakMap', value, bool)
    #  writes the data member bool QV4::Heap::MapObject::isWeakMap
    self.uglySide.call('ritual_set_3QV44Heap9MapObject9isWeakMap', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QV4::Heap::MapObject::MapObject()': the compiler refuses its ritual
    as it would be written here: call to deleted function 'operator new'.
    """
    raise NotImplementedError(
        "'QV4.Heap.MapObject.__init__' has no cute function yet. Qt's "
        "'QV4::Heap::MapObject::MapObject()': the compiler refuses its "
        "ritual as it would be written here: call to deleted function "
        "'operator new'.")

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

  def init(self) -> None:
    """
    Calls Qt's 'void QV4::Heap::MapObject::init()'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-heap-mapobject.html#init
    """
    #  void QV4::Heap::MapObject::init()
    self.uglySide.call('ritual_ZN3QV44Heap9MapObject4initEv')

  def destroy(self) -> None:
    """
    Calls Qt's 'void QV4::Heap::MapObject::destroy()'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-heap-mapobject.html#destroy
    """
    #  void QV4::Heap::MapObject::destroy()
    self.uglySide.call('ritual_ZN3QV44Heap9MapObject7destroyEv')

  def removeUnmarkedKeys(self) -> None:
    """
    Calls Qt's 'void QV4::Heap::MapObject::removeUnmarkedKeys()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-mapobject.html#removeUnmarkedKeys
    """
    #  void QV4::Heap::MapObject::removeUnmarkedKeys()
    self.uglySide.call('ritual_ZN3QV44Heap9MapObject18removeUnmarkedKeysEv')
