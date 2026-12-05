"""
QV4::Compiler::TemplateObject binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4compilercontext_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QV4::Compiler::TemplateObject to be private: it declares the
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


class TemplateObject(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::Compiler::TemplateObject: a plain Python object
  standing in front of one C++ QV4::Compiler::TemplateObject.

  C++ hands a QV4::Compiler::TemplateObject around as a copy, so every C++
  QV4::Compiler::TemplateObject behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QV4::Compiler::TemplateObject that has a ritual and
  that Python can call so far, 1 name in all: '__eq__'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QV4::Compiler::TemplateObject that Python can read are attributes, 2 in
  all: 'strings', 'rawStrings'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QV4::Compiler::TemplateObject::~TemplateObject()': the destructor:
    Python removes its C++ QV4::Compiler::TemplateObject by it, and has no
    other use for it.

  What to expect
  --------------

  - The C++ QV4::Compiler::TemplateObject is created at the first use, not by
    'QV4::Compiler::TemplateObject(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::Compiler::TemplateObject back gives a copy the
    ritual made for Python, in a new cute QV4::Compiler::TemplateObject.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::Compiler::TemplateObject'

  #  Qt's '~QV4::Compiler::TemplateObject()'. Naming it makes this a value
  #  class: Python owns every C++ QV4::Compiler::TemplateObject behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN3QV48Compiler14TemplateObjectD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::Compiler::TemplateObject, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  strings = Field()
  rawStrings = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @strings.GET
  def _getStrings(self) -> QList['quint32']:
    """
    Reads Qt's data member 'QList<uint>
    QV4::Compiler::TemplateObject::strings' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QV4::Compiler::TemplateObject. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<uint>
    #      QV4::Compiler::TemplateObject::strings
    address = self.uglySide.call(
        'ritual_get_3QV48Compiler14TemplateObject7strings',
    )
    return QList['quint32']._cuteInside(address, self)

  @rawStrings.GET
  def _getRawStrings(self) -> QList['quint32']:
    """
    Reads Qt's data member 'QList<uint>
    QV4::Compiler::TemplateObject::rawStrings' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QV4::Compiler::TemplateObject. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<uint>
    #      QV4::Compiler::TemplateObject::rawStrings
    address = self.uglySide.call(
        'ritual_get_3QV48Compiler14TemplateObject10rawStrings',
    )
    return QList['quint32']._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @strings.SET
  def _setStrings(self, value: QList['quint32']) -> None:
    """
    Writes Qt's data member 'QList<uint>
    QV4::Compiler::TemplateObject::strings'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList['quint32'](value)
    if not isinstance(value, QList['quint32']):
      raise TypeException('strings', value, QList['quint32'])
    #  writes the data member QList<uint>
    #      QV4::Compiler::TemplateObject::strings
    self.uglySide.call(
        'ritual_set_3QV48Compiler14TemplateObject7strings',
        self._valueOf(value),
    )

  @rawStrings.SET
  def _setRawStrings(self, value: QList['quint32']) -> None:
    """
    Writes Qt's data member 'QList<uint>
    QV4::Compiler::TemplateObject::rawStrings'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList['quint32'](value)
    if not isinstance(value, QList['quint32']):
      raise TypeException('rawStrings', value, QList['quint32'])
    #  writes the data member QList<uint>
    #      QV4::Compiler::TemplateObject::rawStrings
    self.uglySide.call(
        'ritual_set_3QV48Compiler14TemplateObject10rawStrings',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> TemplateObject:
    """
    Gives a new QV4::Compiler::TemplateObject made by Qt's copy constructor:
    a C++ QV4::Compiler::TemplateObject of its own, which Python owns,
    holding what this one holds.
    """
    return TemplateObject(self)

  def __deepcopy__(self, memo: dict) -> TemplateObject:
    """As '__copy__': C++ copies a QV4::Compiler::TemplateObject whole."""
    return TemplateObject(self)

  @overload(THIS)
  def __eq__(self, other: TemplateObject) -> bool:
    """
    Calls Qt's 'bool QV4::Compiler::TemplateObject::operator==(const
    TemplateObject &other)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-templateobject.html#operator==

    Parameters
    ----------

    other : TemplateObject
      Passed on as a value: Qt reads the C++ QV4::Compiler::TemplateObject,
      which stays Python's own.
    """
    #  bool QV4::Compiler::TemplateObject::operator==(const TemplateObject
    #      &other)
    return self.uglySide.call(
        'ritual_ZN3QV48Compiler14TemplateObjecteqERKS1_',
        self._valueOf(other),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QV4::Compiler::TemplateObject::TemplateObject()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-templateobject.html#TemplateObject
    """
    #  QV4::Compiler::TemplateObject::TemplateObject()
    self._noteCreation(TemplateObject, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV48Compiler14TemplateObjectC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: TemplateObject) -> None:
    """
    Notes what was given, for Qt's
    'QV4::Compiler::TemplateObject::TemplateObject(const
    QV4::Compiler::TemplateObject &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-templateobject.html#TemplateObject

    Parameters
    ----------

    other : TemplateObject
      Passed on as a value: Qt reads the C++ QV4::Compiler::TemplateObject,
      which stays Python's own.
    """
    #  QV4::Compiler::TemplateObject::TemplateObject(const
    #      QV4::Compiler::TemplateObject &other)
    self._noteCreation(TemplateObject, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV48Compiler14TemplateObjectC1ERKS1_',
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


#  Qt's 'QList<QV4::Compiler::TemplateObject>': the list of
#  QV4::Compiler::TemplateObject, which 'QList[TemplateObject]' gives. It is
#  made here, so that there is one as soon as there can be a
#  QV4::Compiler::TemplateObject.
QList.createSpecialization(
    TemplateObject, 'value',
    make='ritual_list_make_QV4__Compiler__TemplateObject',
    add='ritual_list_add_QV4__Compiler__TemplateObject',
    size='ritual_list_size_QV4__Compiler__TemplateObject',
    at='ritual_list_at_QV4__Compiler__TemplateObject',
    drop='ritual_list_drop_QV4__Compiler__TemplateObject',
)
