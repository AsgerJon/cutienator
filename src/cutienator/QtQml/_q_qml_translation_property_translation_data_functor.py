"""
QQmlTranslationPropertyTranslationDataFunctor binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlpropertybinding_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QQmlTranslationPropertyTranslationDataFunctor to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field

from ..cute import WAIT
from ..occult import Rituals
from . import QQmlTranslationPropertyBindingFunctorBase

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QMetaType
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QMetaType = WAIT['QMetaType']


class QQmlTranslationPropertyTranslationDataFunctor(QQmlTranslationPropertyBindingFunctorBase):
  """
  The cute side of Qt's QQmlTranslationPropertyTranslationDataFunctor: a
  plain Python object standing in front of one C++
  QQmlTranslationPropertyTranslationDataFunctor.

  It is built on the cute 'QQmlTranslationPropertyBindingFunctorBase', as
  Qt's QQmlTranslationPropertyTranslationDataFunctor is built on Qt's
  QQmlTranslationPropertyBindingFunctorBase, and has everything that class
  has.

  C++ hands a QQmlTranslationPropertyTranslationDataFunctor around as a copy,
  so every C++ QQmlTranslationPropertyTranslationDataFunctor behind a cute
  one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQmlTranslationPropertyTranslationDataFunctor that
  has a ritual and that Python can call so far, 1 name in all: '__call__'. It
  can be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QQmlTranslationPropertyTranslationDataFunctor that Python can read are
  attributes, 1 in all: 'translationData'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlTranslationPropertyTranslationDataFunctor::
    QQmlTranslationPropertyTranslationDataFunctor(const
    QQmlRefPointer<QV4::ExecutableCompilationUnit> &compilationUnit, const
    QQmlTranslation &translationData)': names
    'QQmlRefPointer<QV4::ExecutableCompilationUnit>', which has no cute class
    yet.
  - Qt's 'QQmlTranslationPropertyTranslationDataFunctor::
    ~QQmlTranslationPropertyTranslationDataFunctor()': the destructor: Python
    removes its C++ QQmlTranslationPropertyTranslationDataFunctor by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QQmlTranslationPropertyTranslationDataFunctor is created at the
    first use, not by 'QQmlTranslationPropertyTranslationDataFunctor(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlTranslationPropertyTranslationDataFunctor back
    gives a copy the ritual made for Python, in a new cute
    QQmlTranslationPropertyTranslationDataFunctor.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlTranslationPropertyTranslationDataFunctor'

  #  Qt's '~QQmlTranslationPropertyTranslationDataFunctor()'. Naming it makes
  #  this a value class: Python owns every C++
  #  QQmlTranslationPropertyTranslationDataFunctor behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN45QQmlTranslationPropertyTranslationDataFunctorD1Ev')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlTranslationPropertyTranslationDataFunctor,
  #  each read and written by rituals of its own. A member that is a value of
  #  a class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  translationData = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @translationData.GET
  def _getTranslationData(self) -> QQmlTranslation:
    """
    Reads Qt's data member 'QQmlTranslation
    QQmlTranslationPropertyTranslationDataFunctor::translationData'.
    """
    #  reads the data member const QQmlTranslation
    #      QQmlTranslationPropertyTranslationDataFunctor::translationData
    address = self.uglySide.call(
        'ritual_get_45QQmlTranslationPropertyTranslationDataFunctor15transl'
        'ationData',
    )
    from . import QQmlTranslation
    return QQmlTranslation._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQmlTranslationPropertyTranslationDataFunctor:
    """
    Gives a new QQmlTranslationPropertyTranslationDataFunctor made by Qt's
    copy constructor: a C++ QQmlTranslationPropertyTranslationDataFunctor of
    its own, which Python owns, holding what this one holds.
    """
    return QQmlTranslationPropertyTranslationDataFunctor(self)

  def __deepcopy__(self, memo: dict) -> QQmlTranslationPropertyTranslationDataFunctor:
    """As '__copy__': C++ copies a QQmlTranslationPropertyTranslationDataFunctor whole."""
    return QQmlTranslationPropertyTranslationDataFunctor(self)

  @overload(QMetaType, object)
  def __call__(self, metaType: QMetaType, dataPtr: object) -> bool:
    """
    Calls Qt's 'bool
    QQmlTranslationPropertyTranslationDataFunctor::operator()(QMetaType
    metaType, void *dataPtr)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltranslationpropertytranslationdatafunctor.html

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
    #  bool QQmlTranslationPropertyTranslationDataFunctor::operator()(
    #      QMetaType metaType, void *dataPtr)
    dataPtr = self._memoryOf(dataPtr, None, True)
    return self.uglySide.call(
        'ritual_ZN45QQmlTranslationPropertyTranslationDataFunctorclE9QMetaT'
        'ypePv',
        self._valueOf(metaType), dataPtr[0],
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(
      self,
      other: QQmlTranslationPropertyTranslationDataFunctor,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlTranslationPropertyTranslationDataFunctor::
    QQmlTranslationPropertyTranslationDataFunctor(const
    QQmlTranslationPropertyTranslationDataFunctor &other)', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltranslationpropertytranslationdatafunctor.html

    Parameters
    ----------

    other : QQmlTranslationPropertyTranslationDataFunctor
      Passed on as a value: Qt reads the C++
      QQmlTranslationPropertyTranslationDataFunctor, which stays Python's
      own.
    """
    #  QQmlTranslationPropertyTranslationDataFunctor::
    #      QQmlTranslationPropertyTranslationDataFunctor(const
    #      QQmlTranslationPropertyTranslationDataFunctor &other)
    self._noteCreation(
        QQmlTranslationPropertyTranslationDataFunctor,
        lambda: Rituals.callFrom(
            'QtQml',
            'ritual_ZN45QQmlTranslationPropertyTranslationDataFunctorC1ERKS'
            '_',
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
