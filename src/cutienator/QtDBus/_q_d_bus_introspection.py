"""
QDBusIntrospection binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDBus/6.12.0/QtDBus/private/qdbusintrospection_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QDBusIntrospection to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals
from ..QtCore import QSharedData, QStringList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QDBusIntrospection(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QDBusIntrospection: a plain Python object standing in
  front of one C++ QDBusIntrospection.

  C++ hands a QDBusIntrospection around as a copy, so every C++
  QDBusIntrospection behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QDBusIntrospection that has a ritual and that Python
  can call so far, 2 names in all: 'parseInterface', 'parseObject'. It can be
  made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Interfaces QDBusIntrospection::parseInterfaces(const QString &xml,
    DiagnosticsReporter *reporter)': gives a type Python has no way to take
    yet.
  - Qt's 'QDBusIntrospection::~QDBusIntrospection()': the destructor: Python
    removes its C++ QDBusIntrospection by it, and has no other use for it.

  What has no ritual
  ------------------

  1 of the 6 functions Qt declares: 1 not a gap.

  What to expect
  --------------

  - The C++ QDBusIntrospection is created at the first use, not by
    'QDBusIntrospection(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QDBusIntrospection back gives a copy the ritual made
    for Python, in a new cute QDBusIntrospection.
  - Each name of Qt's QDBusIntrospection that has no cute function yet,
    'parseInterfaces', holds a function that raises 'NotImplementedError',
    and its docstring says why.
  """

  #  The classes Qt writes inside QDBusIntrospection, each a class in here as
  #  in C++.

  class Annotation(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QDBusIntrospection::Annotation: a plain Python
    object standing in front of one C++ QDBusIntrospection::Annotation.

    C++ hands a QDBusIntrospection::Annotation around as a copy, so every C++
    QDBusIntrospection::Annotation behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QDBusIntrospection::Annotation that has a ritual
    and that Python can call so far, 1 name in all: '__eq__'. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QDBusIntrospection::Annotation that Python can read are attributes, 2 in
    all: 'name', 'value'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QDBusIntrospection::Annotation::~Annotation()': the destructor:
      Python removes its C++ QDBusIntrospection::Annotation by it, and has no
      other use for it.
    - Qt's 'reads the data member SourceLocation
      QDBusIntrospection::Annotation::location': names
      'QDBusIntrospection::SourceLocation', which stands beside this class
      inside 'QDBusIntrospection' and cannot be named from here.

    What to expect
    --------------

    - The C++ QDBusIntrospection::Annotation is created at the first use, not
      by 'QDBusIntrospection::Annotation(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QDBusIntrospection::Annotation back gives a copy
      the ritual made for Python, in a new cute
      QDBusIntrospection::Annotation.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QDBusIntrospection::Annotation'

    #  Qt's '~QDBusIntrospection::Annotation()'. Naming it makes this a value
    #  class: Python owns every C++ QDBusIntrospection::Annotation behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN18QDBusIntrospection10AnnotationD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QDBusIntrospection::Annotation, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    name = Field()
    value = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.GET
    def _getName(self) -> str:
      """
      Reads Qt's data member 'QString QDBusIntrospection::Annotation::name'.
      """
      #  reads the data member QString QDBusIntrospection::Annotation::name
      return self.uglySide.call(
          'ritual_get_18QDBusIntrospection10Annotation4name',
      )

    @value.GET
    def _getValue(self) -> str:
      """
      Reads Qt's data member 'QString QDBusIntrospection::Annotation::value'.
      """
      #  reads the data member QString QDBusIntrospection::Annotation::value
      return self.uglySide.call(
          'ritual_get_18QDBusIntrospection10Annotation5value',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.SET
    def _setName(self, value: str) -> None:
      """
      Writes Qt's data member 'QString QDBusIntrospection::Annotation::name'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('name', value, str)
      #  writes the data member QString QDBusIntrospection::Annotation::name
      self.uglySide.call(
          'ritual_set_18QDBusIntrospection10Annotation4name', value,
      )

    @value.SET
    def _setValue(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QDBusIntrospection::Annotation::value'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('value', value, str)
      #  writes the data member QString QDBusIntrospection::Annotation::value
      self.uglySide.call(
          'ritual_set_18QDBusIntrospection10Annotation5value', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Annotation:
      """
      Gives a new QDBusIntrospection::Annotation made by Qt's copy
      constructor: a C++ QDBusIntrospection::Annotation of its own, which
      Python owns, holding what this one holds.
      """
      return QDBusIntrospection.Annotation(self)

    def __deepcopy__(self, memo: dict) -> Annotation:
      """As '__copy__': C++ copies a QDBusIntrospection::Annotation whole."""
      return QDBusIntrospection.Annotation(self)

    @overload(THIS)
    def __eq__(self, other: QDBusIntrospection.Annotation) -> bool:
      """
      Calls Qt's 'bool QDBusIntrospection::Annotation::operator==(const
      Annotation &other) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qdbusintrospection-annotation.html#operator==

      Parameters
      ----------

      other : QDBusIntrospection.Annotation
        Passed on as a value: Qt reads the C++
        QDBusIntrospection::Annotation, which stays Python's own.
      """
      #  bool QDBusIntrospection::Annotation::operator==(const Annotation
      #      &other) const
      return self.uglySide.call(
          'ritual_ZNK18QDBusIntrospection10AnnotationeqERKS0_',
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

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QDBusIntrospection::Annotation::Annotation()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qdbusintrospection-annotation.html#Annotation
      """
      #  QDBusIntrospection::Annotation::Annotation()
      self._noteCreation(
          QDBusIntrospection.Annotation, lambda: Rituals.callFrom(
              'QtDBus', 'ritual_ZN18QDBusIntrospection10AnnotationC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QDBusIntrospection.Annotation) -> None:
      """
      Notes what was given, for Qt's
      'QDBusIntrospection::Annotation::Annotation(const
      QDBusIntrospection::Annotation &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qdbusintrospection-annotation.html#Annotation

      Parameters
      ----------

      other : QDBusIntrospection.Annotation
        Passed on as a value: Qt reads the C++
        QDBusIntrospection::Annotation, which stays Python's own.
      """
      #  QDBusIntrospection::Annotation::Annotation(const
      #      QDBusIntrospection::Annotation &other)
      self._noteCreation(
          QDBusIntrospection.Annotation, lambda: Rituals.callFrom(
              'QtDBus', 'ritual_ZN18QDBusIntrospection10AnnotationC1ERKS0_',
              self._valueOf(other),
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  class Argument(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QDBusIntrospection::Argument: a plain Python object
    standing in front of one C++ QDBusIntrospection::Argument.

    C++ hands a QDBusIntrospection::Argument around as a copy, so every C++
    QDBusIntrospection::Argument behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QDBusIntrospection::Argument that has a ritual and
    that Python can call so far, 1 name in all: '__eq__'. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QDBusIntrospection::Argument that Python can read are attributes, 2 in
    all: 'type', 'name'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QDBusIntrospection::Argument::~Argument()': the destructor:
      Python removes its C++ QDBusIntrospection::Argument by it, and has no
      other use for it.
    - Qt's 'reads the data member SourceLocation
      QDBusIntrospection::Argument::location': names
      'QDBusIntrospection::SourceLocation', which stands beside this class
      inside 'QDBusIntrospection' and cannot be named from here.

    What to expect
    --------------

    - The C++ QDBusIntrospection::Argument is created at the first use, not
      by 'QDBusIntrospection::Argument(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QDBusIntrospection::Argument back gives a copy the
      ritual made for Python, in a new cute QDBusIntrospection::Argument.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QDBusIntrospection::Argument'

    #  Qt's '~QDBusIntrospection::Argument()'. Naming it makes this a value
    #  class: Python owns every C++ QDBusIntrospection::Argument behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN18QDBusIntrospection8ArgumentD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QDBusIntrospection::Argument, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    type = Field()
    name = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @type.GET
    def _getType(self) -> str:
      """
      Reads Qt's data member 'QString QDBusIntrospection::Argument::type'.
      """
      #  reads the data member QString QDBusIntrospection::Argument::type
      return self.uglySide.call(
          'ritual_get_18QDBusIntrospection8Argument4type',
      )

    @name.GET
    def _getName(self) -> str:
      """
      Reads Qt's data member 'QString QDBusIntrospection::Argument::name'.
      """
      #  reads the data member QString QDBusIntrospection::Argument::name
      return self.uglySide.call(
          'ritual_get_18QDBusIntrospection8Argument4name',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @type.SET
    def _setType(self, value: str) -> None:
      """
      Writes Qt's data member 'QString QDBusIntrospection::Argument::type'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('type', value, str)
      #  writes the data member QString QDBusIntrospection::Argument::type
      self.uglySide.call(
          'ritual_set_18QDBusIntrospection8Argument4type', value,
      )

    @name.SET
    def _setName(self, value: str) -> None:
      """
      Writes Qt's data member 'QString QDBusIntrospection::Argument::name'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('name', value, str)
      #  writes the data member QString QDBusIntrospection::Argument::name
      self.uglySide.call(
          'ritual_set_18QDBusIntrospection8Argument4name', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Argument:
      """
      Gives a new QDBusIntrospection::Argument made by Qt's copy constructor:
      a C++ QDBusIntrospection::Argument of its own, which Python owns,
      holding what this one holds.
      """
      return QDBusIntrospection.Argument(self)

    def __deepcopy__(self, memo: dict) -> Argument:
      """As '__copy__': C++ copies a QDBusIntrospection::Argument whole."""
      return QDBusIntrospection.Argument(self)

    @overload(THIS)
    def __eq__(self, other: QDBusIntrospection.Argument) -> bool:
      """
      Calls Qt's 'bool QDBusIntrospection::Argument::operator==(const
      Argument &other) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qdbusintrospection-argument.html#operator==

      Parameters
      ----------

      other : QDBusIntrospection.Argument
        Passed on as a value: Qt reads the C++ QDBusIntrospection::Argument,
        which stays Python's own.
      """
      #  bool QDBusIntrospection::Argument::operator==(const Argument &other)
      #      const
      return self.uglySide.call(
          'ritual_ZNK18QDBusIntrospection8ArgumenteqERKS0_',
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

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QDBusIntrospection::Argument::Argument()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qdbusintrospection-argument.html#Argument
      """
      #  QDBusIntrospection::Argument::Argument()
      self._noteCreation(
          QDBusIntrospection.Argument, lambda: Rituals.callFrom(
              'QtDBus', 'ritual_ZN18QDBusIntrospection8ArgumentC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QDBusIntrospection.Argument) -> None:
      """
      Notes what was given, for Qt's
      'QDBusIntrospection::Argument::Argument(const
      QDBusIntrospection::Argument &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qdbusintrospection-argument.html#Argument

      Parameters
      ----------

      other : QDBusIntrospection.Argument
        Passed on as a value: Qt reads the C++ QDBusIntrospection::Argument,
        which stays Python's own.
      """
      #  QDBusIntrospection::Argument::Argument(const
      #      QDBusIntrospection::Argument &other)
      self._noteCreation(
          QDBusIntrospection.Argument, lambda: Rituals.callFrom(
              'QtDBus', 'ritual_ZN18QDBusIntrospection8ArgumentC1ERKS0_',
              self._valueOf(other),
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  class DiagnosticsReporter(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QDBusIntrospection::DiagnosticsReporter: a plain
    Python object standing in front of one C++
    QDBusIntrospection::DiagnosticsReporter.

    What exists
    -----------

    No function of Qt's QDBusIntrospection::DiagnosticsReporter yet. None can
    be made from Python: one comes out of a function of another class that
    gives one back.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QDBusIntrospection::DiagnosticsReporter::~DiagnosticsReporter()':
      the destructor: Python never removes a C++
      QDBusIntrospection::DiagnosticsReporter.

    What has no ritual
    ------------------

    7 of the 8 functions Qt declares: 4 forbidden; 2 takes any number of
    arguments; 1 the class is abstract, so C++ cannot make one, and the
    Cute++ class does not fill in every function it leaves open.

    What to expect
    --------------

    - The C++ QDBusIntrospection::DiagnosticsReporter is created at the first
      use, not by 'QDBusIntrospection::DiagnosticsReporter(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - Python never removes the C++ QDBusIntrospection::DiagnosticsReporter.
    - Each name of Qt's QDBusIntrospection::DiagnosticsReporter that has no
      cute function yet, '__init__', 'error', 'warning', holds a function
      that raises 'NotImplementedError', and its docstring says why.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QDBusIntrospection::DiagnosticsReporter'

    #  The functions Qt calls itself that
    #  QDBusIntrospection::DiagnosticsReporter is the first to declare and
    #  that cannot be handed to Python yet, each as Qt declares it. A class
    #  of a program that writes one of them anew is refused, since Qt would
    #  never call what it wrote; see 'CuteMixin._refuseLeftOut'.
    __virtual_left_out__ = {
        'warning': (
            'void QDBusIntrospection::DiagnosticsReporter::warning(const '
            'SourceLocation &, const char *, ...)',
        ),
        'error': (
            'void QDBusIntrospection::DiagnosticsReporter::error(const '
            'SourceLocation &, const char *, ...)',
        ),
    }

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    def __init__(*__, **_) -> Never:
      """
      Qt's 'QDBusIntrospection::DiagnosticsReporter::DiagnosticsReporter()':
      the class is abstract, so C++ cannot make one, and the Cute++ class
      does not fill in every function it leaves open.
      """
      raise NotImplementedError(
          "'QDBusIntrospection.DiagnosticsReporter.__init__' has no cute "
          "function yet. Qt's "
          "'QDBusIntrospection::DiagnosticsReporter::DiagnosticsReporter()':"
          " the class is abstract, so C++ cannot make one, and the Cute++ "
          "class does not fill in every function it leaves open.")

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    def error(*__, **_) -> Never:
      """
      Qt's 'void QDBusIntrospection::DiagnosticsReporter::error(const
      SourceLocation &location, const char *msg)': takes any number of
      arguments.
      """
      raise NotImplementedError(
          "'QDBusIntrospection.DiagnosticsReporter.error' has no cute "
          "function yet. Qt's 'void "
          "QDBusIntrospection::DiagnosticsReporter::error(const "
          "SourceLocation &location, const char *msg)': takes any number of "
          "arguments.")

    @staticmethod
    def warning(*__, **_) -> Never:
      """
      Qt's 'void QDBusIntrospection::DiagnosticsReporter::warning(const
      SourceLocation &location, const char *msg)': takes any number of
      arguments.
      """
      raise NotImplementedError(
          "'QDBusIntrospection.DiagnosticsReporter.warning' has no cute "
          "function yet. Qt's 'void "
          "QDBusIntrospection::DiagnosticsReporter::warning(const "
          "SourceLocation &location, const char *msg)': takes any number of "
          "arguments.")

  class Interface(QSharedData):
    """
    The cute side of Qt's QDBusIntrospection::Interface: a plain Python
    object standing in front of one C++ QDBusIntrospection::Interface.

    It is built on the cute 'QSharedData', as Qt's
    QDBusIntrospection::Interface is built on Qt's QSharedData, and has
    everything that class has.

    C++ hands a QDBusIntrospection::Interface around as a copy, so every C++
    QDBusIntrospection::Interface behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QDBusIntrospection::Interface that has a ritual
    and that Python can call so far, 1 name in all: '__eq__'. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QDBusIntrospection::Interface that Python can read are attributes, 2 in
    all: 'name', 'introspection'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QDBusIntrospection::Interface::~Interface()': the destructor:
      Python removes its C++ QDBusIntrospection::Interface by it, and has no
      other use for it.
    - Qt's 'reads the data member SourceLocation
      QDBusIntrospection::Interface::location': names
      'QDBusIntrospection::SourceLocation', which stands beside this class
      inside 'QDBusIntrospection' and cannot be named from here.

    What to expect
    --------------

    - The C++ QDBusIntrospection::Interface is created at the first use, not
      by 'QDBusIntrospection::Interface(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QDBusIntrospection::Interface back gives a copy the
      ritual made for Python, in a new cute QDBusIntrospection::Interface.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QDBusIntrospection::Interface'

    #  Qt's '~QDBusIntrospection::Interface()'. Naming it makes this a value
    #  class: Python owns every C++ QDBusIntrospection::Interface behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN18QDBusIntrospection9InterfaceD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QDBusIntrospection::Interface, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    name = Field()
    introspection = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.GET
    def _getName(self) -> str:
      """
      Reads Qt's data member 'QString QDBusIntrospection::Interface::name'.
      """
      #  reads the data member QString QDBusIntrospection::Interface::name
      return self.uglySide.call(
          'ritual_get_18QDBusIntrospection9Interface4name',
      )

    @introspection.GET
    def _getIntrospection(self) -> str:
      """
      Reads Qt's data member 'QString
      QDBusIntrospection::Interface::introspection'.
      """
      #  reads the data member QString
      #      QDBusIntrospection::Interface::introspection
      return self.uglySide.call(
          'ritual_get_18QDBusIntrospection9Interface13introspection',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.SET
    def _setName(self, value: str) -> None:
      """
      Writes Qt's data member 'QString QDBusIntrospection::Interface::name'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('name', value, str)
      #  writes the data member QString QDBusIntrospection::Interface::name
      self.uglySide.call(
          'ritual_set_18QDBusIntrospection9Interface4name', value,
      )

    @introspection.SET
    def _setIntrospection(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QDBusIntrospection::Interface::introspection'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('introspection', value, str)
      #  writes the data member QString
      #      QDBusIntrospection::Interface::introspection
      self.uglySide.call(
          'ritual_set_18QDBusIntrospection9Interface13introspection', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Interface:
      """
      Gives a new QDBusIntrospection::Interface made by Qt's copy
      constructor: a C++ QDBusIntrospection::Interface of its own, which
      Python owns, holding what this one holds.
      """
      return QDBusIntrospection.Interface(self)

    def __deepcopy__(self, memo: dict) -> Interface:
      """As '__copy__': C++ copies a QDBusIntrospection::Interface whole."""
      return QDBusIntrospection.Interface(self)

    @overload(THIS)
    def __eq__(self, other: QDBusIntrospection.Interface) -> bool:
      """
      Calls Qt's 'bool QDBusIntrospection::Interface::operator==(const
      Interface &other) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qdbusintrospection-interface.html#operator==

      Parameters
      ----------

      other : QDBusIntrospection.Interface
        Passed on as a value: Qt reads the C++ QDBusIntrospection::Interface,
        which stays Python's own.
      """
      #  bool QDBusIntrospection::Interface::operator==(const Interface
      #      &other) const
      return self.uglySide.call(
          'ritual_ZNK18QDBusIntrospection9InterfaceeqERKS0_',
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

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QDBusIntrospection::Interface::Interface()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qdbusintrospection-interface.html#Interface
      """
      #  QDBusIntrospection::Interface::Interface()
      self._noteCreation(
          QDBusIntrospection.Interface, lambda: Rituals.callFrom(
              'QtDBus', 'ritual_ZN18QDBusIntrospection9InterfaceC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QDBusIntrospection.Interface) -> None:
      """
      Notes what was given, for Qt's
      'QDBusIntrospection::Interface::Interface(const
      QDBusIntrospection::Interface &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qdbusintrospection-interface.html#Interface

      Parameters
      ----------

      other : QDBusIntrospection.Interface
        Passed on as a value: Qt reads the C++ QDBusIntrospection::Interface,
        which stays Python's own.
      """
      #  QDBusIntrospection::Interface::Interface(const
      #      QDBusIntrospection::Interface &other)
      self._noteCreation(
          QDBusIntrospection.Interface, lambda: Rituals.callFrom(
              'QtDBus', 'ritual_ZN18QDBusIntrospection9InterfaceC1ERKS0_',
              self._valueOf(other),
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  class Method(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QDBusIntrospection::Method: a plain Python object
    standing in front of one C++ QDBusIntrospection::Method.

    C++ hands a QDBusIntrospection::Method around as a copy, so every C++
    QDBusIntrospection::Method behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QDBusIntrospection::Method that has a ritual and
    that Python can call so far, 1 name in all: '__eq__'. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QDBusIntrospection::Method that Python can read are attributes, 1 in all:
    'name'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QDBusIntrospection::Method::~Method()': the destructor: Python
      removes its C++ QDBusIntrospection::Method by it, and has no other use
      for it.
    - Qt's 'reads the data member SourceLocation
      QDBusIntrospection::Method::location': names
      'QDBusIntrospection::SourceLocation', which stands beside this class
      inside 'QDBusIntrospection' and cannot be named from here.
    - Qt's 'reads the data member Arguments
      QDBusIntrospection::Method::inputArgs': a list of
      'QDBusIntrospection::Argument': names 'QDBusIntrospection::Argument',
      which stands beside this class inside 'QDBusIntrospection' and cannot
      be named from here.
    - Qt's 'reads the data member Arguments
      QDBusIntrospection::Method::outputArgs': a list of
      'QDBusIntrospection::Argument': names 'QDBusIntrospection::Argument',
      which stands beside this class inside 'QDBusIntrospection' and cannot
      be named from here.

    What to expect
    --------------

    - The C++ QDBusIntrospection::Method is created at the first use, not by
      'QDBusIntrospection::Method(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QDBusIntrospection::Method back gives a copy the
      ritual made for Python, in a new cute QDBusIntrospection::Method.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QDBusIntrospection::Method'

    #  Qt's '~QDBusIntrospection::Method()'. Naming it makes this a value
    #  class: Python owns every C++ QDBusIntrospection::Method behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN18QDBusIntrospection6MethodD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QDBusIntrospection::Method, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    name = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.GET
    def _getName(self) -> str:
      """
      Reads Qt's data member 'QString QDBusIntrospection::Method::name'.
      """
      #  reads the data member QString QDBusIntrospection::Method::name
      return self.uglySide.call(
          'ritual_get_18QDBusIntrospection6Method4name',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.SET
    def _setName(self, value: str) -> None:
      """
      Writes Qt's data member 'QString QDBusIntrospection::Method::name'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('name', value, str)
      #  writes the data member QString QDBusIntrospection::Method::name
      self.uglySide.call(
          'ritual_set_18QDBusIntrospection6Method4name', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Method:
      """
      Gives a new QDBusIntrospection::Method made by Qt's copy constructor: a
      C++ QDBusIntrospection::Method of its own, which Python owns, holding
      what this one holds.
      """
      return QDBusIntrospection.Method(self)

    def __deepcopy__(self, memo: dict) -> Method:
      """As '__copy__': C++ copies a QDBusIntrospection::Method whole."""
      return QDBusIntrospection.Method(self)

    @overload(THIS)
    def __eq__(self, other: QDBusIntrospection.Method) -> bool:
      """
      Calls Qt's 'bool QDBusIntrospection::Method::operator==(const Method
      &other) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qdbusintrospection-method.html#operator==

      Parameters
      ----------

      other : QDBusIntrospection.Method
        Passed on as a value: Qt reads the C++ QDBusIntrospection::Method,
        which stays Python's own.
      """
      #  bool QDBusIntrospection::Method::operator==(const Method &other)
      #      const
      return self.uglySide.call(
          'ritual_ZNK18QDBusIntrospection6MethodeqERKS0_',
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

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QDBusIntrospection::Method::Method()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qdbusintrospection-method.html#Method
      """
      #  QDBusIntrospection::Method::Method()
      self._noteCreation(QDBusIntrospection.Method, lambda: Rituals.callFrom(
          'QtDBus', 'ritual_ZN18QDBusIntrospection6MethodC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QDBusIntrospection.Method) -> None:
      """
      Notes what was given, for Qt's
      'QDBusIntrospection::Method::Method(const QDBusIntrospection::Method
      &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qdbusintrospection-method.html#Method

      Parameters
      ----------

      other : QDBusIntrospection.Method
        Passed on as a value: Qt reads the C++ QDBusIntrospection::Method,
        which stays Python's own.
      """
      #  QDBusIntrospection::Method::Method(const QDBusIntrospection::Method
      #      &other)
      self._noteCreation(QDBusIntrospection.Method, lambda: Rituals.callFrom(
          'QtDBus', 'ritual_ZN18QDBusIntrospection6MethodC1ERKS0_',
          self._valueOf(other),
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  class Object(QSharedData):
    """
    The cute side of Qt's QDBusIntrospection::Object: a plain Python object
    standing in front of one C++ QDBusIntrospection::Object.

    It is built on the cute 'QSharedData', as Qt's QDBusIntrospection::Object
    is built on Qt's QSharedData, and has everything that class has.

    C++ hands a QDBusIntrospection::Object around as a copy, so every C++
    QDBusIntrospection::Object behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QDBusIntrospection::Object yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QDBusIntrospection::Object that Python can read are attributes, 4 in all:
    'service', 'path', 'interfaces', 'childObjects'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QDBusIntrospection::Object::~Object()': the destructor: Python
      removes its C++ QDBusIntrospection::Object by it, and has no other use
      for it.
    - Qt's 'reads the data member SourceLocation
      QDBusIntrospection::Object::location': names
      'QDBusIntrospection::SourceLocation', which stands beside this class
      inside 'QDBusIntrospection' and cannot be named from here.

    What to expect
    --------------

    - The C++ QDBusIntrospection::Object is created at the first use, not by
      'QDBusIntrospection::Object(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QDBusIntrospection::Object back gives a copy the
      ritual made for Python, in a new cute QDBusIntrospection::Object.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QDBusIntrospection::Object'

    #  Qt's '~QDBusIntrospection::Object()'. Naming it makes this a value
    #  class: Python owns every C++ QDBusIntrospection::Object behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN18QDBusIntrospection6ObjectD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QDBusIntrospection::Object, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    service = Field()
    path = Field()
    interfaces = Field()
    childObjects = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @service.GET
    def _getService(self) -> str:
      """
      Reads Qt's data member 'QString QDBusIntrospection::Object::service'.
      """
      #  reads the data member QString QDBusIntrospection::Object::service
      return self.uglySide.call(
          'ritual_get_18QDBusIntrospection6Object7service',
      )

    @path.GET
    def _getPath(self) -> str:
      """
      Reads Qt's data member 'QString QDBusIntrospection::Object::path'.
      """
      #  reads the data member QString QDBusIntrospection::Object::path
      return self.uglySide.call(
          'ritual_get_18QDBusIntrospection6Object4path',
      )

    @interfaces.GET
    def _getInterfaces(self) -> QStringList:
      """
      Reads Qt's data member 'QStringList
      QDBusIntrospection::Object::interfaces' in place: what it gives stands
      for the member itself, and a change made through it changes this
      QDBusIntrospection::Object. It keeps this object alive while it is
      held.
      """
      #  reads the data member QStringList
      #      QDBusIntrospection::Object::interfaces
      address = self.uglySide.call(
          'ritual_get_18QDBusIntrospection6Object10interfaces',
      )
      return QStringList._cuteInside(address, self)

    @childObjects.GET
    def _getChildObjects(self) -> QStringList:
      """
      Reads Qt's data member 'QStringList
      QDBusIntrospection::Object::childObjects' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QDBusIntrospection::Object. It keeps this object alive while it is
      held.
      """
      #  reads the data member QStringList
      #      QDBusIntrospection::Object::childObjects
      address = self.uglySide.call(
          'ritual_get_18QDBusIntrospection6Object12childObjects',
      )
      return QStringList._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @service.SET
    def _setService(self, value: str) -> None:
      """
      Writes Qt's data member 'QString QDBusIntrospection::Object::service'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('service', value, str)
      #  writes the data member QString QDBusIntrospection::Object::service
      self.uglySide.call(
          'ritual_set_18QDBusIntrospection6Object7service', value,
      )

    @path.SET
    def _setPath(self, value: str) -> None:
      """
      Writes Qt's data member 'QString QDBusIntrospection::Object::path'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('path', value, str)
      #  writes the data member QString QDBusIntrospection::Object::path
      self.uglySide.call(
          'ritual_set_18QDBusIntrospection6Object4path', value,
      )

    @interfaces.SET
    def _setInterfaces(self, value: QStringList) -> None:
      """
      Writes Qt's data member 'QStringList
      QDBusIntrospection::Object::interfaces'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if isinstance(value, (list, tuple)):
        value = QStringList(value)
      if not isinstance(value, QStringList):
        raise TypeException('interfaces', value, QStringList)
      #  writes the data member QStringList
      #      QDBusIntrospection::Object::interfaces
      self.uglySide.call(
          'ritual_set_18QDBusIntrospection6Object10interfaces',
          self._valueOf(value),
      )

    @childObjects.SET
    def _setChildObjects(self, value: QStringList) -> None:
      """
      Writes Qt's data member 'QStringList
      QDBusIntrospection::Object::childObjects'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if isinstance(value, (list, tuple)):
        value = QStringList(value)
      if not isinstance(value, QStringList):
        raise TypeException('childObjects', value, QStringList)
      #  writes the data member QStringList
      #      QDBusIntrospection::Object::childObjects
      self.uglySide.call(
          'ritual_set_18QDBusIntrospection6Object12childObjects',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Object:
      """
      Gives a new QDBusIntrospection::Object made by Qt's copy constructor: a
      C++ QDBusIntrospection::Object of its own, which Python owns, holding
      what this one holds.
      """
      return QDBusIntrospection.Object(self)

    def __deepcopy__(self, memo: dict) -> Object:
      """As '__copy__': C++ copies a QDBusIntrospection::Object whole."""
      return QDBusIntrospection.Object(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QDBusIntrospection::Object::Object()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qdbusintrospection-object.html#Object
      """
      #  QDBusIntrospection::Object::Object()
      self._noteCreation(QDBusIntrospection.Object, lambda: Rituals.callFrom(
          'QtDBus', 'ritual_ZN18QDBusIntrospection6ObjectC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QDBusIntrospection.Object) -> None:
      """
      Notes what was given, for Qt's
      'QDBusIntrospection::Object::Object(const QDBusIntrospection::Object
      &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qdbusintrospection-object.html#Object

      Parameters
      ----------

      other : QDBusIntrospection.Object
        Passed on as a value: Qt reads the C++ QDBusIntrospection::Object,
        which stays Python's own.
      """
      #  QDBusIntrospection::Object::Object(const QDBusIntrospection::Object
      #      &other)
      self._noteCreation(QDBusIntrospection.Object, lambda: Rituals.callFrom(
          'QtDBus', 'ritual_ZN18QDBusIntrospection6ObjectC1ERKS0_',
          self._valueOf(other),
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  class Property(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QDBusIntrospection::Property: a plain Python object
    standing in front of one C++ QDBusIntrospection::Property.

    C++ hands a QDBusIntrospection::Property around as a copy, so every C++
    QDBusIntrospection::Property behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QDBusIntrospection::Property that has a ritual and
    that Python can call so far, 1 name in all: '__eq__'. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QDBusIntrospection::Property that Python can read are attributes, 3 in
    all: 'name', 'type', 'access'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QDBusIntrospection::Property::~Property()': the destructor:
      Python removes its C++ QDBusIntrospection::Property by it, and has no
      other use for it.
    - Qt's 'reads the data member SourceLocation
      QDBusIntrospection::Property::location': names
      'QDBusIntrospection::SourceLocation', which stands beside this class
      inside 'QDBusIntrospection' and cannot be named from here.

    What to expect
    --------------

    - The C++ QDBusIntrospection::Property is created at the first use, not
      by 'QDBusIntrospection::Property(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QDBusIntrospection::Property back gives a copy the
      ritual made for Python, in a new cute QDBusIntrospection::Property.
    """

    #  The enums Qt writes inside QDBusIntrospection::Property, each a class
    #  in here as in C++, and the names Qt has for the combinations of its
    #  flags enums.

    class Access(CuteNum):
      """
      The enum 'QDBusIntrospection::Property::Access' of Qt, with the 3 names
      Qt gives in it.
      """

      Read = Kee[int](0)
      Write = Kee[int](1)
      ReadWrite = Kee[int](2)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QDBusIntrospection::Property'

    #  Qt's '~QDBusIntrospection::Property()'. Naming it makes this a value
    #  class: Python owns every C++ QDBusIntrospection::Property behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN18QDBusIntrospection8PropertyD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QDBusIntrospection::Property, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    name = Field()
    type = Field()
    access = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.GET
    def _getName(self) -> str:
      """
      Reads Qt's data member 'QString QDBusIntrospection::Property::name'.
      """
      #  reads the data member QString QDBusIntrospection::Property::name
      return self.uglySide.call(
          'ritual_get_18QDBusIntrospection8Property4name',
      )

    @type.GET
    def _getType(self) -> str:
      """
      Reads Qt's data member 'QString QDBusIntrospection::Property::type'.
      """
      #  reads the data member QString QDBusIntrospection::Property::type
      return self.uglySide.call(
          'ritual_get_18QDBusIntrospection8Property4type',
      )

    @access.GET
    def _getAccess(self) -> Access:
      """
      Reads Qt's data member 'QDBusIntrospection::Property::Access
      QDBusIntrospection::Property::access'.
      """
      #  reads the data member Access QDBusIntrospection::Property::access
      return QDBusIntrospection.Property.Access(self.uglySide.call(
          'ritual_get_18QDBusIntrospection8Property6access',
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.SET
    def _setName(self, value: str) -> None:
      """
      Writes Qt's data member 'QString QDBusIntrospection::Property::name'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('name', value, str)
      #  writes the data member QString QDBusIntrospection::Property::name
      self.uglySide.call(
          'ritual_set_18QDBusIntrospection8Property4name', value,
      )

    @type.SET
    def _setType(self, value: str) -> None:
      """
      Writes Qt's data member 'QString QDBusIntrospection::Property::type'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('type', value, str)
      #  writes the data member QString QDBusIntrospection::Property::type
      self.uglySide.call(
          'ritual_set_18QDBusIntrospection8Property4type', value,
      )

    @access.SET
    def _setAccess(self, value: Access) -> None:
      """
      Writes Qt's data member 'QDBusIntrospection::Property::Access
      QDBusIntrospection::Property::access'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, QDBusIntrospection.Property.Access):
        raise TypeException(
            'access', value, QDBusIntrospection.Property.Access)
      #  writes the data member Access QDBusIntrospection::Property::access
      self.uglySide.call(
          'ritual_set_18QDBusIntrospection8Property6access', value.value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Property:
      """
      Gives a new QDBusIntrospection::Property made by Qt's copy constructor:
      a C++ QDBusIntrospection::Property of its own, which Python owns,
      holding what this one holds.
      """
      return QDBusIntrospection.Property(self)

    def __deepcopy__(self, memo: dict) -> Property:
      """As '__copy__': C++ copies a QDBusIntrospection::Property whole."""
      return QDBusIntrospection.Property(self)

    @overload(THIS)
    def __eq__(self, other: QDBusIntrospection.Property) -> bool:
      """
      Calls Qt's 'bool QDBusIntrospection::Property::operator==(const
      Property &other) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qdbusintrospection-property.html#operator==

      Parameters
      ----------

      other : QDBusIntrospection.Property
        Passed on as a value: Qt reads the C++ QDBusIntrospection::Property,
        which stays Python's own.
      """
      #  bool QDBusIntrospection::Property::operator==(const Property &other)
      #      const
      return self.uglySide.call(
          'ritual_ZNK18QDBusIntrospection8PropertyeqERKS0_',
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

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QDBusIntrospection::Property::Property()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qdbusintrospection-property.html#Property
      """
      #  QDBusIntrospection::Property::Property()
      self._noteCreation(
          QDBusIntrospection.Property, lambda: Rituals.callFrom(
              'QtDBus', 'ritual_ZN18QDBusIntrospection8PropertyC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QDBusIntrospection.Property) -> None:
      """
      Notes what was given, for Qt's
      'QDBusIntrospection::Property::Property(const
      QDBusIntrospection::Property &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qdbusintrospection-property.html#Property

      Parameters
      ----------

      other : QDBusIntrospection.Property
        Passed on as a value: Qt reads the C++ QDBusIntrospection::Property,
        which stays Python's own.
      """
      #  QDBusIntrospection::Property::Property(const
      #      QDBusIntrospection::Property &other)
      self._noteCreation(
          QDBusIntrospection.Property, lambda: Rituals.callFrom(
              'QtDBus', 'ritual_ZN18QDBusIntrospection8PropertyC1ERKS0_',
              self._valueOf(other),
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  class Signal(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QDBusIntrospection::Signal: a plain Python object
    standing in front of one C++ QDBusIntrospection::Signal.

    C++ hands a QDBusIntrospection::Signal around as a copy, so every C++
    QDBusIntrospection::Signal behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QDBusIntrospection::Signal that has a ritual and
    that Python can call so far, 1 name in all: '__eq__'. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QDBusIntrospection::Signal that Python can read are attributes, 1 in all:
    'name'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QDBusIntrospection::Signal::~Signal()': the destructor: Python
      removes its C++ QDBusIntrospection::Signal by it, and has no other use
      for it.
    - Qt's 'reads the data member SourceLocation
      QDBusIntrospection::Signal::location': names
      'QDBusIntrospection::SourceLocation', which stands beside this class
      inside 'QDBusIntrospection' and cannot be named from here.
    - Qt's 'reads the data member Arguments
      QDBusIntrospection::Signal::outputArgs': a list of
      'QDBusIntrospection::Argument': names 'QDBusIntrospection::Argument',
      which stands beside this class inside 'QDBusIntrospection' and cannot
      be named from here.

    What to expect
    --------------

    - The C++ QDBusIntrospection::Signal is created at the first use, not by
      'QDBusIntrospection::Signal(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QDBusIntrospection::Signal back gives a copy the
      ritual made for Python, in a new cute QDBusIntrospection::Signal.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QDBusIntrospection::Signal'

    #  Qt's '~QDBusIntrospection::Signal()'. Naming it makes this a value
    #  class: Python owns every C++ QDBusIntrospection::Signal behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN18QDBusIntrospection6SignalD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QDBusIntrospection::Signal, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    name = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.GET
    def _getName(self) -> str:
      """
      Reads Qt's data member 'QString QDBusIntrospection::Signal::name'.
      """
      #  reads the data member QString QDBusIntrospection::Signal::name
      return self.uglySide.call(
          'ritual_get_18QDBusIntrospection6Signal4name',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.SET
    def _setName(self, value: str) -> None:
      """
      Writes Qt's data member 'QString QDBusIntrospection::Signal::name'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('name', value, str)
      #  writes the data member QString QDBusIntrospection::Signal::name
      self.uglySide.call(
          'ritual_set_18QDBusIntrospection6Signal4name', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Signal:
      """
      Gives a new QDBusIntrospection::Signal made by Qt's copy constructor: a
      C++ QDBusIntrospection::Signal of its own, which Python owns, holding
      what this one holds.
      """
      return QDBusIntrospection.Signal(self)

    def __deepcopy__(self, memo: dict) -> Signal:
      """As '__copy__': C++ copies a QDBusIntrospection::Signal whole."""
      return QDBusIntrospection.Signal(self)

    @overload(THIS)
    def __eq__(self, other: QDBusIntrospection.Signal) -> bool:
      """
      Calls Qt's 'bool QDBusIntrospection::Signal::operator==(const Signal
      &other) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qdbusintrospection-signal.html#operator==

      Parameters
      ----------

      other : QDBusIntrospection.Signal
        Passed on as a value: Qt reads the C++ QDBusIntrospection::Signal,
        which stays Python's own.
      """
      #  bool QDBusIntrospection::Signal::operator==(const Signal &other)
      #      const
      return self.uglySide.call(
          'ritual_ZNK18QDBusIntrospection6SignaleqERKS0_',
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

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QDBusIntrospection::Signal::Signal()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qdbusintrospection-signal.html#Signal
      """
      #  QDBusIntrospection::Signal::Signal()
      self._noteCreation(QDBusIntrospection.Signal, lambda: Rituals.callFrom(
          'QtDBus', 'ritual_ZN18QDBusIntrospection6SignalC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QDBusIntrospection.Signal) -> None:
      """
      Notes what was given, for Qt's
      'QDBusIntrospection::Signal::Signal(const QDBusIntrospection::Signal
      &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qdbusintrospection-signal.html#Signal

      Parameters
      ----------

      other : QDBusIntrospection.Signal
        Passed on as a value: Qt reads the C++ QDBusIntrospection::Signal,
        which stays Python's own.
      """
      #  QDBusIntrospection::Signal::Signal(const QDBusIntrospection::Signal
      #      &other)
      self._noteCreation(QDBusIntrospection.Signal, lambda: Rituals.callFrom(
          'QtDBus', 'ritual_ZN18QDBusIntrospection6SignalC1ERKS0_',
          self._valueOf(other),
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  class SourceLocation(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QDBusIntrospection::SourceLocation: a plain Python
    object standing in front of one C++ QDBusIntrospection::SourceLocation.

    C++ hands a QDBusIntrospection::SourceLocation around as a copy, so every
    C++ QDBusIntrospection::SourceLocation behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QDBusIntrospection::SourceLocation yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QDBusIntrospection::SourceLocation that Python can read are attributes, 2
    in all: 'lineNumber', 'columnNumber'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QDBusIntrospection::SourceLocation::~SourceLocation()': the
      destructor: Python removes its C++ QDBusIntrospection::SourceLocation
      by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QDBusIntrospection::SourceLocation is created at the first use,
      not by 'QDBusIntrospection::SourceLocation(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QDBusIntrospection::SourceLocation back gives a
      copy the ritual made for Python, in a new cute
      QDBusIntrospection::SourceLocation.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QDBusIntrospection::SourceLocation'

    #  Qt's '~QDBusIntrospection::SourceLocation()'. Naming it makes this a
    #  value class: Python owns every C++ QDBusIntrospection::SourceLocation
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN18QDBusIntrospection14SourceLocationD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QDBusIntrospection::SourceLocation, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    lineNumber = Field()
    columnNumber = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @lineNumber.GET
    def _getLineNumber(self) -> int:
      """
      Reads Qt's data member 'qint64
      QDBusIntrospection::SourceLocation::lineNumber'.
      """
      #  reads the data member qint64
      #      QDBusIntrospection::SourceLocation::lineNumber
      return self.uglySide.call(
          'ritual_get_18QDBusIntrospection14SourceLocation10lineNumber',
      )

    @columnNumber.GET
    def _getColumnNumber(self) -> int:
      """
      Reads Qt's data member 'qint64
      QDBusIntrospection::SourceLocation::columnNumber'.
      """
      #  reads the data member qint64
      #      QDBusIntrospection::SourceLocation::columnNumber
      return self.uglySide.call(
          'ritual_get_18QDBusIntrospection14SourceLocation12columnNumber',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @lineNumber.SET
    def _setLineNumber(self, value: int) -> None:
      """
      Writes Qt's data member 'qint64
      QDBusIntrospection::SourceLocation::lineNumber'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('lineNumber', value, int)
      #  writes the data member qint64
      #      QDBusIntrospection::SourceLocation::lineNumber
      self.uglySide.call(
          'ritual_set_18QDBusIntrospection14SourceLocation10lineNumber',
          value,
      )

    @columnNumber.SET
    def _setColumnNumber(self, value: int) -> None:
      """
      Writes Qt's data member 'qint64
      QDBusIntrospection::SourceLocation::columnNumber'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('columnNumber', value, int)
      #  writes the data member qint64
      #      QDBusIntrospection::SourceLocation::columnNumber
      self.uglySide.call(
          'ritual_set_18QDBusIntrospection14SourceLocation12columnNumber',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> SourceLocation:
      """
      Gives a new QDBusIntrospection::SourceLocation made by Qt's copy
      constructor: a C++ QDBusIntrospection::SourceLocation of its own, which
      Python owns, holding what this one holds.
      """
      return QDBusIntrospection.SourceLocation(self)

    def __deepcopy__(self, memo: dict) -> SourceLocation:
      """As '__copy__': C++ copies a QDBusIntrospection::SourceLocation whole."""
      return QDBusIntrospection.SourceLocation(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QDBusIntrospection::SourceLocation::SourceLocation()', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qdbusintrospection-sourcelocation.html
      """
      #  QDBusIntrospection::SourceLocation::SourceLocation()
      self._noteCreation(
          QDBusIntrospection.SourceLocation, lambda: Rituals.callFrom(
              'QtDBus', 'ritual_ZN18QDBusIntrospection14SourceLocationC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QDBusIntrospection.SourceLocation) -> None:
      """
      Notes what was given, for Qt's
      'QDBusIntrospection::SourceLocation::SourceLocation(const
      QDBusIntrospection::SourceLocation &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qdbusintrospection-sourcelocation.html

      Parameters
      ----------

      other : QDBusIntrospection.SourceLocation
        Passed on as a value: Qt reads the C++
        QDBusIntrospection::SourceLocation, which stays Python's own.
      """
      #  QDBusIntrospection::SourceLocation::SourceLocation(const
      #      QDBusIntrospection::SourceLocation &other)
      self._noteCreation(
          QDBusIntrospection.SourceLocation, lambda: Rituals.callFrom(
              'QtDBus',
              'ritual_ZN18QDBusIntrospection14SourceLocationC1ERKS0_',
              self._valueOf(other),
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(str, DiagnosticsReporter)
  @overload(str, NoneType)
  def parseInterface(
      xml: str,
      reporter: Optional[DiagnosticsReporter] = None,
  ) -> Interface:
    """
    Calls Qt's 'Interface QDBusIntrospection::parseInterface(const QString
    &xml, DiagnosticsReporter *reporter)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbusintrospection.html#parseInterface

    Parameters
    ----------

    xml : str
      Passed on as it is: a QString is made of it for the call.

    reporter : Optional[DiagnosticsReporter]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    Returns
    -------

    Interface
      A new cute QDBusIntrospection::Interface around the copy Qt gave back.
      Python owns it.
    """
    #  Interface QDBusIntrospection::parseInterface(const QString &xml,
    #      DiagnosticsReporter *reporter)
    address = Rituals.callFrom(
        'QtDBus',
        'ritual_ZN18QDBusIntrospection14parseInterfaceERK7QStringPNS_19Diag'
        'nosticsReporterE',
        xml, CuteMixin._addressOf(reporter),
    )
    return QDBusIntrospection.Interface._cuteOwning(address)

  @staticmethod
  @overload(str)
  @overload(str, str)
  @overload(str, str, str)
  @overload(str, str, str, DiagnosticsReporter)
  @overload(str, str, str, NoneType)
  def parseObject(
      xml: str,
      service: str = '',
      path: str = '',
      reporter: Optional[DiagnosticsReporter] = None,
  ) -> Object:
    """
    Calls Qt's 'Object QDBusIntrospection::parseObject(const QString &xml,
    const QString &service, const QString &path, DiagnosticsReporter
    *reporter)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbusintrospection.html#parseObject

    Parameters
    ----------

    xml : str
      Passed on as it is: a QString is made of it for the call.

    service : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.

    path : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.

    reporter : Optional[DiagnosticsReporter]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    Returns
    -------

    Object
      A new cute QDBusIntrospection::Object around the copy Qt gave back.
      Python owns it.
    """
    #  Object QDBusIntrospection::parseObject(const QString &xml, const
    #      QString &service, const QString &path, DiagnosticsReporter
    #      *reporter)
    address = Rituals.callFrom(
        'QtDBus',
        'ritual_ZN18QDBusIntrospection11parseObjectERK7QStringS2_S2_PNS_19D'
        'iagnosticsReporterE',
        xml, service, path, CuteMixin._addressOf(reporter),
    )
    return QDBusIntrospection.Object._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDBusIntrospection'

  #  Qt's '~QDBusIntrospection()'. Naming it makes this a value class: Python
  #  owns every C++ QDBusIntrospection behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18QDBusIntrospectionD1Ev'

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

  def __copy__(self) -> QDBusIntrospection:
    """
    Gives a new QDBusIntrospection made by Qt's copy constructor: a C++
    QDBusIntrospection of its own, which Python owns, holding what this one
    holds.
    """
    return QDBusIntrospection(self)

  def __deepcopy__(self, memo: dict) -> QDBusIntrospection:
    """As '__copy__': C++ copies a QDBusIntrospection whole."""
    return QDBusIntrospection(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QDBusIntrospection) -> None:
    """
    Notes what was given, for Qt's
    'QDBusIntrospection::QDBusIntrospection(const QDBusIntrospection
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbusintrospection.html#QDBusIntrospection

    Parameters
    ----------

    other : QDBusIntrospection
      Passed on as a value: Qt reads the C++ QDBusIntrospection, which stays
      Python's own.
    """
    #  QDBusIntrospection::QDBusIntrospection(const QDBusIntrospection
    #      &other)
    self._noteCreation(QDBusIntrospection, lambda: Rituals.callFrom(
        'QtDBus', 'ritual_ZN18QDBusIntrospectionC1ERKS_',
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

  @staticmethod
  def parseInterfaces(*__, **_) -> Never:
    """
    Qt's 'Interfaces QDBusIntrospection::parseInterfaces(const QString &xml,
    DiagnosticsReporter *reporter)': gives a type Python has no way to take
    yet.
    """
    raise NotImplementedError(
        "'QDBusIntrospection.parseInterfaces' has no cute function yet. "
        "Qt's 'Interfaces QDBusIntrospection::parseInterfaces(const QString "
        "&xml, DiagnosticsReporter *reporter)': gives a type Python has no "
        "way to take yet.")
