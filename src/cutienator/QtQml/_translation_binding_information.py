"""
TranslationBindingInformation binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmldebugserviceinterfaces_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means TranslationBindingInformation to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from ..cute import CuteMixin, MetaCute

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class TranslationBindingInformation(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's TranslationBindingInformation: a plain Python object
  standing in front of one C++ TranslationBindingInformation.

  C++ hands a TranslationBindingInformation around as a copy, so every C++
  TranslationBindingInformation behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's TranslationBindingInformation yet. None can be made
  from Python: one comes out of a function of another class that gives one
  back.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const TranslationBindingInformation
    TranslationBindingInformation::create(const
    QQmlRefPointer<QV4::ExecutableCompilationUnit> &compilationUnit, const
    QV4::CompiledData::Binding *binding, QObject *scopeObject,
    QQmlRefPointer<QQmlContextData> ctxt)': names
    'QQmlRefPointer<QV4::ExecutableCompilationUnit>', which has no cute class
    yet.
  - Qt's 'TranslationBindingInformation::~TranslationBindingInformation()':
    the destructor: Python removes its C++ TranslationBindingInformation by
    it, and has no other use for it.

  What to expect
  --------------

  - The C++ TranslationBindingInformation is created at the first use, not by
    'TranslationBindingInformation(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a TranslationBindingInformation back gives a copy the
    ritual made for Python, in a new cute TranslationBindingInformation.
  - Each name of Qt's TranslationBindingInformation that has no cute function
    yet, 'create', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'TranslationBindingInformation'

  #  Qt's '~TranslationBindingInformation()'. Naming it makes this a value
  #  class: Python owns every C++ TranslationBindingInformation behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN29TranslationBindingInformationD1Ev'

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

  @staticmethod
  def create(*__, **_) -> Never:
    """
    Qt's 'const TranslationBindingInformation
    TranslationBindingInformation::create(const
    QQmlRefPointer<QV4::ExecutableCompilationUnit> &compilationUnit, const
    QV4::CompiledData::Binding *binding, QObject *scopeObject,
    QQmlRefPointer<QQmlContextData> ctxt)': names
    'QQmlRefPointer<QV4::ExecutableCompilationUnit>', which has no cute class
    yet.
    """
    raise NotImplementedError(
        "'TranslationBindingInformation.create' has no cute function yet. "
        "Qt's 'const TranslationBindingInformation "
        "TranslationBindingInformation::create(const "
        "QQmlRefPointer<QV4::ExecutableCompilationUnit> &compilationUnit, "
        "const QV4::CompiledData::Binding *binding, QObject *scopeObject, "
        "QQmlRefPointer<QQmlContextData> ctxt)': names "
        "'QQmlRefPointer<QV4::ExecutableCompilationUnit>', which has no "
        "cute class yet.")
