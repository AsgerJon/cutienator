"""
QV4::Heap::VariantObject binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4variantobject_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QV4::Heap::VariantObject to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from . import QV4

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QVariant

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class VariantObject(QV4.Heap.Object):
  """
  The cute side of Qt's QV4::Heap::VariantObject: a plain Python object
  standing in front of one C++ QV4::Heap::VariantObject.

  It is built on the cute 'QV4::Heap::Object', as Qt's
  QV4::Heap::VariantObject is built on Qt's QV4::Heap::Object, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QV4::Heap::VariantObject that has a ritual and that
  Python can call so far, 4 names in all: 'init', 'data',
  'addVmePropertyReference', 'removeVmePropertyReference'. None can be made
  from Python: one comes out of a function of another class that gives one
  back. The data members of Qt's QV4::Heap::VariantObject that Python can
  read are attributes, 2 in all: 'vmePropertyReferenceCount', 'scarceData';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QVariant &QV4::Heap::VariantObject::data()': takes in Python what
    'const QVariant &QV4::Heap::VariantObject::data() const' takes.

  What has no ritual
  ------------------

  4 of the 9 functions Qt declares: 2 leans on 'QV4; 1 cannot be called and
  cannot be called through the meta-object and cannot be copied; 1 the
  compiler refuses its ritual as it would be written here.

  What to expect
  --------------

  - The C++ QV4::Heap::VariantObject is created at the first use, not by
    'QV4::Heap::VariantObject(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QV4::Heap::VariantObject.
  - Each name of Qt's QV4::Heap::VariantObject that has no cute function yet,
    '__init__', 'isScarce', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::Heap::VariantObject'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::Heap::VariantObject, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  vmePropertyReferenceCount = Field()
  scarceData = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @vmePropertyReferenceCount.GET
  def _getVmePropertyReferenceCount(self) -> int:
    """
    Reads Qt's data member 'int
    QV4::Heap::VariantObject::vmePropertyReferenceCount'.
    """
    #  reads the data member int
    #      QV4::Heap::VariantObject::vmePropertyReferenceCount
    return self.uglySide.call(
        'ritual_get_3QV44Heap13VariantObject25vmePropertyReferenceCount',
    )

  @scarceData.GET
  def _getScarceData(
      self,
  ) -> Optional[QV4.ExecutionEngine.ScarceResourceData]:
    """
    Reads Qt's data member 'QV4::ExecutionEngine::ScarceResourceData *
    QV4::Heap::VariantObject::scarceData'.
    """
    #  reads the data member ExecutionEngine::ScarceResourceData *
    #      QV4::Heap::VariantObject::scarceData
    address = self.uglySide.call(
        'ritual_get_3QV44Heap13VariantObject10scarceData',
    )
    return QV4.ExecutionEngine.ScarceResourceData._cuteAt(address)

  def data(self) -> QVariant:
    """
    Calls Qt's 'const QVariant &QV4::Heap::VariantObject::data() const'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-heap-variantobject.html#data

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  const QVariant &QV4::Heap::VariantObject::data() const
    address = self.uglySide.call('ritual_ZNK3QV44Heap13VariantObject4dataEv')
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @vmePropertyReferenceCount.SET
  def _setVmePropertyReferenceCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QV4::Heap::VariantObject::vmePropertyReferenceCount'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('vmePropertyReferenceCount', value, int)
    #  writes the data member int
    #      QV4::Heap::VariantObject::vmePropertyReferenceCount
    self.uglySide.call(
        'ritual_set_3QV44Heap13VariantObject25vmePropertyReferenceCount',
        value,
    )

  @scarceData.SET
  def _setScarceData(
      self,
      value: QV4.ExecutionEngine.ScarceResourceData,
  ) -> None:
    """
    Writes Qt's data member 'QV4::ExecutionEngine::ScarceResourceData *
    QV4::Heap::VariantObject::scarceData'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.ExecutionEngine.ScarceResourceData, NoneType)):
      raise TypeException(
          'scarceData', value, QV4.ExecutionEngine.ScarceResourceData, NoneType)
    #  writes the data member ExecutionEngine::ScarceResourceData *
    #      QV4::Heap::VariantObject::scarceData
    self.uglySide.call(
        'ritual_set_3QV44Heap13VariantObject10scarceData',
        self._addressOf(value),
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QV4::Heap::VariantObject::VariantObject()': the compiler refuses
    its ritual as it would be written here: call to deleted function
    'operator new'.
    """
    raise NotImplementedError(
        "'QV4.Heap.VariantObject.__init__' has no cute function yet. Qt's "
        "'QV4::Heap::VariantObject::VariantObject()': the compiler refuses "
        "its ritual as it would be written here: call to deleted function "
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
    Calls Qt's 'void QV4::Heap::VariantObject::init()'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-heap-variantobject.html#init
    """
    #  void QV4::Heap::VariantObject::init()
    self.uglySide.call('ritual_ZN3QV44Heap13VariantObject4initEv')

  def addVmePropertyReference(self) -> None:
    """
    Calls Qt's 'void QV4::Heap::VariantObject::addVmePropertyReference()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-variantobject.html
    """
    #  void QV4::Heap::VariantObject::addVmePropertyReference()
    self.uglySide.call(
        'ritual_ZN3QV44Heap13VariantObject23addVmePropertyReferenceEv',
    )

  def removeVmePropertyReference(self) -> None:
    """
    Calls Qt's 'void QV4::Heap::VariantObject::removeVmePropertyReference()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-variantobject.html
    """
    #  void QV4::Heap::VariantObject::removeVmePropertyReference()
    self.uglySide.call(
        'ritual_ZN3QV44Heap13VariantObject26removeVmePropertyReferenceEv',
    )

  @staticmethod
  def isScarce(*__, **_) -> Never:
    """
    Qt's 'bool QV4::Heap::VariantObject::isScarce() const': cannot be called
    and cannot be called through the meta-object and cannot be copied: no
    header file has its code, Qt's source does not mark it or its class for
    use from outside Qt or writes it 'inline' or nowhere, and it is no
    signal, slot or invokable function giving back nothing, of a class built
    on QObject, and Qt's source has no code for it that could be told from
    the rest.
    """
    raise NotImplementedError(
        "'QV4.Heap.VariantObject.isScarce' has no cute function yet. Qt's "
        "'bool QV4::Heap::VariantObject::isScarce() const': cannot be "
        "called and cannot be called through the meta-object and cannot be "
        "copied: no header file has its code, Qt's source does not mark it "
        "or its class for use from outside Qt or writes it 'inline' or "
        "nowhere, and it is no signal, slot or invokable function giving "
        "back nothing, of a class built on QObject, and Qt's source has no "
        "code for it that could be told from the rest.")
