"""
QQmlTranslationPropertyBindingFunctor binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlpropertybinding_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QQmlTranslationPropertyBindingFunctor to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import QQmlTranslationPropertyBindingFunctorBase

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaType
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QMetaType = WAIT['QMetaType']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlTranslationPropertyBindingFunctor(QQmlTranslationPropertyBindingFunctorBase):
  """
  The cute side of Qt's QQmlTranslationPropertyBindingFunctor: a plain Python
  object standing in front of one C++ QQmlTranslationPropertyBindingFunctor.

  It is built on the cute 'QQmlTranslationPropertyBindingFunctorBase', as
  Qt's QQmlTranslationPropertyBindingFunctor is built on Qt's
  QQmlTranslationPropertyBindingFunctorBase, and has everything that class
  has.

  C++ hands a QQmlTranslationPropertyBindingFunctor around as a copy, so
  every C++ QQmlTranslationPropertyBindingFunctor behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQmlTranslationPropertyBindingFunctor that has a
  ritual and that Python can call so far, 1 name in all: '__call__'. It can
  be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QQmlTranslationPropertyBindingFunctor that Python can read are attributes,
  1 in all: 'binding'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlTranslationPropertyBindingFunctor::
    QQmlTranslationPropertyBindingFunctor(const
    QQmlRefPointer<QV4::ExecutableCompilationUnit> &compilationUnit, const
    QV4::CompiledData::Binding *binding)': names
    'QQmlRefPointer<QV4::ExecutableCompilationUnit>', which has no cute class
    yet.
  - Qt's 'QQmlTranslationPropertyBindingFunctor::
    ~QQmlTranslationPropertyBindingFunctor()': the destructor: Python removes
    its C++ QQmlTranslationPropertyBindingFunctor by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QQmlTranslationPropertyBindingFunctor is created at the first
    use, not by 'QQmlTranslationPropertyBindingFunctor(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlTranslationPropertyBindingFunctor back gives a
    copy the ritual made for Python, in a new cute
    QQmlTranslationPropertyBindingFunctor.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlTranslationPropertyBindingFunctor'

  #  Qt's '~QQmlTranslationPropertyBindingFunctor()'. Naming it makes this a
  #  value class: Python owns every C++ QQmlTranslationPropertyBindingFunctor
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN37QQmlTranslationPropertyBindingFunctorD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlTranslationPropertyBindingFunctor, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  binding = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @binding.GET
  def _getBinding(self) -> Optional[QV4.CompiledData.Binding]:
    """
    Reads Qt's data member 'const QV4::CompiledData::Binding *
    QQmlTranslationPropertyBindingFunctor::binding'.
    """
    #  reads the data member const QV4::CompiledData::Binding *
    #      QQmlTranslationPropertyBindingFunctor::binding
    address = self.uglySide.call(
        'ritual_get_37QQmlTranslationPropertyBindingFunctor7binding',
    )
    return QV4.CompiledData.Binding._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @binding.SET
  def _setBinding(self, value: QV4.CompiledData.Binding) -> None:
    """
    Writes Qt's data member 'const QV4::CompiledData::Binding *
    QQmlTranslationPropertyBindingFunctor::binding'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.CompiledData.Binding, NoneType)):
      raise TypeException(
          'binding', value, QV4.CompiledData.Binding, NoneType)
    #  writes the data member const QV4::CompiledData::Binding *
    #      QQmlTranslationPropertyBindingFunctor::binding
    self.uglySide.call(
        'ritual_set_37QQmlTranslationPropertyBindingFunctor7binding',
        self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQmlTranslationPropertyBindingFunctor:
    """
    Gives a new QQmlTranslationPropertyBindingFunctor made by Qt's copy
    constructor: a C++ QQmlTranslationPropertyBindingFunctor of its own,
    which Python owns, holding what this one holds.
    """
    return QQmlTranslationPropertyBindingFunctor(self)

  def __deepcopy__(self, memo: dict) -> QQmlTranslationPropertyBindingFunctor:
    """As '__copy__': C++ copies a QQmlTranslationPropertyBindingFunctor whole."""
    return QQmlTranslationPropertyBindingFunctor(self)

  @overload(QMetaType, object)
  def __call__(self, metaType: QMetaType, dataPtr: object) -> bool:
    """
    Calls Qt's 'bool
    QQmlTranslationPropertyBindingFunctor::operator()(QMetaType metaType,
    void *dataPtr)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltranslationpropertybindingfunctor.html

    Parameters
    ----------

    metaType : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.

    dataPtr : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  bool QQmlTranslationPropertyBindingFunctor::operator()(QMetaType
    #      metaType, void *dataPtr)
    dataPtr = self._memoryOf(dataPtr, None, True)
    return self.uglySide.call(
        'ritual_ZN37QQmlTranslationPropertyBindingFunctorclE9QMetaTypePv',
        self._valueOf(metaType), dataPtr[0],
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QQmlTranslationPropertyBindingFunctor) -> None:
    """
    Notes what was given, for Qt's 'QQmlTranslationPropertyBindingFunctor::
    QQmlTranslationPropertyBindingFunctor(const
    QQmlTranslationPropertyBindingFunctor &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltranslationpropertybindingfunctor.html

    Parameters
    ----------

    other : QQmlTranslationPropertyBindingFunctor
      Passed on as a value: Qt reads the C++
      QQmlTranslationPropertyBindingFunctor, which stays Python's own.
    """
    #  QQmlTranslationPropertyBindingFunctor::
    #      QQmlTranslationPropertyBindingFunctor(const
    #      QQmlTranslationPropertyBindingFunctor &other)
    self._noteCreation(
        QQmlTranslationPropertyBindingFunctor, lambda: Rituals.callFrom(
            'QtQml',
            'ritual_ZN37QQmlTranslationPropertyBindingFunctorC1ERKS_',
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
