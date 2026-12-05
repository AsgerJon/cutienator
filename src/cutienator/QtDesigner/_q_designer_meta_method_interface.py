"""
QDesignerMetaMethodInterface binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/abstractintrospection_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QDesignerMetaMethodInterface to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals
from ..QtCore import QStringList


class QDesignerMetaMethodInterface(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QDesignerMetaMethodInterface: a plain Python object
  standing in front of one C++ QDesignerMetaMethodInterface.

  What exists
  -----------

  Every function of Qt's QDesignerMetaMethodInterface that has a ritual and
  that Python can call so far, 8 names in all: 'access', 'methodType',
  'parameterNames', 'parameterTypes', 'signature', 'normalizedSignature',
  'tag', 'typeName'. It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDesignerMetaMethodInterface::~QDesignerMetaMethodInterface()': the
    destructor: Python never removes a C++ QDesignerMetaMethodInterface.

  What has no ritual
  ------------------

  4 of the 14 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ QDesignerMetaMethodInterface is created at the first use, not by
    'QDesignerMetaMethodInterface(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QDesignerMetaMethodInterface.
  """

  #  The enums Qt writes inside QDesignerMetaMethodInterface, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class Access(CuteNum):
    """
    The enum 'QDesignerMetaMethodInterface::Access' of Qt, with the 3 names
    Qt gives in it.
    """

    Private = Kee[int](0)
    Protected = Kee[int](1)
    Public = Kee[int](2)

  class MethodType(CuteNum):
    """
    The enum 'QDesignerMetaMethodInterface::MethodType' of Qt, with the 4
    names Qt gives in it.
    """

    Method = Kee[int](0)
    Signal = Kee[int](1)
    Slot = Kee[int](2)
    Constructor = Kee[int](3)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDesignerMetaMethodInterface'

  #  A C++ QDesignerMetaMethodInterface Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QDesignerMetaMethodInterface'

  #  The functions Qt calls itself that QDesignerMetaMethodInterface is the
  #  first to declare. A class of a program built on it can write one anew,
  #  and Qt then calls that. For each name: the key C++ knows the function
  #  by, what it gives, and what it takes.
  __virtual_functions__ = {
      'access': (
          ('_ZNK28QDesignerMetaMethodInterface6accessEv',
           ('int', 'enum', 'QtDesigner:QDesignerMetaMethodInterface.Access'),
           ()),
      ),
      'methodType': (
          ('_ZNK28QDesignerMetaMethodInterface10methodTypeEv',
           ('int', 'enum',
            'QtDesigner:QDesignerMetaMethodInterface.MethodType'),
           ()),
      ),
      'parameterNames': (
          ('_ZNK28QDesignerMetaMethodInterface14parameterNamesEv',
           ('address', 'list', 'QList|text'),
           ()),
      ),
      'parameterTypes': (
          ('_ZNK28QDesignerMetaMethodInterface14parameterTypesEv',
           ('address', 'list', 'QList|text'),
           ()),
      ),
      'signature': (
          ('_ZNK28QDesignerMetaMethodInterface9signatureEv',
           ('address', 'text', ''),
           ()),
      ),
      'normalizedSignature': (
          ('_ZNK28QDesignerMetaMethodInterface19normalizedSignatureEv',
           ('address', 'text', ''),
           ()),
      ),
      'tag': (
          ('_ZNK28QDesignerMetaMethodInterface3tagEv',
           ('address', 'text', ''),
           ()),
      ),
      'typeName': (
          ('_ZNK28QDesignerMetaMethodInterface8typeNameEv',
           ('address', 'text', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @abstract
  def access(self) -> Access:
    """
    Qt's 'Access QDesignerMetaMethodInterface::access() const', an abstract
    method: a class built on QDesignerMetaMethodInterface writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignermetamethodinterface.html#access

    Returns
    -------

    Access
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Access(number)' gives.
    """

  @abstract
  def methodType(self) -> MethodType:
    """
    Qt's 'MethodType QDesignerMetaMethodInterface::methodType() const', an
    abstract method: a class built on QDesignerMetaMethodInterface writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignermetamethodinterface.html#methodType

    Returns
    -------

    MethodType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'MethodType(number)'
      gives.
    """

  @abstract
  def parameterNames(self) -> QStringList:
    """
    Qt's 'QStringList QDesignerMetaMethodInterface::parameterNames() const',
    an abstract method: a class built on QDesignerMetaMethodInterface writes
    it, and Qt calls what it wrote. worktoy's '@abstract' makes no object of
    a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignermetamethodinterface.html#parameterNames

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """

  @abstract
  def parameterTypes(self) -> QStringList:
    """
    Qt's 'QStringList QDesignerMetaMethodInterface::parameterTypes() const',
    an abstract method: a class built on QDesignerMetaMethodInterface writes
    it, and Qt calls what it wrote. worktoy's '@abstract' makes no object of
    a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignermetamethodinterface.html#parameterTypes

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """

  @abstract
  def signature(self) -> str:
    """
    Qt's 'QString QDesignerMetaMethodInterface::signature() const', an
    abstract method: a class built on QDesignerMetaMethodInterface writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignermetamethodinterface.html#signature

    Returns
    -------

    str
      The text Qt gave back.
    """

  @abstract
  def normalizedSignature(self) -> str:
    """
    Qt's 'QString QDesignerMetaMethodInterface::normalizedSignature() const',
    an abstract method: a class built on QDesignerMetaMethodInterface writes
    it, and Qt calls what it wrote. worktoy's '@abstract' makes no object of
    a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignermetamethodinterface.html

    Returns
    -------

    str
      The text Qt gave back.
    """

  @abstract
  def tag(self) -> str:
    """
    Qt's 'QString QDesignerMetaMethodInterface::tag() const', an abstract
    method: a class built on QDesignerMetaMethodInterface writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignermetamethodinterface.html#tag

    Returns
    -------

    str
      The text Qt gave back.
    """

  @abstract
  def typeName(self) -> str:
    """
    Qt's 'QString QDesignerMetaMethodInterface::typeName() const', an
    abstract method: a class built on QDesignerMetaMethodInterface writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignermetamethodinterface.html#typeName

    Returns
    -------

    str
      The text Qt gave back.
    """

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

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QDesignerMetaMethodInterface::QDesignerMetaMethodInterface()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignermetamethodinterface.html
    """
    #  QDesignerMetaMethodInterface::QDesignerMetaMethodInterface()
    self._noteCreation(
        QDesignerMetaMethodInterface, lambda: Rituals.callFrom(
            'QtDesigner', 'ritual_ZN28QDesignerMetaMethodInterfaceC1Ev',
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
