"""
QV4::Heap::SetObject binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4setobject_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QV4::Heap::SetObject to be private: it declares the class in a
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


class SetObject(QV4.Heap.Object):
  """
  The cute side of Qt's QV4::Heap::SetObject: a plain Python object standing
  in front of one C++ QV4::Heap::SetObject.

  It is built on the cute 'QV4::Heap::Object', as Qt's QV4::Heap::SetObject
  is built on Qt's QV4::Heap::Object, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QV4::Heap::SetObject that has a ritual and that
  Python can call so far, 4 names in all: 'markObjects', 'init', 'destroy',
  'removeUnmarkedKeys'. None can be made from Python: one comes out of a
  function of another class that gives one back. The data members of Qt's
  QV4::Heap::SetObject that Python can read are attributes, 3 in all:
  'esTable', 'nextWeakSet', 'isWeakSet'; see the section 'NAMESPACE'.

  What has no ritual
  ------------------

  1 of the 5 functions Qt declares: 1 the compiler refuses its ritual as it
  would be written here.

  What to expect
  --------------

  - The C++ QV4::Heap::SetObject is created at the first use, not by
    'QV4::Heap::SetObject(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QV4::Heap::SetObject.
  - Each name of Qt's QV4::Heap::SetObject that has no cute function yet,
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
    Calls Qt's 'void QV4::Heap::SetObject::markObjects(Heap::Base *that,
    MarkStack *markStack)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-setobject.html#markObjects

    Parameters
    ----------

    that : Optional[QV4.Heap.Base]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    markStack : Optional[QV4.MarkStack]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QV4::Heap::SetObject::markObjects(Heap::Base *that, MarkStack
    #      *markStack)
    Rituals.call(
        'ritual_ZN3QV44Heap9SetObject11markObjectsEPNS0_4BaseEPNS_9MarkStac'
        'kE',
        CuteMixin._addressOf(that), CuteMixin._addressOf(markStack),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::Heap::SetObject'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::Heap::SetObject, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  esTable = Field()
  nextWeakSet = Field()
  isWeakSet = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @esTable.GET
  def _getEsTable(self) -> Optional[QV4.ESTable]:
    """
    Reads Qt's data member 'QV4::ESTable * QV4::Heap::SetObject::esTable'.
    """
    #  reads the data member ESTable * QV4::Heap::SetObject::esTable
    address = self.uglySide.call('ritual_get_3QV44Heap9SetObject7esTable')
    return QV4.ESTable._cuteAt(address)

  @nextWeakSet.GET
  def _getNextWeakSet(self) -> Optional[SetObject]:
    """
    Reads Qt's data member 'QV4::Heap::SetObject *
    QV4::Heap::SetObject::nextWeakSet'.
    """
    #  reads the data member SetObject * QV4::Heap::SetObject::nextWeakSet
    address = self.uglySide.call(
        'ritual_get_3QV44Heap9SetObject11nextWeakSet',
    )
    return SetObject._cuteAt(address)

  @isWeakSet.GET
  def _getIsWeakSet(self) -> bool:
    """
    Reads Qt's data member 'bool QV4::Heap::SetObject::isWeakSet'.
    """
    #  reads the data member bool QV4::Heap::SetObject::isWeakSet
    return self.uglySide.call('ritual_get_3QV44Heap9SetObject9isWeakSet')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @esTable.SET
  def _setEsTable(self, value: QV4.ESTable) -> None:
    """
    Writes Qt's data member 'QV4::ESTable * QV4::Heap::SetObject::esTable'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.ESTable, NoneType)):
      raise TypeException('esTable', value, QV4.ESTable, NoneType)
    #  writes the data member ESTable * QV4::Heap::SetObject::esTable
    self.uglySide.call(
        'ritual_set_3QV44Heap9SetObject7esTable', self._addressOf(value),
    )

  @nextWeakSet.SET
  def _setNextWeakSet(self, value: SetObject) -> None:
    """
    Writes Qt's data member 'QV4::Heap::SetObject *
    QV4::Heap::SetObject::nextWeakSet'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (SetObject, NoneType)):
      raise TypeException('nextWeakSet', value, SetObject, NoneType)
    #  writes the data member SetObject * QV4::Heap::SetObject::nextWeakSet
    self.uglySide.call(
        'ritual_set_3QV44Heap9SetObject11nextWeakSet',
        self._addressOf(value),
    )

  @isWeakSet.SET
  def _setIsWeakSet(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QV4::Heap::SetObject::isWeakSet'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isWeakSet', value, bool)
    #  writes the data member bool QV4::Heap::SetObject::isWeakSet
    self.uglySide.call('ritual_set_3QV44Heap9SetObject9isWeakSet', value)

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
    Qt's 'QV4::Heap::SetObject::SetObject()': the compiler refuses its ritual
    as it would be written here: call to deleted function 'operator new'.
    """
    raise NotImplementedError(
        "'QV4.Heap.SetObject.__init__' has no cute function yet. Qt's "
        "'QV4::Heap::SetObject::SetObject()': the compiler refuses its "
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
    Calls Qt's 'void QV4::Heap::SetObject::init()'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-heap-setobject.html#init
    """
    #  void QV4::Heap::SetObject::init()
    self.uglySide.call('ritual_ZN3QV44Heap9SetObject4initEv')

  def destroy(self) -> None:
    """
    Calls Qt's 'void QV4::Heap::SetObject::destroy()'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-heap-setobject.html#destroy
    """
    #  void QV4::Heap::SetObject::destroy()
    self.uglySide.call('ritual_ZN3QV44Heap9SetObject7destroyEv')

  def removeUnmarkedKeys(self) -> None:
    """
    Calls Qt's 'void QV4::Heap::SetObject::removeUnmarkedKeys()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-setobject.html#removeUnmarkedKeys
    """
    #  void QV4::Heap::SetObject::removeUnmarkedKeys()
    self.uglySide.call('ritual_ZN3QV44Heap9SetObject18removeUnmarkedKeysEv')
