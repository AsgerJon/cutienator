"""
QQmlJSMetaPropertyBinding binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljsmetatypes_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQmlJSMetaPropertyBinding to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList, QMultiHash
from ..QtQml import QQmlJS
from . import QQmlSA, ScriptBindingValueType, QQmlJSMetaMethod

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never

  from ..QtQml import QQmlTranslation
  from . import QQmlJSMetaProperty
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQmlJSMetaProperty = WAIT['QQmlJSMetaProperty']


class QQmlJSMetaPropertyBinding(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlJSMetaPropertyBinding: a plain Python object
  standing in front of one C++ QQmlJSMetaPropertyBinding.

  C++ hands a QQmlJSMetaPropertyBinding around as a copy, so every C++
  QQmlJSMetaPropertyBinding behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQmlJSMetaPropertyBinding that has a ritual and that
  Python can call so far, 32 names in all: 'ensureSetBindingTypeOnce',
  'isLiteralBinding', 'setPropertyName', 'propertyName', 'sourceLocation',
  'bindingType', 'isValid', 'setStringLiteral', 'setScriptBinding',
  'setBoolLiteral', 'setNullLiteral', 'setNumberLiteral', 'setRegexpLiteral',
  'setTranslation', 'setTranslationId', 'boolValue', 'numberValue',
  'stringValue', 'regExpValue', 'translationDataValue', 'scriptIndex',
  'scriptKind', 'scriptValueType', 'objectTypeName', 'interceptorTypeName',
  'valueSourceTypeName', 'hasLiteral', 'hasObject', 'hasInterceptor',
  'hasValueSource', '__eq__', '__ne__'. It can be made from Python, in 5
  ways; see '__init__'. The data members of Qt's QQmlJSMetaPropertyBinding
  that Python can read are attributes, 2 in all: 'm_sourceLocation',
  'm_propertyName'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QQmlJSMetaPropertyBinding::setGroupBinding(const
    QSharedPointer<const QQmlJSScope> &groupScope)': names
    'QSharedPointer<const QQmlJSScope>', which has no cute class yet.
  - Qt's 'void QQmlJSMetaPropertyBinding::setAttachedBinding(const
    QSharedPointer<const QQmlJSScope> &attachingScope)': names
    'QSharedPointer<const QQmlJSScope>', which has no cute class yet.
  - Qt's 'void QQmlJSMetaPropertyBinding::setObject(const QString &typeName,
    const QSharedPointer<const QQmlJSScope> &type)': names
    'QSharedPointer<const QQmlJSScope>', which has no cute class yet.
  - Qt's 'void QQmlJSMetaPropertyBinding::setInterceptor(const QString
    &typeName, const QSharedPointer<const QQmlJSScope> &type)': names
    'QSharedPointer<const QQmlJSScope>', which has no cute class yet.
  - Qt's 'void QQmlJSMetaPropertyBinding::setValueSource(const QString
    &typeName, const QSharedPointer<const QQmlJSScope> &type)': names
    'QSharedPointer<const QQmlJSScope>', which has no cute class yet.
  - Qt's 'QSharedPointer<const QQmlJSScope>
    QQmlJSMetaPropertyBinding::literalType(const QQmlJSTypeResolver
    *resolver) const': gives a type Python has no way to take yet.
  - Qt's 'QSharedPointer<const QQmlJSScope>
    QQmlJSMetaPropertyBinding::objectType() const': gives a type Python has
    no way to take yet.
  - Qt's 'QSharedPointer<const QQmlJSScope>
    QQmlJSMetaPropertyBinding::interceptorType() const': gives a type Python
    has no way to take yet.
  - Qt's 'QSharedPointer<const QQmlJSScope>
    QQmlJSMetaPropertyBinding::valueSourceType() const': gives a type Python
    has no way to take yet.
  - Qt's 'QSharedPointer<const QQmlJSScope>
    QQmlJSMetaPropertyBinding::groupType() const': gives a type Python has no
    way to take yet.
  - Qt's 'QSharedPointer<const QQmlJSScope>
    QQmlJSMetaPropertyBinding::attachedType() const': gives a type Python has
    no way to take yet.
  - Qt's 'QQmlJSMetaPropertyBinding::~QQmlJSMetaPropertyBinding()': the
    destructor: Python removes its C++ QQmlJSMetaPropertyBinding by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QQmlJSMetaPropertyBinding is created at the first use, not by
    'QQmlJSMetaPropertyBinding(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlJSMetaPropertyBinding back gives a copy the
    ritual made for Python, in a new cute QQmlJSMetaPropertyBinding.
  - Each name of Qt's QQmlJSMetaPropertyBinding that has no cute function
    yet, 'attachedType', 'groupType', 'interceptorType', 'literalType',
    'objectType', 'setAttachedBinding', 'setGroupBinding', 'setInterceptor',
    'setObject', 'setValueSource', 'valueSourceType', holds a function that
    raises 'NotImplementedError', and its docstring says why.
  - Qt's QQmlJSMetaPropertyBinding has static functions beside functions of
    the object at 'isLiteralBinding'. Through an object, as in C++, a call
    only a static function takes is handed to it, through the class.
  """

  #  The classes Qt writes inside QQmlJSMetaPropertyBinding, each a class in
  #  here as in C++.

  class Content(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQmlJSMetaPropertyBinding::Content: a plain Python
    object standing in front of one C++ QQmlJSMetaPropertyBinding::Content.

    C++ hands a QQmlJSMetaPropertyBinding::Content around as a copy, so every
    C++ QQmlJSMetaPropertyBinding::Content behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QQmlJSMetaPropertyBinding::Content yet. It can be
    made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQmlJSMetaPropertyBinding::Content::~Content()': the destructor:
      Python removes its C++ QQmlJSMetaPropertyBinding::Content by it, and
      has no other use for it.

    What to expect
    --------------

    - The C++ QQmlJSMetaPropertyBinding::Content is created at the first use,
      not by 'QQmlJSMetaPropertyBinding::Content(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQmlJSMetaPropertyBinding::Content back gives a
      copy the ritual made for Python, in a new cute
      QQmlJSMetaPropertyBinding::Content.
    """

    #  The classes Qt writes inside QQmlJSMetaPropertyBinding::Content, each
    #  a class in here as in C++.

    class AttachedProperty(CuteMixin, metaclass=MetaCute):
      """
      The cute side of Qt's
      QQmlJSMetaPropertyBinding::Content::AttachedProperty: a plain Python
      object standing in front of one C++
      QQmlJSMetaPropertyBinding::Content::AttachedProperty.

      C++ hands a QQmlJSMetaPropertyBinding::Content::AttachedProperty around
      as a copy, so every C++
      QQmlJSMetaPropertyBinding::Content::AttachedProperty behind a cute one
      is Python's own: it is removed, by the ritual named in
      '__delete_ritual__', when the cute object goes.

      What exists
      -----------

      Every function of Qt's
      QQmlJSMetaPropertyBinding::Content::AttachedProperty that has a ritual
      and that Python can call so far, 2 names in all: '__eq__', '__ne__'. It
      can be made from Python, in 2 ways; see '__init__'.

      What has a ritual and is left out, and why
      ------------------------------------------

      - Qt's 'QQmlJSMetaPropertyBinding::Content::AttachedProperty::
        ~AttachedProperty()': the destructor: Python removes its C++
        QQmlJSMetaPropertyBinding::Content::AttachedProperty by it, and has
        no other use for it.

      What to expect
      --------------

      - The C++ QQmlJSMetaPropertyBinding::Content::AttachedProperty is
        created at the first use, not by
        'QQmlJSMetaPropertyBinding::Content::AttachedProperty(...)'.
      - A wrong argument is refused in Python, with 'DispatchException', and
        never reaches C++.
      - None is taken wherever Qt takes an object by its address, or text as
        C has it, and is passed on as nothing. Whether Qt can do with nothing
        there is as in C++.
      - A function giving a
        QQmlJSMetaPropertyBinding::Content::AttachedProperty back gives a
        copy the ritual made for Python, in a new cute
        QQmlJSMetaPropertyBinding::Content::AttachedProperty.
      """

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      #  Class Variables
      #  The class of Qt this class stands for.
      __qt_class__ = 'QQmlJSMetaPropertyBinding::Content::AttachedProperty'

      #  Qt's '~QQmlJSMetaPropertyBinding::Content::AttachedProperty()'.
      #  Naming it makes this a value class: Python owns every C++
      #  QQmlJSMetaPropertyBinding::Content::AttachedProperty behind a cute
      #  one, and removes it by this ritual.
      __delete_ritual__ = (
          'ritual_ZN25QQmlJSMetaPropertyBinding7Content16AttachedPropertyD1Ev')

      #  Fallback Variables

      #  Private Variables

      #  Public Variables

      #  Virtual Variables

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      def __copy__(self) -> AttachedProperty:
        """
        Gives a new QQmlJSMetaPropertyBinding::Content::AttachedProperty made
        by Qt's copy constructor: a C++
        QQmlJSMetaPropertyBinding::Content::AttachedProperty of its own,
        which Python owns, holding what this one holds.
        """
        return QQmlJSMetaPropertyBinding.Content.AttachedProperty(self)

      def __deepcopy__(self, memo: dict) -> AttachedProperty:
        """As '__copy__': C++ copies a QQmlJSMetaPropertyBinding::Content::AttachedProperty whole."""
        return QQmlJSMetaPropertyBinding.Content.AttachedProperty(self)

      @overload(THIS)
      def __eq__(
          self,
          b: QQmlJSMetaPropertyBinding.Content.AttachedProperty,
      ) -> bool:
        """
        Calls Qt's 'bool operator==(AttachedProperty a, AttachedProperty b)'.

        Qt's own words:
        https://doc.qt.io/qt-6/qqmljsmetapropertybinding-content-attachedproperty.html

        Parameters
        ----------

        b : QQmlJSMetaPropertyBinding.Content.AttachedProperty
          Passed on as a value: Qt reads the C++
          QQmlJSMetaPropertyBinding::Content::AttachedProperty, which stays
          Python's own.
        """
        #  bool operator==(AttachedProperty a, AttachedProperty b)
        return Rituals.callFrom(
            'QtQmlCompiler',
            'ritual_ZeqN25QQmlJSMetaPropertyBinding7Content16AttachedProper'
            'tyES1_',
            CuteMixin._valueOf(self), CuteMixin._valueOf(b),
        )

      @overload.fallback
      def __eq__(self, *args: object) -> object:
        """
        Tells Python that no function of this name takes what it was
        handed, with Python's own word for it. Python then asks the
        other side of the operator.
        """
        return NotImplemented

      @overload(THIS)
      def __ne__(
          self,
          b: QQmlJSMetaPropertyBinding.Content.AttachedProperty,
      ) -> bool:
        """
        Calls Qt's 'bool operator!=(AttachedProperty a, AttachedProperty b)'.

        Qt's own words:
        https://doc.qt.io/qt-6/qqmljsmetapropertybinding-content-attachedproperty.html

        Parameters
        ----------

        b : QQmlJSMetaPropertyBinding.Content.AttachedProperty
          Passed on as a value: Qt reads the C++
          QQmlJSMetaPropertyBinding::Content::AttachedProperty, which stays
          Python's own.
        """
        #  bool operator!=(AttachedProperty a, AttachedProperty b)
        return Rituals.callFrom(
            'QtQmlCompiler',
            'ritual_ZneN25QQmlJSMetaPropertyBinding7Content16AttachedProper'
            'tyES1_',
            CuteMixin._valueOf(self), CuteMixin._valueOf(b),
        )

      @overload.fallback
      def __ne__(self, *args: object) -> object:
        """
        Tells Python that no function of this name takes what it was
        handed, with Python's own word for it. Python then asks the
        other side of the operator.
        """
        return NotImplemented

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @overload()
      def __init__(self) -> None:
        """
        Notes what was given, for Qt's
        'QQmlJSMetaPropertyBinding::Content::AttachedProperty::
        AttachedProperty()', which is called at the first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qqmljsmetapropertybinding-content-attachedproperty.html
        """
        #  QQmlJSMetaPropertyBinding::Content::AttachedProperty::
        #      AttachedProperty()
        self._noteCreation(
            QQmlJSMetaPropertyBinding.Content.AttachedProperty,
            lambda: Rituals.callFrom(
                'QtQmlCompiler',
                'ritual_ZN25QQmlJSMetaPropertyBinding7Content16AttachedProp'
                'ertyC1Ev',
            ))

      @overload(THIS)
      def __init__(
          self,
          other: QQmlJSMetaPropertyBinding.Content.AttachedProperty,
      ) -> None:
        """
        Notes what was given, for Qt's
        'QQmlJSMetaPropertyBinding::Content::AttachedProperty::
        AttachedProperty(const
        QQmlJSMetaPropertyBinding::Content::AttachedProperty &other)', which
        is called at the first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qqmljsmetapropertybinding-content-attachedproperty.html

        Parameters
        ----------

        other : QQmlJSMetaPropertyBinding.Content.AttachedProperty
          Passed on as a value: Qt reads the C++
          QQmlJSMetaPropertyBinding::Content::AttachedProperty, which stays
          Python's own.
        """
        #  QQmlJSMetaPropertyBinding::Content::AttachedProperty::
        #      AttachedProperty(const
        #      QQmlJSMetaPropertyBinding::Content::AttachedProperty &other)
        self._noteCreation(
            QQmlJSMetaPropertyBinding.Content.AttachedProperty,
            lambda: Rituals.callFrom(
                'QtQmlCompiler',
                'ritual_ZN25QQmlJSMetaPropertyBinding7Content16AttachedProp'
                'ertyC1ERKS1_',
                self._valueOf(other),
            ))

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    class BoolLiteral(CuteMixin, metaclass=MetaCute):
      """
      The cute side of Qt's QQmlJSMetaPropertyBinding::Content::BoolLiteral:
      a plain Python object standing in front of one C++
      QQmlJSMetaPropertyBinding::Content::BoolLiteral.

      C++ hands a QQmlJSMetaPropertyBinding::Content::BoolLiteral around as a
      copy, so every C++ QQmlJSMetaPropertyBinding::Content::BoolLiteral
      behind a cute one is Python's own: it is removed, by the ritual named
      in '__delete_ritual__', when the cute object goes.

      What exists
      -----------

      Every function of Qt's QQmlJSMetaPropertyBinding::Content::BoolLiteral
      that has a ritual and that Python can call so far, 2 names in all:
      '__eq__', '__ne__'. It can be made from Python, in 2 ways; see
      '__init__'. The data members of Qt's
      QQmlJSMetaPropertyBinding::Content::BoolLiteral that Python can read
      are attributes, 1 in all: 'value'; see the section 'NAMESPACE'.

      What has a ritual and is left out, and why
      ------------------------------------------

      - Qt's
        'QQmlJSMetaPropertyBinding::Content::BoolLiteral::~BoolLiteral()':
        the destructor: Python removes its C++
        QQmlJSMetaPropertyBinding::Content::BoolLiteral by it, and has no
        other use for it.

      What to expect
      --------------

      - The C++ QQmlJSMetaPropertyBinding::Content::BoolLiteral is created at
        the first use, not by
        'QQmlJSMetaPropertyBinding::Content::BoolLiteral(...)'.
      - A wrong argument is refused in Python, with 'DispatchException', and
        never reaches C++.
      - None is taken wherever Qt takes an object by its address, or text as
        C has it, and is passed on as nothing. Whether Qt can do with nothing
        there is as in C++.
      - A function giving a QQmlJSMetaPropertyBinding::Content::BoolLiteral
        back gives a copy the ritual made for Python, in a new cute
        QQmlJSMetaPropertyBinding::Content::BoolLiteral.
      """

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      #  Class Variables
      #  The class of Qt this class stands for.
      __qt_class__ = 'QQmlJSMetaPropertyBinding::Content::BoolLiteral'

      #  Qt's '~QQmlJSMetaPropertyBinding::Content::BoolLiteral()'. Naming it
      #  makes this a value class: Python owns every C++
      #  QQmlJSMetaPropertyBinding::Content::BoolLiteral behind a cute one,
      #  and removes it by this ritual.
      __delete_ritual__ = (
          'ritual_ZN25QQmlJSMetaPropertyBinding7Content11BoolLiteralD1Ev')

      #  Fallback Variables

      #  Private Variables

      #  Public Variables
      #  The data members of Qt's
      #  QQmlJSMetaPropertyBinding::Content::BoolLiteral, each read and
      #  written by rituals of its own. A member that is a value of a class
      #  is read in place: what reading it gives stands for the member
      #  itself, so a change made through it changes this object, as in C++.
      #  One that cannot be changed has no function writing it, and writing
      #  it is refused.
      value = Field()

      #  Virtual Variables

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @value.GET
      def _getValue(self) -> bool:
        """
        Reads Qt's data member 'bool
        QQmlJSMetaPropertyBinding::Content::BoolLiteral::value'.
        """
        #  reads the data member bool
        #      QQmlJSMetaPropertyBinding::Content::BoolLiteral::value
        return self.uglySide.call(
            'ritual_get_25QQmlJSMetaPropertyBinding7Content11BoolLiteral5va'
            'lue',
        )

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @value.SET
      def _setValue(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        QQmlJSMetaPropertyBinding::Content::BoolLiteral::value'. Anything but
        what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('value', value, bool)
        #  writes the data member bool
        #      QQmlJSMetaPropertyBinding::Content::BoolLiteral::value
        self.uglySide.call(
            'ritual_set_25QQmlJSMetaPropertyBinding7Content11BoolLiteral5va'
            'lue',
            value,
        )

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      def __copy__(self) -> BoolLiteral:
        """
        Gives a new QQmlJSMetaPropertyBinding::Content::BoolLiteral made by
        Qt's copy constructor: a C++
        QQmlJSMetaPropertyBinding::Content::BoolLiteral of its own, which
        Python owns, holding what this one holds.
        """
        return QQmlJSMetaPropertyBinding.Content.BoolLiteral(self)

      def __deepcopy__(self, memo: dict) -> BoolLiteral:
        """As '__copy__': C++ copies a QQmlJSMetaPropertyBinding::Content::BoolLiteral whole."""
        return QQmlJSMetaPropertyBinding.Content.BoolLiteral(self)

      @overload(THIS)
      def __eq__(
          self,
          b: QQmlJSMetaPropertyBinding.Content.BoolLiteral,
      ) -> bool:
        """
        Calls Qt's 'bool operator==(BoolLiteral a, BoolLiteral b)'.

        Qt's own words:
        https://doc.qt.io/qt-6/qqmljsmetapropertybinding-content-boolliteral.html

        Parameters
        ----------

        b : QQmlJSMetaPropertyBinding.Content.BoolLiteral
          Passed on as a value: Qt reads the C++
          QQmlJSMetaPropertyBinding::Content::BoolLiteral, which stays
          Python's own.
        """
        #  bool operator==(BoolLiteral a, BoolLiteral b)
        return Rituals.callFrom(
            'QtQmlCompiler',
            'ritual_ZeqN25QQmlJSMetaPropertyBinding7Content11BoolLiteralES1'
            '_',
            CuteMixin._valueOf(self), CuteMixin._valueOf(b),
        )

      @overload.fallback
      def __eq__(self, *args: object) -> object:
        """
        Tells Python that no function of this name takes what it was
        handed, with Python's own word for it. Python then asks the
        other side of the operator.
        """
        return NotImplemented

      @overload(THIS)
      def __ne__(
          self,
          b: QQmlJSMetaPropertyBinding.Content.BoolLiteral,
      ) -> bool:
        """
        Calls Qt's 'bool operator!=(BoolLiteral a, BoolLiteral b)'.

        Qt's own words:
        https://doc.qt.io/qt-6/qqmljsmetapropertybinding-content-boolliteral.html

        Parameters
        ----------

        b : QQmlJSMetaPropertyBinding.Content.BoolLiteral
          Passed on as a value: Qt reads the C++
          QQmlJSMetaPropertyBinding::Content::BoolLiteral, which stays
          Python's own.
        """
        #  bool operator!=(BoolLiteral a, BoolLiteral b)
        return Rituals.callFrom(
            'QtQmlCompiler',
            'ritual_ZneN25QQmlJSMetaPropertyBinding7Content11BoolLiteralES1'
            '_',
            CuteMixin._valueOf(self), CuteMixin._valueOf(b),
        )

      @overload.fallback
      def __ne__(self, *args: object) -> object:
        """
        Tells Python that no function of this name takes what it was
        handed, with Python's own word for it. Python then asks the
        other side of the operator.
        """
        return NotImplemented

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @overload()
      def __init__(self) -> None:
        """
        Notes what was given, for Qt's
        'QQmlJSMetaPropertyBinding::Content::BoolLiteral::BoolLiteral()',
        which is called at the first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qqmljsmetapropertybinding-content-boolliteral.html
        """
        #  QQmlJSMetaPropertyBinding::Content::BoolLiteral::BoolLiteral()
        self._noteCreation(
            QQmlJSMetaPropertyBinding.Content.BoolLiteral,
            lambda: Rituals.callFrom(
                'QtQmlCompiler',
                'ritual_ZN25QQmlJSMetaPropertyBinding7Content11BoolLiteralC'
                '1Ev',
            ))

      @overload(THIS)
      def __init__(
          self,
          other: QQmlJSMetaPropertyBinding.Content.BoolLiteral,
      ) -> None:
        """
        Notes what was given, for Qt's
        'QQmlJSMetaPropertyBinding::Content::BoolLiteral::BoolLiteral(const
        QQmlJSMetaPropertyBinding::Content::BoolLiteral &other)', which is
        called at the first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qqmljsmetapropertybinding-content-boolliteral.html

        Parameters
        ----------

        other : QQmlJSMetaPropertyBinding.Content.BoolLiteral
          Passed on as a value: Qt reads the C++
          QQmlJSMetaPropertyBinding::Content::BoolLiteral, which stays
          Python's own.
        """
        #  QQmlJSMetaPropertyBinding::Content::BoolLiteral::BoolLiteral(const
        #      QQmlJSMetaPropertyBinding::Content::BoolLiteral &other)
        self._noteCreation(
            QQmlJSMetaPropertyBinding.Content.BoolLiteral,
            lambda: Rituals.callFrom(
                'QtQmlCompiler',
                'ritual_ZN25QQmlJSMetaPropertyBinding7Content11BoolLiteralC'
                '1ERKS1_',
                self._valueOf(other),
            ))

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    class GroupProperty(CuteMixin, metaclass=MetaCute):
      """
      The cute side of Qt's
      QQmlJSMetaPropertyBinding::Content::GroupProperty: a plain Python
      object standing in front of one C++
      QQmlJSMetaPropertyBinding::Content::GroupProperty.

      C++ hands a QQmlJSMetaPropertyBinding::Content::GroupProperty around as
      a copy, so every C++ QQmlJSMetaPropertyBinding::Content::GroupProperty
      behind a cute one is Python's own: it is removed, by the ritual named
      in '__delete_ritual__', when the cute object goes.

      What exists
      -----------

      Every function of Qt's
      QQmlJSMetaPropertyBinding::Content::GroupProperty that has a ritual and
      that Python can call so far, 2 names in all: '__eq__', '__ne__'. It can
      be made from Python, in 2 ways; see '__init__'.

      What has a ritual and is left out, and why
      ------------------------------------------

      - Qt's
        'QQmlJSMetaPropertyBinding::Content::GroupProperty::~GroupProperty(
        )': the destructor: Python removes its C++
        QQmlJSMetaPropertyBinding::Content::GroupProperty by it, and has no
        other use for it.

      What to expect
      --------------

      - The C++ QQmlJSMetaPropertyBinding::Content::GroupProperty is created
        at the first use, not by
        'QQmlJSMetaPropertyBinding::Content::GroupProperty(...)'.
      - A wrong argument is refused in Python, with 'DispatchException', and
        never reaches C++.
      - None is taken wherever Qt takes an object by its address, or text as
        C has it, and is passed on as nothing. Whether Qt can do with nothing
        there is as in C++.
      - A function giving a QQmlJSMetaPropertyBinding::Content::GroupProperty
        back gives a copy the ritual made for Python, in a new cute
        QQmlJSMetaPropertyBinding::Content::GroupProperty.
      """

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      #  Class Variables
      #  The class of Qt this class stands for.
      __qt_class__ = 'QQmlJSMetaPropertyBinding::Content::GroupProperty'

      #  Qt's '~QQmlJSMetaPropertyBinding::Content::GroupProperty()'. Naming
      #  it makes this a value class: Python owns every C++
      #  QQmlJSMetaPropertyBinding::Content::GroupProperty behind a cute one,
      #  and removes it by this ritual.
      __delete_ritual__ = (
          'ritual_ZN25QQmlJSMetaPropertyBinding7Content13GroupPropertyD1Ev')

      #  Fallback Variables

      #  Private Variables

      #  Public Variables

      #  Virtual Variables

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      def __copy__(self) -> GroupProperty:
        """
        Gives a new QQmlJSMetaPropertyBinding::Content::GroupProperty made by
        Qt's copy constructor: a C++
        QQmlJSMetaPropertyBinding::Content::GroupProperty of its own, which
        Python owns, holding what this one holds.
        """
        return QQmlJSMetaPropertyBinding.Content.GroupProperty(self)

      def __deepcopy__(self, memo: dict) -> GroupProperty:
        """As '__copy__': C++ copies a QQmlJSMetaPropertyBinding::Content::GroupProperty whole."""
        return QQmlJSMetaPropertyBinding.Content.GroupProperty(self)

      @overload(THIS)
      def __eq__(
          self,
          b: QQmlJSMetaPropertyBinding.Content.GroupProperty,
      ) -> bool:
        """
        Calls Qt's 'bool operator==(GroupProperty a, GroupProperty b)'.

        Qt's own words:
        https://doc.qt.io/qt-6/qqmljsmetapropertybinding-content-groupproperty.html

        Parameters
        ----------

        b : QQmlJSMetaPropertyBinding.Content.GroupProperty
          Passed on as a value: Qt reads the C++
          QQmlJSMetaPropertyBinding::Content::GroupProperty, which stays
          Python's own.
        """
        #  bool operator==(GroupProperty a, GroupProperty b)
        return Rituals.callFrom(
            'QtQmlCompiler',
            'ritual_ZeqN25QQmlJSMetaPropertyBinding7Content13GroupPropertyE'
            'S1_',
            CuteMixin._valueOf(self), CuteMixin._valueOf(b),
        )

      @overload.fallback
      def __eq__(self, *args: object) -> object:
        """
        Tells Python that no function of this name takes what it was
        handed, with Python's own word for it. Python then asks the
        other side of the operator.
        """
        return NotImplemented

      @overload(THIS)
      def __ne__(
          self,
          b: QQmlJSMetaPropertyBinding.Content.GroupProperty,
      ) -> bool:
        """
        Calls Qt's 'bool operator!=(GroupProperty a, GroupProperty b)'.

        Qt's own words:
        https://doc.qt.io/qt-6/qqmljsmetapropertybinding-content-groupproperty.html

        Parameters
        ----------

        b : QQmlJSMetaPropertyBinding.Content.GroupProperty
          Passed on as a value: Qt reads the C++
          QQmlJSMetaPropertyBinding::Content::GroupProperty, which stays
          Python's own.
        """
        #  bool operator!=(GroupProperty a, GroupProperty b)
        return Rituals.callFrom(
            'QtQmlCompiler',
            'ritual_ZneN25QQmlJSMetaPropertyBinding7Content13GroupPropertyE'
            'S1_',
            CuteMixin._valueOf(self), CuteMixin._valueOf(b),
        )

      @overload.fallback
      def __ne__(self, *args: object) -> object:
        """
        Tells Python that no function of this name takes what it was
        handed, with Python's own word for it. Python then asks the
        other side of the operator.
        """
        return NotImplemented

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @overload()
      def __init__(self) -> None:
        """
        Notes what was given, for Qt's
        'QQmlJSMetaPropertyBinding::Content::GroupProperty::GroupProperty()',
        which is called at the first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qqmljsmetapropertybinding-content-groupproperty.html
        """
        #  QQmlJSMetaPropertyBinding::Content::GroupProperty::GroupProperty()
        self._noteCreation(
            QQmlJSMetaPropertyBinding.Content.GroupProperty,
            lambda: Rituals.callFrom(
                'QtQmlCompiler',
                'ritual_ZN25QQmlJSMetaPropertyBinding7Content13GroupPropert'
                'yC1Ev',
            ))

      @overload(THIS)
      def __init__(
          self,
          other: QQmlJSMetaPropertyBinding.Content.GroupProperty,
      ) -> None:
        """
        Notes what was given, for Qt's
        'QQmlJSMetaPropertyBinding::Content::GroupProperty::GroupProperty(
        const QQmlJSMetaPropertyBinding::Content::GroupProperty &other)',
        which is called at the first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qqmljsmetapropertybinding-content-groupproperty.html

        Parameters
        ----------

        other : QQmlJSMetaPropertyBinding.Content.GroupProperty
          Passed on as a value: Qt reads the C++
          QQmlJSMetaPropertyBinding::Content::GroupProperty, which stays
          Python's own.
        """
        #  QQmlJSMetaPropertyBinding::Content::GroupProperty::
        #      GroupProperty(const
        #      QQmlJSMetaPropertyBinding::Content::GroupProperty &other)
        self._noteCreation(
            QQmlJSMetaPropertyBinding.Content.GroupProperty,
            lambda: Rituals.callFrom(
                'QtQmlCompiler',
                'ritual_ZN25QQmlJSMetaPropertyBinding7Content13GroupPropert'
                'yC1ERKS1_',
                self._valueOf(other),
            ))

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    class Interceptor(CuteMixin, metaclass=MetaCute):
      """
      The cute side of Qt's QQmlJSMetaPropertyBinding::Content::Interceptor:
      a plain Python object standing in front of one C++
      QQmlJSMetaPropertyBinding::Content::Interceptor.

      C++ hands a QQmlJSMetaPropertyBinding::Content::Interceptor around as a
      copy, so every C++ QQmlJSMetaPropertyBinding::Content::Interceptor
      behind a cute one is Python's own: it is removed, by the ritual named
      in '__delete_ritual__', when the cute object goes.

      What exists
      -----------

      Every function of Qt's QQmlJSMetaPropertyBinding::Content::Interceptor
      that has a ritual and that Python can call so far, 2 names in all:
      '__eq__', '__ne__'. It can be made from Python, in 2 ways; see
      '__init__'. The data members of Qt's
      QQmlJSMetaPropertyBinding::Content::Interceptor that Python can read
      are attributes, 1 in all: 'typeName'; see the section 'NAMESPACE'.

      What has a ritual and is left out, and why
      ------------------------------------------

      - Qt's
        'QQmlJSMetaPropertyBinding::Content::Interceptor::~Interceptor()':
        the destructor: Python removes its C++
        QQmlJSMetaPropertyBinding::Content::Interceptor by it, and has no
        other use for it.

      What to expect
      --------------

      - The C++ QQmlJSMetaPropertyBinding::Content::Interceptor is created at
        the first use, not by
        'QQmlJSMetaPropertyBinding::Content::Interceptor(...)'.
      - A wrong argument is refused in Python, with 'DispatchException', and
        never reaches C++.
      - None is taken wherever Qt takes an object by its address, or text as
        C has it, and is passed on as nothing. Whether Qt can do with nothing
        there is as in C++.
      - A function giving a QQmlJSMetaPropertyBinding::Content::Interceptor
        back gives a copy the ritual made for Python, in a new cute
        QQmlJSMetaPropertyBinding::Content::Interceptor.
      """

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      #  Class Variables
      #  The class of Qt this class stands for.
      __qt_class__ = 'QQmlJSMetaPropertyBinding::Content::Interceptor'

      #  Qt's '~QQmlJSMetaPropertyBinding::Content::Interceptor()'. Naming it
      #  makes this a value class: Python owns every C++
      #  QQmlJSMetaPropertyBinding::Content::Interceptor behind a cute one,
      #  and removes it by this ritual.
      __delete_ritual__ = (
          'ritual_ZN25QQmlJSMetaPropertyBinding7Content11InterceptorD1Ev')

      #  Fallback Variables

      #  Private Variables

      #  Public Variables
      #  The data members of Qt's
      #  QQmlJSMetaPropertyBinding::Content::Interceptor, each read and
      #  written by rituals of its own. A member that is a value of a class
      #  is read in place: what reading it gives stands for the member
      #  itself, so a change made through it changes this object, as in C++.
      #  One that cannot be changed has no function writing it, and writing
      #  it is refused.
      typeName = Field()

      #  Virtual Variables

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @typeName.GET
      def _getTypeName(self) -> str:
        """
        Reads Qt's data member 'QString
        QQmlJSMetaPropertyBinding::Content::Interceptor::typeName'.
        """
        #  reads the data member QString
        #      QQmlJSMetaPropertyBinding::Content::Interceptor::typeName
        return self.uglySide.call(
            'ritual_get_25QQmlJSMetaPropertyBinding7Content11Interceptor8ty'
            'peName',
        )

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @typeName.SET
      def _setTypeName(self, value: str) -> None:
        """
        Writes Qt's data member 'QString
        QQmlJSMetaPropertyBinding::Content::Interceptor::typeName'. Anything
        but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, str):
          raise TypeException('typeName', value, str)
        #  writes the data member QString
        #      QQmlJSMetaPropertyBinding::Content::Interceptor::typeName
        self.uglySide.call(
            'ritual_set_25QQmlJSMetaPropertyBinding7Content11Interceptor8ty'
            'peName',
            value,
        )

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      def __copy__(self) -> Interceptor:
        """
        Gives a new QQmlJSMetaPropertyBinding::Content::Interceptor made by
        Qt's copy constructor: a C++
        QQmlJSMetaPropertyBinding::Content::Interceptor of its own, which
        Python owns, holding what this one holds.
        """
        return QQmlJSMetaPropertyBinding.Content.Interceptor(self)

      def __deepcopy__(self, memo: dict) -> Interceptor:
        """As '__copy__': C++ copies a QQmlJSMetaPropertyBinding::Content::Interceptor whole."""
        return QQmlJSMetaPropertyBinding.Content.Interceptor(self)

      @overload(THIS)
      def __eq__(
          self,
          b: QQmlJSMetaPropertyBinding.Content.Interceptor,
      ) -> bool:
        """
        Calls Qt's 'bool operator==(Interceptor a, Interceptor b)'.

        Qt's own words:
        https://doc.qt.io/qt-6/qqmljsmetapropertybinding-content-interceptor.html

        Parameters
        ----------

        b : QQmlJSMetaPropertyBinding.Content.Interceptor
          Passed on as a value: Qt reads the C++
          QQmlJSMetaPropertyBinding::Content::Interceptor, which stays
          Python's own.
        """
        #  bool operator==(Interceptor a, Interceptor b)
        return Rituals.callFrom(
            'QtQmlCompiler',
            'ritual_ZeqN25QQmlJSMetaPropertyBinding7Content11InterceptorES1'
            '_',
            CuteMixin._valueOf(self), CuteMixin._valueOf(b),
        )

      @overload.fallback
      def __eq__(self, *args: object) -> object:
        """
        Tells Python that no function of this name takes what it was
        handed, with Python's own word for it. Python then asks the
        other side of the operator.
        """
        return NotImplemented

      @overload(THIS)
      def __ne__(
          self,
          b: QQmlJSMetaPropertyBinding.Content.Interceptor,
      ) -> bool:
        """
        Calls Qt's 'bool operator!=(Interceptor a, Interceptor b)'.

        Qt's own words:
        https://doc.qt.io/qt-6/qqmljsmetapropertybinding-content-interceptor.html

        Parameters
        ----------

        b : QQmlJSMetaPropertyBinding.Content.Interceptor
          Passed on as a value: Qt reads the C++
          QQmlJSMetaPropertyBinding::Content::Interceptor, which stays
          Python's own.
        """
        #  bool operator!=(Interceptor a, Interceptor b)
        return Rituals.callFrom(
            'QtQmlCompiler',
            'ritual_ZneN25QQmlJSMetaPropertyBinding7Content11InterceptorES1'
            '_',
            CuteMixin._valueOf(self), CuteMixin._valueOf(b),
        )

      @overload.fallback
      def __ne__(self, *args: object) -> object:
        """
        Tells Python that no function of this name takes what it was
        handed, with Python's own word for it. Python then asks the
        other side of the operator.
        """
        return NotImplemented

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @overload()
      def __init__(self) -> None:
        """
        Notes what was given, for Qt's
        'QQmlJSMetaPropertyBinding::Content::Interceptor::Interceptor()',
        which is called at the first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qqmljsmetapropertybinding-content-interceptor.html
        """
        #  QQmlJSMetaPropertyBinding::Content::Interceptor::Interceptor()
        self._noteCreation(
            QQmlJSMetaPropertyBinding.Content.Interceptor,
            lambda: Rituals.callFrom(
                'QtQmlCompiler',
                'ritual_ZN25QQmlJSMetaPropertyBinding7Content11InterceptorC'
                '1Ev',
            ))

      @overload(THIS)
      def __init__(
          self,
          other: QQmlJSMetaPropertyBinding.Content.Interceptor,
      ) -> None:
        """
        Notes what was given, for Qt's
        'QQmlJSMetaPropertyBinding::Content::Interceptor::Interceptor(const
        QQmlJSMetaPropertyBinding::Content::Interceptor &other)', which is
        called at the first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qqmljsmetapropertybinding-content-interceptor.html

        Parameters
        ----------

        other : QQmlJSMetaPropertyBinding.Content.Interceptor
          Passed on as a value: Qt reads the C++
          QQmlJSMetaPropertyBinding::Content::Interceptor, which stays
          Python's own.
        """
        #  QQmlJSMetaPropertyBinding::Content::Interceptor::Interceptor(const
        #      QQmlJSMetaPropertyBinding::Content::Interceptor &other)
        self._noteCreation(
            QQmlJSMetaPropertyBinding.Content.Interceptor,
            lambda: Rituals.callFrom(
                'QtQmlCompiler',
                'ritual_ZN25QQmlJSMetaPropertyBinding7Content11InterceptorC'
                '1ERKS1_',
                self._valueOf(other),
            ))

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    class Null(CuteMixin, metaclass=MetaCute):
      """
      The cute side of Qt's QQmlJSMetaPropertyBinding::Content::Null: a plain
      Python object standing in front of one C++
      QQmlJSMetaPropertyBinding::Content::Null.

      C++ hands a QQmlJSMetaPropertyBinding::Content::Null around as a copy,
      so every C++ QQmlJSMetaPropertyBinding::Content::Null behind a cute one
      is Python's own: it is removed, by the ritual named in
      '__delete_ritual__', when the cute object goes.

      What exists
      -----------

      Every function of Qt's QQmlJSMetaPropertyBinding::Content::Null that
      has a ritual and that Python can call so far, 2 names in all: '__eq__',
      '__ne__'. It can be made from Python, in 2 ways; see '__init__'.

      What has a ritual and is left out, and why
      ------------------------------------------

      - Qt's 'QQmlJSMetaPropertyBinding::Content::Null::~Null()': the
        destructor: Python removes its C++
        QQmlJSMetaPropertyBinding::Content::Null by it, and has no other use
        for it.

      What to expect
      --------------

      - The C++ QQmlJSMetaPropertyBinding::Content::Null is created at the
        first use, not by 'QQmlJSMetaPropertyBinding::Content::Null(...)'.
      - A wrong argument is refused in Python, with 'DispatchException', and
        never reaches C++.
      - None is taken wherever Qt takes an object by its address, or text as
        C has it, and is passed on as nothing. Whether Qt can do with nothing
        there is as in C++.
      - A function giving a QQmlJSMetaPropertyBinding::Content::Null back
        gives a copy the ritual made for Python, in a new cute
        QQmlJSMetaPropertyBinding::Content::Null.
      """

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      #  Class Variables
      #  The class of Qt this class stands for.
      __qt_class__ = 'QQmlJSMetaPropertyBinding::Content::Null'

      #  Qt's '~QQmlJSMetaPropertyBinding::Content::Null()'. Naming it makes
      #  this a value class: Python owns every C++
      #  QQmlJSMetaPropertyBinding::Content::Null behind a cute one, and
      #  removes it by this ritual.
      __delete_ritual__ = (
          'ritual_ZN25QQmlJSMetaPropertyBinding7Content4NullD1Ev')

      #  Fallback Variables

      #  Private Variables

      #  Public Variables

      #  Virtual Variables

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      def __copy__(self) -> Null:
        """
        Gives a new QQmlJSMetaPropertyBinding::Content::Null made by Qt's
        copy constructor: a C++ QQmlJSMetaPropertyBinding::Content::Null of
        its own, which Python owns, holding what this one holds.
        """
        return QQmlJSMetaPropertyBinding.Content.Null(self)

      def __deepcopy__(self, memo: dict) -> Null:
        """As '__copy__': C++ copies a QQmlJSMetaPropertyBinding::Content::Null whole."""
        return QQmlJSMetaPropertyBinding.Content.Null(self)

      @overload(THIS)
      def __eq__(self, a1: QQmlJSMetaPropertyBinding.Content.Null) -> bool:
        """
        Calls Qt's 'bool operator==(Null a0, Null a1)'.

        Qt's own words:
        https://doc.qt.io/qt-6/qqmljsmetapropertybinding-content-null.html

        Parameters
        ----------

        a1 : QQmlJSMetaPropertyBinding.Content.Null
          Passed on as a value: Qt reads the C++
          QQmlJSMetaPropertyBinding::Content::Null, which stays Python's own.
        """
        #  bool operator==(Null a0, Null a1)
        return Rituals.callFrom(
            'QtQmlCompiler',
            'ritual_ZeqN25QQmlJSMetaPropertyBinding7Content4NullES1_',
            CuteMixin._valueOf(self), CuteMixin._valueOf(a1),
        )

      @overload.fallback
      def __eq__(self, *args: object) -> object:
        """
        Tells Python that no function of this name takes what it was
        handed, with Python's own word for it. Python then asks the
        other side of the operator.
        """
        return NotImplemented

      @overload(THIS)
      def __ne__(self, b: QQmlJSMetaPropertyBinding.Content.Null) -> bool:
        """
        Calls Qt's 'bool operator!=(Null a, Null b)'.

        Qt's own words:
        https://doc.qt.io/qt-6/qqmljsmetapropertybinding-content-null.html

        Parameters
        ----------

        b : QQmlJSMetaPropertyBinding.Content.Null
          Passed on as a value: Qt reads the C++
          QQmlJSMetaPropertyBinding::Content::Null, which stays Python's own.
        """
        #  bool operator!=(Null a, Null b)
        return Rituals.callFrom(
            'QtQmlCompiler',
            'ritual_ZneN25QQmlJSMetaPropertyBinding7Content4NullES1_',
            CuteMixin._valueOf(self), CuteMixin._valueOf(b),
        )

      @overload.fallback
      def __ne__(self, *args: object) -> object:
        """
        Tells Python that no function of this name takes what it was
        handed, with Python's own word for it. Python then asks the
        other side of the operator.
        """
        return NotImplemented

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @overload()
      def __init__(self) -> None:
        """
        Notes what was given, for Qt's
        'QQmlJSMetaPropertyBinding::Content::Null::Null()', which is called
        at the first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qqmljsmetapropertybinding-content-null.html
        """
        #  QQmlJSMetaPropertyBinding::Content::Null::Null()
        self._noteCreation(
            QQmlJSMetaPropertyBinding.Content.Null, lambda: Rituals.callFrom(
                'QtQmlCompiler',
                'ritual_ZN25QQmlJSMetaPropertyBinding7Content4NullC1Ev',
            ))

      @overload(THIS)
      def __init__(
          self,
          other: QQmlJSMetaPropertyBinding.Content.Null,
      ) -> None:
        """
        Notes what was given, for Qt's
        'QQmlJSMetaPropertyBinding::Content::Null::Null(const
        QQmlJSMetaPropertyBinding::Content::Null &other)', which is called at
        the first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qqmljsmetapropertybinding-content-null.html

        Parameters
        ----------

        other : QQmlJSMetaPropertyBinding.Content.Null
          Passed on as a value: Qt reads the C++
          QQmlJSMetaPropertyBinding::Content::Null, which stays Python's own.
        """
        #  QQmlJSMetaPropertyBinding::Content::Null::Null(const
        #      QQmlJSMetaPropertyBinding::Content::Null &other)
        self._noteCreation(
            QQmlJSMetaPropertyBinding.Content.Null, lambda: Rituals.callFrom(
                'QtQmlCompiler',
                'ritual_ZN25QQmlJSMetaPropertyBinding7Content4NullC1ERKS1_',
                self._valueOf(other),
            ))

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    class NumberLiteral(CuteMixin, metaclass=MetaCute):
      """
      The cute side of Qt's
      QQmlJSMetaPropertyBinding::Content::NumberLiteral: a plain Python
      object standing in front of one C++
      QQmlJSMetaPropertyBinding::Content::NumberLiteral.

      C++ hands a QQmlJSMetaPropertyBinding::Content::NumberLiteral around as
      a copy, so every C++ QQmlJSMetaPropertyBinding::Content::NumberLiteral
      behind a cute one is Python's own: it is removed, by the ritual named
      in '__delete_ritual__', when the cute object goes.

      What exists
      -----------

      Every function of Qt's
      QQmlJSMetaPropertyBinding::Content::NumberLiteral that has a ritual and
      that Python can call so far, 2 names in all: '__eq__', '__ne__'. It can
      be made from Python, in 2 ways; see '__init__'. The data members of
      Qt's QQmlJSMetaPropertyBinding::Content::NumberLiteral that Python can
      read are attributes, 1 in all: 'value'; see the section 'NAMESPACE'.

      What has a ritual and is left out, and why
      ------------------------------------------

      - Qt's
        'QQmlJSMetaPropertyBinding::Content::NumberLiteral::~NumberLiteral(
        )': the destructor: Python removes its C++
        QQmlJSMetaPropertyBinding::Content::NumberLiteral by it, and has no
        other use for it.

      What to expect
      --------------

      - The C++ QQmlJSMetaPropertyBinding::Content::NumberLiteral is created
        at the first use, not by
        'QQmlJSMetaPropertyBinding::Content::NumberLiteral(...)'.
      - A wrong argument is refused in Python, with 'DispatchException', and
        never reaches C++.
      - None is taken wherever Qt takes an object by its address, or text as
        C has it, and is passed on as nothing. Whether Qt can do with nothing
        there is as in C++.
      - A function giving a QQmlJSMetaPropertyBinding::Content::NumberLiteral
        back gives a copy the ritual made for Python, in a new cute
        QQmlJSMetaPropertyBinding::Content::NumberLiteral.
      """

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      #  Class Variables
      #  The class of Qt this class stands for.
      __qt_class__ = 'QQmlJSMetaPropertyBinding::Content::NumberLiteral'

      #  Qt's '~QQmlJSMetaPropertyBinding::Content::NumberLiteral()'. Naming
      #  it makes this a value class: Python owns every C++
      #  QQmlJSMetaPropertyBinding::Content::NumberLiteral behind a cute one,
      #  and removes it by this ritual.
      __delete_ritual__ = (
          'ritual_ZN25QQmlJSMetaPropertyBinding7Content13NumberLiteralD1Ev')

      #  Fallback Variables

      #  Private Variables

      #  Public Variables
      #  The data members of Qt's
      #  QQmlJSMetaPropertyBinding::Content::NumberLiteral, each read and
      #  written by rituals of its own. A member that is a value of a class
      #  is read in place: what reading it gives stands for the member
      #  itself, so a change made through it changes this object, as in C++.
      #  One that cannot be changed has no function writing it, and writing
      #  it is refused.
      value = Field()

      #  Virtual Variables

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @value.GET
      def _getValue(self) -> float:
        """
        Reads Qt's data member 'double
        QQmlJSMetaPropertyBinding::Content::NumberLiteral::value'.
        """
        #  reads the data member double
        #      QQmlJSMetaPropertyBinding::Content::NumberLiteral::value
        return self.uglySide.call(
            'ritual_get_25QQmlJSMetaPropertyBinding7Content13NumberLiteral5'
            'value',
        )

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @value.SET
      def _setValue(self, value: float) -> None:
        """
        Writes Qt's data member 'double
        QQmlJSMetaPropertyBinding::Content::NumberLiteral::value'. Anything
        but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, (int, float)):
          raise TypeException('value', value, int, float)
        #  writes the data member double
        #      QQmlJSMetaPropertyBinding::Content::NumberLiteral::value
        self.uglySide.call(
            'ritual_set_25QQmlJSMetaPropertyBinding7Content13NumberLiteral5'
            'value',
            value,
        )

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      def __copy__(self) -> NumberLiteral:
        """
        Gives a new QQmlJSMetaPropertyBinding::Content::NumberLiteral made by
        Qt's copy constructor: a C++
        QQmlJSMetaPropertyBinding::Content::NumberLiteral of its own, which
        Python owns, holding what this one holds.
        """
        return QQmlJSMetaPropertyBinding.Content.NumberLiteral(self)

      def __deepcopy__(self, memo: dict) -> NumberLiteral:
        """As '__copy__': C++ copies a QQmlJSMetaPropertyBinding::Content::NumberLiteral whole."""
        return QQmlJSMetaPropertyBinding.Content.NumberLiteral(self)

      @overload(THIS)
      def __eq__(
          self,
          b: QQmlJSMetaPropertyBinding.Content.NumberLiteral,
      ) -> bool:
        """
        Calls Qt's 'bool operator==(NumberLiteral a, NumberLiteral b)'.

        Qt's own words:
        https://doc.qt.io/qt-6/qqmljsmetapropertybinding-content-numberliteral.html

        Parameters
        ----------

        b : QQmlJSMetaPropertyBinding.Content.NumberLiteral
          Passed on as a value: Qt reads the C++
          QQmlJSMetaPropertyBinding::Content::NumberLiteral, which stays
          Python's own.
        """
        #  bool operator==(NumberLiteral a, NumberLiteral b)
        return Rituals.callFrom(
            'QtQmlCompiler',
            'ritual_ZeqN25QQmlJSMetaPropertyBinding7Content13NumberLiteralE'
            'S1_',
            CuteMixin._valueOf(self), CuteMixin._valueOf(b),
        )

      @overload.fallback
      def __eq__(self, *args: object) -> object:
        """
        Tells Python that no function of this name takes what it was
        handed, with Python's own word for it. Python then asks the
        other side of the operator.
        """
        return NotImplemented

      @overload(THIS)
      def __ne__(
          self,
          b: QQmlJSMetaPropertyBinding.Content.NumberLiteral,
      ) -> bool:
        """
        Calls Qt's 'bool operator!=(NumberLiteral a, NumberLiteral b)'.

        Qt's own words:
        https://doc.qt.io/qt-6/qqmljsmetapropertybinding-content-numberliteral.html

        Parameters
        ----------

        b : QQmlJSMetaPropertyBinding.Content.NumberLiteral
          Passed on as a value: Qt reads the C++
          QQmlJSMetaPropertyBinding::Content::NumberLiteral, which stays
          Python's own.
        """
        #  bool operator!=(NumberLiteral a, NumberLiteral b)
        return Rituals.callFrom(
            'QtQmlCompiler',
            'ritual_ZneN25QQmlJSMetaPropertyBinding7Content13NumberLiteralE'
            'S1_',
            CuteMixin._valueOf(self), CuteMixin._valueOf(b),
        )

      @overload.fallback
      def __ne__(self, *args: object) -> object:
        """
        Tells Python that no function of this name takes what it was
        handed, with Python's own word for it. Python then asks the
        other side of the operator.
        """
        return NotImplemented

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @overload()
      def __init__(self) -> None:
        """
        Notes what was given, for Qt's
        'QQmlJSMetaPropertyBinding::Content::NumberLiteral::NumberLiteral()',
        which is called at the first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qqmljsmetapropertybinding-content-numberliteral.html
        """
        #  QQmlJSMetaPropertyBinding::Content::NumberLiteral::NumberLiteral()
        self._noteCreation(
            QQmlJSMetaPropertyBinding.Content.NumberLiteral,
            lambda: Rituals.callFrom(
                'QtQmlCompiler',
                'ritual_ZN25QQmlJSMetaPropertyBinding7Content13NumberLitera'
                'lC1Ev',
            ))

      @overload(THIS)
      def __init__(
          self,
          other: QQmlJSMetaPropertyBinding.Content.NumberLiteral,
      ) -> None:
        """
        Notes what was given, for Qt's
        'QQmlJSMetaPropertyBinding::Content::NumberLiteral::NumberLiteral(
        const QQmlJSMetaPropertyBinding::Content::NumberLiteral &other)',
        which is called at the first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qqmljsmetapropertybinding-content-numberliteral.html

        Parameters
        ----------

        other : QQmlJSMetaPropertyBinding.Content.NumberLiteral
          Passed on as a value: Qt reads the C++
          QQmlJSMetaPropertyBinding::Content::NumberLiteral, which stays
          Python's own.
        """
        #  QQmlJSMetaPropertyBinding::Content::NumberLiteral::
        #      NumberLiteral(const
        #      QQmlJSMetaPropertyBinding::Content::NumberLiteral &other)
        self._noteCreation(
            QQmlJSMetaPropertyBinding.Content.NumberLiteral,
            lambda: Rituals.callFrom(
                'QtQmlCompiler',
                'ritual_ZN25QQmlJSMetaPropertyBinding7Content13NumberLitera'
                'lC1ERKS1_',
                self._valueOf(other),
            ))

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    class Object(CuteMixin, metaclass=MetaCute):
      """
      The cute side of Qt's QQmlJSMetaPropertyBinding::Content::Object: a
      plain Python object standing in front of one C++
      QQmlJSMetaPropertyBinding::Content::Object.

      C++ hands a QQmlJSMetaPropertyBinding::Content::Object around as a
      copy, so every C++ QQmlJSMetaPropertyBinding::Content::Object behind a
      cute one is Python's own: it is removed, by the ritual named in
      '__delete_ritual__', when the cute object goes.

      What exists
      -----------

      Every function of Qt's QQmlJSMetaPropertyBinding::Content::Object that
      has a ritual and that Python can call so far, 2 names in all: '__eq__',
      '__ne__'. It can be made from Python, in 2 ways; see '__init__'. The
      data members of Qt's QQmlJSMetaPropertyBinding::Content::Object that
      Python can read are attributes, 1 in all: 'typeName'; see the section
      'NAMESPACE'.

      What has a ritual and is left out, and why
      ------------------------------------------

      - Qt's 'QQmlJSMetaPropertyBinding::Content::Object::~Object()': the
        destructor: Python removes its C++
        QQmlJSMetaPropertyBinding::Content::Object by it, and has no other
        use for it.

      What to expect
      --------------

      - The C++ QQmlJSMetaPropertyBinding::Content::Object is created at the
        first use, not by 'QQmlJSMetaPropertyBinding::Content::Object(...)'.
      - A wrong argument is refused in Python, with 'DispatchException', and
        never reaches C++.
      - None is taken wherever Qt takes an object by its address, or text as
        C has it, and is passed on as nothing. Whether Qt can do with nothing
        there is as in C++.
      - A function giving a QQmlJSMetaPropertyBinding::Content::Object back
        gives a copy the ritual made for Python, in a new cute
        QQmlJSMetaPropertyBinding::Content::Object.
      """

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      #  Class Variables
      #  The class of Qt this class stands for.
      __qt_class__ = 'QQmlJSMetaPropertyBinding::Content::Object'

      #  Qt's '~QQmlJSMetaPropertyBinding::Content::Object()'. Naming it
      #  makes this a value class: Python owns every C++
      #  QQmlJSMetaPropertyBinding::Content::Object behind a cute one, and
      #  removes it by this ritual.
      __delete_ritual__ = (
          'ritual_ZN25QQmlJSMetaPropertyBinding7Content6ObjectD1Ev')

      #  Fallback Variables

      #  Private Variables

      #  Public Variables
      #  The data members of Qt's QQmlJSMetaPropertyBinding::Content::Object,
      #  each read and written by rituals of its own. A member that is a
      #  value of a class is read in place: what reading it gives stands for
      #  the member itself, so a change made through it changes this object,
      #  as in C++. One that cannot be changed has no function writing it,
      #  and writing it is refused.
      typeName = Field()

      #  Virtual Variables

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @typeName.GET
      def _getTypeName(self) -> str:
        """
        Reads Qt's data member 'QString
        QQmlJSMetaPropertyBinding::Content::Object::typeName'.
        """
        #  reads the data member QString
        #      QQmlJSMetaPropertyBinding::Content::Object::typeName
        return self.uglySide.call(
            'ritual_get_25QQmlJSMetaPropertyBinding7Content6Object8typeName',
        )

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @typeName.SET
      def _setTypeName(self, value: str) -> None:
        """
        Writes Qt's data member 'QString
        QQmlJSMetaPropertyBinding::Content::Object::typeName'. Anything but
        what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, str):
          raise TypeException('typeName', value, str)
        #  writes the data member QString
        #      QQmlJSMetaPropertyBinding::Content::Object::typeName
        self.uglySide.call(
            'ritual_set_25QQmlJSMetaPropertyBinding7Content6Object8typeName',
            value,
        )

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      def __copy__(self) -> Object:
        """
        Gives a new QQmlJSMetaPropertyBinding::Content::Object made by Qt's
        copy constructor: a C++ QQmlJSMetaPropertyBinding::Content::Object of
        its own, which Python owns, holding what this one holds.
        """
        return QQmlJSMetaPropertyBinding.Content.Object(self)

      def __deepcopy__(self, memo: dict) -> Object:
        """As '__copy__': C++ copies a QQmlJSMetaPropertyBinding::Content::Object whole."""
        return QQmlJSMetaPropertyBinding.Content.Object(self)

      @overload(THIS)
      def __eq__(self, b: QQmlJSMetaPropertyBinding.Content.Object) -> bool:
        """
        Calls Qt's 'bool operator==(Object a, Object b)'.

        Qt's own words:
        https://doc.qt.io/qt-6/qqmljsmetapropertybinding-content-object.html

        Parameters
        ----------

        b : QQmlJSMetaPropertyBinding.Content.Object
          Passed on as a value: Qt reads the C++
          QQmlJSMetaPropertyBinding::Content::Object, which stays Python's
          own.
        """
        #  bool operator==(Object a, Object b)
        return Rituals.callFrom(
            'QtQmlCompiler',
            'ritual_ZeqN25QQmlJSMetaPropertyBinding7Content6ObjectES1_',
            CuteMixin._valueOf(self), CuteMixin._valueOf(b),
        )

      @overload.fallback
      def __eq__(self, *args: object) -> object:
        """
        Tells Python that no function of this name takes what it was
        handed, with Python's own word for it. Python then asks the
        other side of the operator.
        """
        return NotImplemented

      @overload(THIS)
      def __ne__(self, b: QQmlJSMetaPropertyBinding.Content.Object) -> bool:
        """
        Calls Qt's 'bool operator!=(Object a, Object b)'.

        Qt's own words:
        https://doc.qt.io/qt-6/qqmljsmetapropertybinding-content-object.html

        Parameters
        ----------

        b : QQmlJSMetaPropertyBinding.Content.Object
          Passed on as a value: Qt reads the C++
          QQmlJSMetaPropertyBinding::Content::Object, which stays Python's
          own.
        """
        #  bool operator!=(Object a, Object b)
        return Rituals.callFrom(
            'QtQmlCompiler',
            'ritual_ZneN25QQmlJSMetaPropertyBinding7Content6ObjectES1_',
            CuteMixin._valueOf(self), CuteMixin._valueOf(b),
        )

      @overload.fallback
      def __ne__(self, *args: object) -> object:
        """
        Tells Python that no function of this name takes what it was
        handed, with Python's own word for it. Python then asks the
        other side of the operator.
        """
        return NotImplemented

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @overload()
      def __init__(self) -> None:
        """
        Notes what was given, for Qt's
        'QQmlJSMetaPropertyBinding::Content::Object::Object()', which is
        called at the first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qqmljsmetapropertybinding-content-object.html
        """
        #  QQmlJSMetaPropertyBinding::Content::Object::Object()
        self._noteCreation(
            QQmlJSMetaPropertyBinding.Content.Object,
            lambda: Rituals.callFrom(
                'QtQmlCompiler',
                'ritual_ZN25QQmlJSMetaPropertyBinding7Content6ObjectC1Ev',
            ))

      @overload(THIS)
      def __init__(
          self,
          other: QQmlJSMetaPropertyBinding.Content.Object,
      ) -> None:
        """
        Notes what was given, for Qt's
        'QQmlJSMetaPropertyBinding::Content::Object::Object(const
        QQmlJSMetaPropertyBinding::Content::Object &other)', which is called
        at the first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qqmljsmetapropertybinding-content-object.html

        Parameters
        ----------

        other : QQmlJSMetaPropertyBinding.Content.Object
          Passed on as a value: Qt reads the C++
          QQmlJSMetaPropertyBinding::Content::Object, which stays Python's
          own.
        """
        #  QQmlJSMetaPropertyBinding::Content::Object::Object(const
        #      QQmlJSMetaPropertyBinding::Content::Object &other)
        self._noteCreation(
            QQmlJSMetaPropertyBinding.Content.Object,
            lambda: Rituals.callFrom(
                'QtQmlCompiler',
                'ritual_ZN25QQmlJSMetaPropertyBinding7Content6ObjectC1ERKS1'
                '_',
                self._valueOf(other),
            ))

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    class RegexpLiteral(CuteMixin, metaclass=MetaCute):
      """
      The cute side of Qt's
      QQmlJSMetaPropertyBinding::Content::RegexpLiteral: a plain Python
      object standing in front of one C++
      QQmlJSMetaPropertyBinding::Content::RegexpLiteral.

      C++ hands a QQmlJSMetaPropertyBinding::Content::RegexpLiteral around as
      a copy, so every C++ QQmlJSMetaPropertyBinding::Content::RegexpLiteral
      behind a cute one is Python's own: it is removed, by the ritual named
      in '__delete_ritual__', when the cute object goes.

      What exists
      -----------

      Every function of Qt's
      QQmlJSMetaPropertyBinding::Content::RegexpLiteral that has a ritual and
      that Python can call so far, 2 names in all: '__eq__', '__ne__'. It can
      be made from Python, in 2 ways; see '__init__'. The data members of
      Qt's QQmlJSMetaPropertyBinding::Content::RegexpLiteral that Python can
      read are attributes, 1 in all: 'value'; see the section 'NAMESPACE'.

      What has a ritual and is left out, and why
      ------------------------------------------

      - Qt's
        'QQmlJSMetaPropertyBinding::Content::RegexpLiteral::~RegexpLiteral(
        )': the destructor: Python removes its C++
        QQmlJSMetaPropertyBinding::Content::RegexpLiteral by it, and has no
        other use for it.

      What to expect
      --------------

      - The C++ QQmlJSMetaPropertyBinding::Content::RegexpLiteral is created
        at the first use, not by
        'QQmlJSMetaPropertyBinding::Content::RegexpLiteral(...)'.
      - A wrong argument is refused in Python, with 'DispatchException', and
        never reaches C++.
      - None is taken wherever Qt takes an object by its address, or text as
        C has it, and is passed on as nothing. Whether Qt can do with nothing
        there is as in C++.
      - A function giving a QQmlJSMetaPropertyBinding::Content::RegexpLiteral
        back gives a copy the ritual made for Python, in a new cute
        QQmlJSMetaPropertyBinding::Content::RegexpLiteral.
      """

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      #  Class Variables
      #  The class of Qt this class stands for.
      __qt_class__ = 'QQmlJSMetaPropertyBinding::Content::RegexpLiteral'

      #  Qt's '~QQmlJSMetaPropertyBinding::Content::RegexpLiteral()'. Naming
      #  it makes this a value class: Python owns every C++
      #  QQmlJSMetaPropertyBinding::Content::RegexpLiteral behind a cute one,
      #  and removes it by this ritual.
      __delete_ritual__ = (
          'ritual_ZN25QQmlJSMetaPropertyBinding7Content13RegexpLiteralD1Ev')

      #  Fallback Variables

      #  Private Variables

      #  Public Variables
      #  The data members of Qt's
      #  QQmlJSMetaPropertyBinding::Content::RegexpLiteral, each read and
      #  written by rituals of its own. A member that is a value of a class
      #  is read in place: what reading it gives stands for the member
      #  itself, so a change made through it changes this object, as in C++.
      #  One that cannot be changed has no function writing it, and writing
      #  it is refused.
      value = Field()

      #  Virtual Variables

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @value.GET
      def _getValue(self) -> str:
        """
        Reads Qt's data member 'QString
        QQmlJSMetaPropertyBinding::Content::RegexpLiteral::value'.
        """
        #  reads the data member QString
        #      QQmlJSMetaPropertyBinding::Content::RegexpLiteral::value
        return self.uglySide.call(
            'ritual_get_25QQmlJSMetaPropertyBinding7Content13RegexpLiteral5'
            'value',
        )

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @value.SET
      def _setValue(self, value: str) -> None:
        """
        Writes Qt's data member 'QString
        QQmlJSMetaPropertyBinding::Content::RegexpLiteral::value'. Anything
        but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, str):
          raise TypeException('value', value, str)
        #  writes the data member QString
        #      QQmlJSMetaPropertyBinding::Content::RegexpLiteral::value
        self.uglySide.call(
            'ritual_set_25QQmlJSMetaPropertyBinding7Content13RegexpLiteral5'
            'value',
            value,
        )

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      def __copy__(self) -> RegexpLiteral:
        """
        Gives a new QQmlJSMetaPropertyBinding::Content::RegexpLiteral made by
        Qt's copy constructor: a C++
        QQmlJSMetaPropertyBinding::Content::RegexpLiteral of its own, which
        Python owns, holding what this one holds.
        """
        return QQmlJSMetaPropertyBinding.Content.RegexpLiteral(self)

      def __deepcopy__(self, memo: dict) -> RegexpLiteral:
        """As '__copy__': C++ copies a QQmlJSMetaPropertyBinding::Content::RegexpLiteral whole."""
        return QQmlJSMetaPropertyBinding.Content.RegexpLiteral(self)

      @overload(THIS)
      def __eq__(
          self,
          b: QQmlJSMetaPropertyBinding.Content.RegexpLiteral,
      ) -> bool:
        """
        Calls Qt's 'bool operator==(RegexpLiteral a, RegexpLiteral b)'.

        Qt's own words:
        https://doc.qt.io/qt-6/qqmljsmetapropertybinding-content-regexpliteral.html

        Parameters
        ----------

        b : QQmlJSMetaPropertyBinding.Content.RegexpLiteral
          Passed on as a value: Qt reads the C++
          QQmlJSMetaPropertyBinding::Content::RegexpLiteral, which stays
          Python's own.
        """
        #  bool operator==(RegexpLiteral a, RegexpLiteral b)
        return Rituals.callFrom(
            'QtQmlCompiler',
            'ritual_ZeqN25QQmlJSMetaPropertyBinding7Content13RegexpLiteralE'
            'S1_',
            CuteMixin._valueOf(self), CuteMixin._valueOf(b),
        )

      @overload.fallback
      def __eq__(self, *args: object) -> object:
        """
        Tells Python that no function of this name takes what it was
        handed, with Python's own word for it. Python then asks the
        other side of the operator.
        """
        return NotImplemented

      @overload(THIS)
      def __ne__(
          self,
          b: QQmlJSMetaPropertyBinding.Content.RegexpLiteral,
      ) -> bool:
        """
        Calls Qt's 'bool operator!=(RegexpLiteral a, RegexpLiteral b)'.

        Qt's own words:
        https://doc.qt.io/qt-6/qqmljsmetapropertybinding-content-regexpliteral.html

        Parameters
        ----------

        b : QQmlJSMetaPropertyBinding.Content.RegexpLiteral
          Passed on as a value: Qt reads the C++
          QQmlJSMetaPropertyBinding::Content::RegexpLiteral, which stays
          Python's own.
        """
        #  bool operator!=(RegexpLiteral a, RegexpLiteral b)
        return Rituals.callFrom(
            'QtQmlCompiler',
            'ritual_ZneN25QQmlJSMetaPropertyBinding7Content13RegexpLiteralE'
            'S1_',
            CuteMixin._valueOf(self), CuteMixin._valueOf(b),
        )

      @overload.fallback
      def __ne__(self, *args: object) -> object:
        """
        Tells Python that no function of this name takes what it was
        handed, with Python's own word for it. Python then asks the
        other side of the operator.
        """
        return NotImplemented

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @overload()
      def __init__(self) -> None:
        """
        Notes what was given, for Qt's
        'QQmlJSMetaPropertyBinding::Content::RegexpLiteral::RegexpLiteral()',
        which is called at the first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qqmljsmetapropertybinding-content-regexpliteral.html
        """
        #  QQmlJSMetaPropertyBinding::Content::RegexpLiteral::RegexpLiteral()
        self._noteCreation(
            QQmlJSMetaPropertyBinding.Content.RegexpLiteral,
            lambda: Rituals.callFrom(
                'QtQmlCompiler',
                'ritual_ZN25QQmlJSMetaPropertyBinding7Content13RegexpLitera'
                'lC1Ev',
            ))

      @overload(THIS)
      def __init__(
          self,
          other: QQmlJSMetaPropertyBinding.Content.RegexpLiteral,
      ) -> None:
        """
        Notes what was given, for Qt's
        'QQmlJSMetaPropertyBinding::Content::RegexpLiteral::RegexpLiteral(
        const QQmlJSMetaPropertyBinding::Content::RegexpLiteral &other)',
        which is called at the first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qqmljsmetapropertybinding-content-regexpliteral.html

        Parameters
        ----------

        other : QQmlJSMetaPropertyBinding.Content.RegexpLiteral
          Passed on as a value: Qt reads the C++
          QQmlJSMetaPropertyBinding::Content::RegexpLiteral, which stays
          Python's own.
        """
        #  QQmlJSMetaPropertyBinding::Content::RegexpLiteral::
        #      RegexpLiteral(const
        #      QQmlJSMetaPropertyBinding::Content::RegexpLiteral &other)
        self._noteCreation(
            QQmlJSMetaPropertyBinding.Content.RegexpLiteral,
            lambda: Rituals.callFrom(
                'QtQmlCompiler',
                'ritual_ZN25QQmlJSMetaPropertyBinding7Content13RegexpLitera'
                'lC1ERKS1_',
                self._valueOf(other),
            ))

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    class Script(CuteMixin, metaclass=MetaCute):
      """
      The cute side of Qt's QQmlJSMetaPropertyBinding::Content::Script: a
      plain Python object standing in front of one C++
      QQmlJSMetaPropertyBinding::Content::Script.

      C++ hands a QQmlJSMetaPropertyBinding::Content::Script around as a
      copy, so every C++ QQmlJSMetaPropertyBinding::Content::Script behind a
      cute one is Python's own: it is removed, by the ritual named in
      '__delete_ritual__', when the cute object goes.

      What exists
      -----------

      Every function of Qt's QQmlJSMetaPropertyBinding::Content::Script that
      has a ritual and that Python can call so far, 2 names in all: '__eq__',
      '__ne__'. It can be made from Python, in 2 ways; see '__init__'. The
      data members of Qt's QQmlJSMetaPropertyBinding::Content::Script that
      Python can read are attributes, 3 in all: 'index', 'kind', 'valueType';
      see the section 'NAMESPACE'.

      What has a ritual and is left out, and why
      ------------------------------------------

      - Qt's 'QQmlJSMetaPropertyBinding::Content::Script::~Script()': the
        destructor: Python removes its C++
        QQmlJSMetaPropertyBinding::Content::Script by it, and has no other
        use for it.

      What to expect
      --------------

      - The C++ QQmlJSMetaPropertyBinding::Content::Script is created at the
        first use, not by 'QQmlJSMetaPropertyBinding::Content::Script(...)'.
      - A wrong argument is refused in Python, with 'DispatchException', and
        never reaches C++.
      - None is taken wherever Qt takes an object by its address, or text as
        C has it, and is passed on as nothing. Whether Qt can do with nothing
        there is as in C++.
      - A function giving a QQmlJSMetaPropertyBinding::Content::Script back
        gives a copy the ritual made for Python, in a new cute
        QQmlJSMetaPropertyBinding::Content::Script.
      """

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      #  Class Variables
      #  The class of Qt this class stands for.
      __qt_class__ = 'QQmlJSMetaPropertyBinding::Content::Script'

      #  Qt's '~QQmlJSMetaPropertyBinding::Content::Script()'. Naming it
      #  makes this a value class: Python owns every C++
      #  QQmlJSMetaPropertyBinding::Content::Script behind a cute one, and
      #  removes it by this ritual.
      __delete_ritual__ = (
          'ritual_ZN25QQmlJSMetaPropertyBinding7Content6ScriptD1Ev')

      #  Fallback Variables

      #  Private Variables

      #  Public Variables
      #  The data members of Qt's QQmlJSMetaPropertyBinding::Content::Script,
      #  each read and written by rituals of its own. A member that is a
      #  value of a class is read in place: what reading it gives stands for
      #  the member itself, so a change made through it changes this object,
      #  as in C++. One that cannot be changed has no function writing it,
      #  and writing it is refused.
      index = Field()
      kind = Field()
      valueType = Field()

      #  Virtual Variables

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @index.GET
      def _getIndex(self) -> QQmlJSMetaMethod.RelativeFunctionIndex:
        """
        Reads Qt's data member 'QQmlJSMetaMethod::RelativeFunctionIndex
        QQmlJSMetaPropertyBinding::Content::Script::index'.
        """
        #  reads the data member QQmlJSMetaMethod::RelativeFunctionIndex
        #      QQmlJSMetaPropertyBinding::Content::Script::index
        return QQmlJSMetaMethod.RelativeFunctionIndex(self.uglySide.call(
            'ritual_get_25QQmlJSMetaPropertyBinding7Content6Script5index',
        ))

      @kind.GET
      def _getKind(self) -> QQmlSA.ScriptBindingKind:
        """
        Reads Qt's data member 'QQmlJSMetaPropertyBinding::ScriptBindingKind
        QQmlJSMetaPropertyBinding::Content::Script::kind'.
        """
        #  reads the data member ScriptBindingKind
        #      QQmlJSMetaPropertyBinding::Content::Script::kind
        return QQmlSA.ScriptBindingKind(self.uglySide.call(
            'ritual_get_25QQmlJSMetaPropertyBinding7Content6Script4kind',
        ))

      @valueType.GET
      def _getValueType(self) -> ScriptBindingValueType:
        """
        Reads Qt's data member 'ScriptBindingValueType
        QQmlJSMetaPropertyBinding::Content::Script::valueType'.
        """
        #  reads the data member ScriptBindingValueType
        #      QQmlJSMetaPropertyBinding::Content::Script::valueType
        return ScriptBindingValueType(self.uglySide.call(
            'ritual_get_25QQmlJSMetaPropertyBinding7Content6Script9valueTyp'
            'e',
        ))

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @index.SET
      def _setIndex(
          self,
          value: QQmlJSMetaMethod.RelativeFunctionIndex,
      ) -> None:
        """
        Writes Qt's data member 'QQmlJSMetaMethod::RelativeFunctionIndex
        QQmlJSMetaPropertyBinding::Content::Script::index'. Anything but what
        the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, QQmlJSMetaMethod.RelativeFunctionIndex):
          raise TypeException(
              'index', value, QQmlJSMetaMethod.RelativeFunctionIndex)
        #  writes the data member QQmlJSMetaMethod::RelativeFunctionIndex
        #      QQmlJSMetaPropertyBinding::Content::Script::index
        self.uglySide.call(
            'ritual_set_25QQmlJSMetaPropertyBinding7Content6Script5index',
            value.value,
        )

      @kind.SET
      def _setKind(self, value: QQmlSA.ScriptBindingKind) -> None:
        """
        Writes Qt's data member 'QQmlJSMetaPropertyBinding::ScriptBindingKind
        QQmlJSMetaPropertyBinding::Content::Script::kind'. Anything but what
        the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, QQmlSA.ScriptBindingKind):
          raise TypeException('kind', value, QQmlSA.ScriptBindingKind)
        #  writes the data member ScriptBindingKind
        #      QQmlJSMetaPropertyBinding::Content::Script::kind
        self.uglySide.call(
            'ritual_set_25QQmlJSMetaPropertyBinding7Content6Script4kind',
            value.value,
        )

      @valueType.SET
      def _setValueType(self, value: ScriptBindingValueType) -> None:
        """
        Writes Qt's data member 'ScriptBindingValueType
        QQmlJSMetaPropertyBinding::Content::Script::valueType'. Anything but
        what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, ScriptBindingValueType):
          raise TypeException('valueType', value, ScriptBindingValueType)
        #  writes the data member ScriptBindingValueType
        #      QQmlJSMetaPropertyBinding::Content::Script::valueType
        self.uglySide.call(
            'ritual_set_25QQmlJSMetaPropertyBinding7Content6Script9valueTyp'
            'e',
            value.value,
        )

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      def __copy__(self) -> Script:
        """
        Gives a new QQmlJSMetaPropertyBinding::Content::Script made by Qt's
        copy constructor: a C++ QQmlJSMetaPropertyBinding::Content::Script of
        its own, which Python owns, holding what this one holds.
        """
        return QQmlJSMetaPropertyBinding.Content.Script(self)

      def __deepcopy__(self, memo: dict) -> Script:
        """As '__copy__': C++ copies a QQmlJSMetaPropertyBinding::Content::Script whole."""
        return QQmlJSMetaPropertyBinding.Content.Script(self)

      @overload(THIS)
      def __eq__(self, b: QQmlJSMetaPropertyBinding.Content.Script) -> bool:
        """
        Calls Qt's 'bool operator==(Script a, Script b)'.

        Qt's own words:
        https://doc.qt.io/qt-6/qqmljsmetapropertybinding-content-script.html

        Parameters
        ----------

        b : QQmlJSMetaPropertyBinding.Content.Script
          Passed on as a value: Qt reads the C++
          QQmlJSMetaPropertyBinding::Content::Script, which stays Python's
          own.
        """
        #  bool operator==(Script a, Script b)
        return Rituals.callFrom(
            'QtQmlCompiler',
            'ritual_ZeqN25QQmlJSMetaPropertyBinding7Content6ScriptES1_',
            CuteMixin._valueOf(self), CuteMixin._valueOf(b),
        )

      @overload.fallback
      def __eq__(self, *args: object) -> object:
        """
        Tells Python that no function of this name takes what it was
        handed, with Python's own word for it. Python then asks the
        other side of the operator.
        """
        return NotImplemented

      @overload(THIS)
      def __ne__(self, b: QQmlJSMetaPropertyBinding.Content.Script) -> bool:
        """
        Calls Qt's 'bool operator!=(Script a, Script b)'.

        Qt's own words:
        https://doc.qt.io/qt-6/qqmljsmetapropertybinding-content-script.html

        Parameters
        ----------

        b : QQmlJSMetaPropertyBinding.Content.Script
          Passed on as a value: Qt reads the C++
          QQmlJSMetaPropertyBinding::Content::Script, which stays Python's
          own.
        """
        #  bool operator!=(Script a, Script b)
        return Rituals.callFrom(
            'QtQmlCompiler',
            'ritual_ZneN25QQmlJSMetaPropertyBinding7Content6ScriptES1_',
            CuteMixin._valueOf(self), CuteMixin._valueOf(b),
        )

      @overload.fallback
      def __ne__(self, *args: object) -> object:
        """
        Tells Python that no function of this name takes what it was
        handed, with Python's own word for it. Python then asks the
        other side of the operator.
        """
        return NotImplemented

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @overload()
      def __init__(self) -> None:
        """
        Notes what was given, for Qt's
        'QQmlJSMetaPropertyBinding::Content::Script::Script()', which is
        called at the first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qqmljsmetapropertybinding-content-script.html
        """
        #  QQmlJSMetaPropertyBinding::Content::Script::Script()
        self._noteCreation(
            QQmlJSMetaPropertyBinding.Content.Script,
            lambda: Rituals.callFrom(
                'QtQmlCompiler',
                'ritual_ZN25QQmlJSMetaPropertyBinding7Content6ScriptC1Ev',
            ))

      @overload(THIS)
      def __init__(
          self,
          other: QQmlJSMetaPropertyBinding.Content.Script,
      ) -> None:
        """
        Notes what was given, for Qt's
        'QQmlJSMetaPropertyBinding::Content::Script::Script(const
        QQmlJSMetaPropertyBinding::Content::Script &other)', which is called
        at the first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qqmljsmetapropertybinding-content-script.html

        Parameters
        ----------

        other : QQmlJSMetaPropertyBinding.Content.Script
          Passed on as a value: Qt reads the C++
          QQmlJSMetaPropertyBinding::Content::Script, which stays Python's
          own.
        """
        #  QQmlJSMetaPropertyBinding::Content::Script::Script(const
        #      QQmlJSMetaPropertyBinding::Content::Script &other)
        self._noteCreation(
            QQmlJSMetaPropertyBinding.Content.Script,
            lambda: Rituals.callFrom(
                'QtQmlCompiler',
                'ritual_ZN25QQmlJSMetaPropertyBinding7Content6ScriptC1ERKS1'
                '_',
                self._valueOf(other),
            ))

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    class StringLiteral(CuteMixin, metaclass=MetaCute):
      """
      The cute side of Qt's
      QQmlJSMetaPropertyBinding::Content::StringLiteral: a plain Python
      object standing in front of one C++
      QQmlJSMetaPropertyBinding::Content::StringLiteral.

      C++ hands a QQmlJSMetaPropertyBinding::Content::StringLiteral around as
      a copy, so every C++ QQmlJSMetaPropertyBinding::Content::StringLiteral
      behind a cute one is Python's own: it is removed, by the ritual named
      in '__delete_ritual__', when the cute object goes.

      What exists
      -----------

      Every function of Qt's
      QQmlJSMetaPropertyBinding::Content::StringLiteral that has a ritual and
      that Python can call so far, 2 names in all: '__eq__', '__ne__'. It can
      be made from Python, in 2 ways; see '__init__'. The data members of
      Qt's QQmlJSMetaPropertyBinding::Content::StringLiteral that Python can
      read are attributes, 1 in all: 'value'; see the section 'NAMESPACE'.

      What has a ritual and is left out, and why
      ------------------------------------------

      - Qt's
        'QQmlJSMetaPropertyBinding::Content::StringLiteral::~StringLiteral(
        )': the destructor: Python removes its C++
        QQmlJSMetaPropertyBinding::Content::StringLiteral by it, and has no
        other use for it.

      What to expect
      --------------

      - The C++ QQmlJSMetaPropertyBinding::Content::StringLiteral is created
        at the first use, not by
        'QQmlJSMetaPropertyBinding::Content::StringLiteral(...)'.
      - A wrong argument is refused in Python, with 'DispatchException', and
        never reaches C++.
      - None is taken wherever Qt takes an object by its address, or text as
        C has it, and is passed on as nothing. Whether Qt can do with nothing
        there is as in C++.
      - A function giving a QQmlJSMetaPropertyBinding::Content::StringLiteral
        back gives a copy the ritual made for Python, in a new cute
        QQmlJSMetaPropertyBinding::Content::StringLiteral.
      """

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      #  Class Variables
      #  The class of Qt this class stands for.
      __qt_class__ = 'QQmlJSMetaPropertyBinding::Content::StringLiteral'

      #  Qt's '~QQmlJSMetaPropertyBinding::Content::StringLiteral()'. Naming
      #  it makes this a value class: Python owns every C++
      #  QQmlJSMetaPropertyBinding::Content::StringLiteral behind a cute one,
      #  and removes it by this ritual.
      __delete_ritual__ = (
          'ritual_ZN25QQmlJSMetaPropertyBinding7Content13StringLiteralD1Ev')

      #  Fallback Variables

      #  Private Variables

      #  Public Variables
      #  The data members of Qt's
      #  QQmlJSMetaPropertyBinding::Content::StringLiteral, each read and
      #  written by rituals of its own. A member that is a value of a class
      #  is read in place: what reading it gives stands for the member
      #  itself, so a change made through it changes this object, as in C++.
      #  One that cannot be changed has no function writing it, and writing
      #  it is refused.
      value = Field()

      #  Virtual Variables

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @value.GET
      def _getValue(self) -> str:
        """
        Reads Qt's data member 'QString
        QQmlJSMetaPropertyBinding::Content::StringLiteral::value'.
        """
        #  reads the data member QString
        #      QQmlJSMetaPropertyBinding::Content::StringLiteral::value
        return self.uglySide.call(
            'ritual_get_25QQmlJSMetaPropertyBinding7Content13StringLiteral5'
            'value',
        )

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @value.SET
      def _setValue(self, value: str) -> None:
        """
        Writes Qt's data member 'QString
        QQmlJSMetaPropertyBinding::Content::StringLiteral::value'. Anything
        but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, str):
          raise TypeException('value', value, str)
        #  writes the data member QString
        #      QQmlJSMetaPropertyBinding::Content::StringLiteral::value
        self.uglySide.call(
            'ritual_set_25QQmlJSMetaPropertyBinding7Content13StringLiteral5'
            'value',
            value,
        )

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      def __copy__(self) -> StringLiteral:
        """
        Gives a new QQmlJSMetaPropertyBinding::Content::StringLiteral made by
        Qt's copy constructor: a C++
        QQmlJSMetaPropertyBinding::Content::StringLiteral of its own, which
        Python owns, holding what this one holds.
        """
        return QQmlJSMetaPropertyBinding.Content.StringLiteral(self)

      def __deepcopy__(self, memo: dict) -> StringLiteral:
        """As '__copy__': C++ copies a QQmlJSMetaPropertyBinding::Content::StringLiteral whole."""
        return QQmlJSMetaPropertyBinding.Content.StringLiteral(self)

      @overload(THIS)
      def __eq__(
          self,
          b: QQmlJSMetaPropertyBinding.Content.StringLiteral,
      ) -> bool:
        """
        Calls Qt's 'bool operator==(StringLiteral a, StringLiteral b)'.

        Qt's own words:
        https://doc.qt.io/qt-6/qqmljsmetapropertybinding-content-stringliteral.html

        Parameters
        ----------

        b : QQmlJSMetaPropertyBinding.Content.StringLiteral
          Passed on as a value: Qt reads the C++
          QQmlJSMetaPropertyBinding::Content::StringLiteral, which stays
          Python's own.
        """
        #  bool operator==(StringLiteral a, StringLiteral b)
        return Rituals.callFrom(
            'QtQmlCompiler',
            'ritual_ZeqN25QQmlJSMetaPropertyBinding7Content13StringLiteralE'
            'S1_',
            CuteMixin._valueOf(self), CuteMixin._valueOf(b),
        )

      @overload.fallback
      def __eq__(self, *args: object) -> object:
        """
        Tells Python that no function of this name takes what it was
        handed, with Python's own word for it. Python then asks the
        other side of the operator.
        """
        return NotImplemented

      @overload(THIS)
      def __ne__(
          self,
          b: QQmlJSMetaPropertyBinding.Content.StringLiteral,
      ) -> bool:
        """
        Calls Qt's 'bool operator!=(StringLiteral a, StringLiteral b)'.

        Qt's own words:
        https://doc.qt.io/qt-6/qqmljsmetapropertybinding-content-stringliteral.html

        Parameters
        ----------

        b : QQmlJSMetaPropertyBinding.Content.StringLiteral
          Passed on as a value: Qt reads the C++
          QQmlJSMetaPropertyBinding::Content::StringLiteral, which stays
          Python's own.
        """
        #  bool operator!=(StringLiteral a, StringLiteral b)
        return Rituals.callFrom(
            'QtQmlCompiler',
            'ritual_ZneN25QQmlJSMetaPropertyBinding7Content13StringLiteralE'
            'S1_',
            CuteMixin._valueOf(self), CuteMixin._valueOf(b),
        )

      @overload.fallback
      def __ne__(self, *args: object) -> object:
        """
        Tells Python that no function of this name takes what it was
        handed, with Python's own word for it. Python then asks the
        other side of the operator.
        """
        return NotImplemented

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @overload()
      def __init__(self) -> None:
        """
        Notes what was given, for Qt's
        'QQmlJSMetaPropertyBinding::Content::StringLiteral::StringLiteral()',
        which is called at the first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qqmljsmetapropertybinding-content-stringliteral.html
        """
        #  QQmlJSMetaPropertyBinding::Content::StringLiteral::StringLiteral()
        self._noteCreation(
            QQmlJSMetaPropertyBinding.Content.StringLiteral,
            lambda: Rituals.callFrom(
                'QtQmlCompiler',
                'ritual_ZN25QQmlJSMetaPropertyBinding7Content13StringLitera'
                'lC1Ev',
            ))

      @overload(THIS)
      def __init__(
          self,
          other: QQmlJSMetaPropertyBinding.Content.StringLiteral,
      ) -> None:
        """
        Notes what was given, for Qt's
        'QQmlJSMetaPropertyBinding::Content::StringLiteral::StringLiteral(
        const QQmlJSMetaPropertyBinding::Content::StringLiteral &other)',
        which is called at the first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qqmljsmetapropertybinding-content-stringliteral.html

        Parameters
        ----------

        other : QQmlJSMetaPropertyBinding.Content.StringLiteral
          Passed on as a value: Qt reads the C++
          QQmlJSMetaPropertyBinding::Content::StringLiteral, which stays
          Python's own.
        """
        #  QQmlJSMetaPropertyBinding::Content::StringLiteral::
        #      StringLiteral(const
        #      QQmlJSMetaPropertyBinding::Content::StringLiteral &other)
        self._noteCreation(
            QQmlJSMetaPropertyBinding.Content.StringLiteral,
            lambda: Rituals.callFrom(
                'QtQmlCompiler',
                'ritual_ZN25QQmlJSMetaPropertyBinding7Content13StringLitera'
                'lC1ERKS1_',
                self._valueOf(other),
            ))

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    class TranslationById(CuteMixin, metaclass=MetaCute):
      """
      The cute side of Qt's
      QQmlJSMetaPropertyBinding::Content::TranslationById: a plain Python
      object standing in front of one C++
      QQmlJSMetaPropertyBinding::Content::TranslationById.

      C++ hands a QQmlJSMetaPropertyBinding::Content::TranslationById around
      as a copy, so every C++
      QQmlJSMetaPropertyBinding::Content::TranslationById behind a cute one
      is Python's own: it is removed, by the ritual named in
      '__delete_ritual__', when the cute object goes.

      What exists
      -----------

      Every function of Qt's
      QQmlJSMetaPropertyBinding::Content::TranslationById that has a ritual
      and that Python can call so far, 2 names in all: '__eq__', '__ne__'. It
      can be made from Python, in 2 ways; see '__init__'. The data members of
      Qt's QQmlJSMetaPropertyBinding::Content::TranslationById that Python
      can read are attributes, 2 in all: 'id', 'number'; see the section
      'NAMESPACE'.

      What has a ritual and is left out, and why
      ------------------------------------------

      - Qt's 'QQmlJSMetaPropertyBinding::Content::TranslationById::
        ~TranslationById()': the destructor: Python removes its C++
        QQmlJSMetaPropertyBinding::Content::TranslationById by it, and has no
        other use for it.

      What to expect
      --------------

      - The C++ QQmlJSMetaPropertyBinding::Content::TranslationById is
        created at the first use, not by
        'QQmlJSMetaPropertyBinding::Content::TranslationById(...)'.
      - A wrong argument is refused in Python, with 'DispatchException', and
        never reaches C++.
      - None is taken wherever Qt takes an object by its address, or text as
        C has it, and is passed on as nothing. Whether Qt can do with nothing
        there is as in C++.
      - A function giving a
        QQmlJSMetaPropertyBinding::Content::TranslationById back gives a copy
        the ritual made for Python, in a new cute
        QQmlJSMetaPropertyBinding::Content::TranslationById.
      """

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      #  Class Variables
      #  The class of Qt this class stands for.
      __qt_class__ = 'QQmlJSMetaPropertyBinding::Content::TranslationById'

      #  Qt's '~QQmlJSMetaPropertyBinding::Content::TranslationById()'.
      #  Naming it makes this a value class: Python owns every C++
      #  QQmlJSMetaPropertyBinding::Content::TranslationById behind a cute
      #  one, and removes it by this ritual.
      __delete_ritual__ = (
          'ritual_ZN25QQmlJSMetaPropertyBinding7Content15TranslationByIdD1Ev')

      #  Fallback Variables

      #  Private Variables

      #  Public Variables
      #  The data members of Qt's
      #  QQmlJSMetaPropertyBinding::Content::TranslationById, each read and
      #  written by rituals of its own. A member that is a value of a class
      #  is read in place: what reading it gives stands for the member
      #  itself, so a change made through it changes this object, as in C++.
      #  One that cannot be changed has no function writing it, and writing
      #  it is refused.
      id = Field()
      number = Field()

      #  Virtual Variables

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @id.GET
      def _getId(self) -> str:
        """
        Reads Qt's data member 'QString
        QQmlJSMetaPropertyBinding::Content::TranslationById::id'.
        """
        #  reads the data member QString
        #      QQmlJSMetaPropertyBinding::Content::TranslationById::id
        return self.uglySide.call(
            'ritual_get_25QQmlJSMetaPropertyBinding7Content15TranslationByI'
            'd2id',
        )

      @number.GET
      def _getNumber(self) -> int:
        """
        Reads Qt's data member 'int
        QQmlJSMetaPropertyBinding::Content::TranslationById::number'.
        """
        #  reads the data member int
        #      QQmlJSMetaPropertyBinding::Content::TranslationById::number
        return self.uglySide.call(
            'ritual_get_25QQmlJSMetaPropertyBinding7Content15TranslationByI'
            'd6number',
        )

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @id.SET
      def _setId(self, value: str) -> None:
        """
        Writes Qt's data member 'QString
        QQmlJSMetaPropertyBinding::Content::TranslationById::id'. Anything
        but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, str):
          raise TypeException('id', value, str)
        #  writes the data member QString
        #      QQmlJSMetaPropertyBinding::Content::TranslationById::id
        self.uglySide.call(
            'ritual_set_25QQmlJSMetaPropertyBinding7Content15TranslationByI'
            'd2id',
            value,
        )

      @number.SET
      def _setNumber(self, value: int) -> None:
        """
        Writes Qt's data member 'int
        QQmlJSMetaPropertyBinding::Content::TranslationById::number'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, int):
          raise TypeException('number', value, int)
        #  writes the data member int
        #      QQmlJSMetaPropertyBinding::Content::TranslationById::number
        self.uglySide.call(
            'ritual_set_25QQmlJSMetaPropertyBinding7Content15TranslationByI'
            'd6number',
            value,
        )

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      def __copy__(self) -> TranslationById:
        """
        Gives a new QQmlJSMetaPropertyBinding::Content::TranslationById made
        by Qt's copy constructor: a C++
        QQmlJSMetaPropertyBinding::Content::TranslationById of its own, which
        Python owns, holding what this one holds.
        """
        return QQmlJSMetaPropertyBinding.Content.TranslationById(self)

      def __deepcopy__(self, memo: dict) -> TranslationById:
        """As '__copy__': C++ copies a QQmlJSMetaPropertyBinding::Content::TranslationById whole."""
        return QQmlJSMetaPropertyBinding.Content.TranslationById(self)

      @overload(THIS)
      def __eq__(
          self,
          b: QQmlJSMetaPropertyBinding.Content.TranslationById,
      ) -> bool:
        """
        Calls Qt's 'bool operator==(TranslationById a, TranslationById b)'.

        Qt's own words:
        https://doc.qt.io/qt-6/qqmljsmetapropertybinding-content-translationbyid.html

        Parameters
        ----------

        b : QQmlJSMetaPropertyBinding.Content.TranslationById
          Passed on as a value: Qt reads the C++
          QQmlJSMetaPropertyBinding::Content::TranslationById, which stays
          Python's own.
        """
        #  bool operator==(TranslationById a, TranslationById b)
        return Rituals.callFrom(
            'QtQmlCompiler',
            'ritual_ZeqN25QQmlJSMetaPropertyBinding7Content15TranslationByI'
            'dES1_',
            CuteMixin._valueOf(self), CuteMixin._valueOf(b),
        )

      @overload.fallback
      def __eq__(self, *args: object) -> object:
        """
        Tells Python that no function of this name takes what it was
        handed, with Python's own word for it. Python then asks the
        other side of the operator.
        """
        return NotImplemented

      @overload(THIS)
      def __ne__(
          self,
          b: QQmlJSMetaPropertyBinding.Content.TranslationById,
      ) -> bool:
        """
        Calls Qt's 'bool operator!=(TranslationById a, TranslationById b)'.

        Qt's own words:
        https://doc.qt.io/qt-6/qqmljsmetapropertybinding-content-translationbyid.html

        Parameters
        ----------

        b : QQmlJSMetaPropertyBinding.Content.TranslationById
          Passed on as a value: Qt reads the C++
          QQmlJSMetaPropertyBinding::Content::TranslationById, which stays
          Python's own.
        """
        #  bool operator!=(TranslationById a, TranslationById b)
        return Rituals.callFrom(
            'QtQmlCompiler',
            'ritual_ZneN25QQmlJSMetaPropertyBinding7Content15TranslationByI'
            'dES1_',
            CuteMixin._valueOf(self), CuteMixin._valueOf(b),
        )

      @overload.fallback
      def __ne__(self, *args: object) -> object:
        """
        Tells Python that no function of this name takes what it was
        handed, with Python's own word for it. Python then asks the
        other side of the operator.
        """
        return NotImplemented

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @overload()
      def __init__(self) -> None:
        """
        Notes what was given, for Qt's
        'QQmlJSMetaPropertyBinding::Content::TranslationById::
        TranslationById()', which is called at the first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qqmljsmetapropertybinding-content-translationbyid.html
        """
        #  QQmlJSMetaPropertyBinding::Content::TranslationById::
        #      TranslationById()
        self._noteCreation(
            QQmlJSMetaPropertyBinding.Content.TranslationById,
            lambda: Rituals.callFrom(
                'QtQmlCompiler',
                'ritual_ZN25QQmlJSMetaPropertyBinding7Content15TranslationB'
                'yIdC1Ev',
            ))

      @overload(THIS)
      def __init__(
          self,
          other: QQmlJSMetaPropertyBinding.Content.TranslationById,
      ) -> None:
        """
        Notes what was given, for Qt's
        'QQmlJSMetaPropertyBinding::Content::TranslationById::
        TranslationById(const
        QQmlJSMetaPropertyBinding::Content::TranslationById &other)', which
        is called at the first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qqmljsmetapropertybinding-content-translationbyid.html

        Parameters
        ----------

        other : QQmlJSMetaPropertyBinding.Content.TranslationById
          Passed on as a value: Qt reads the C++
          QQmlJSMetaPropertyBinding::Content::TranslationById, which stays
          Python's own.
        """
        #  QQmlJSMetaPropertyBinding::Content::TranslationById::
        #      TranslationById(const
        #      QQmlJSMetaPropertyBinding::Content::TranslationById &other)
        self._noteCreation(
            QQmlJSMetaPropertyBinding.Content.TranslationById,
            lambda: Rituals.callFrom(
                'QtQmlCompiler',
                'ritual_ZN25QQmlJSMetaPropertyBinding7Content15TranslationB'
                'yIdC1ERKS1_',
                self._valueOf(other),
            ))

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    class TranslationString(CuteMixin, metaclass=MetaCute):
      """
      The cute side of Qt's
      QQmlJSMetaPropertyBinding::Content::TranslationString: a plain Python
      object standing in front of one C++
      QQmlJSMetaPropertyBinding::Content::TranslationString.

      C++ hands a QQmlJSMetaPropertyBinding::Content::TranslationString
      around as a copy, so every C++
      QQmlJSMetaPropertyBinding::Content::TranslationString behind a cute one
      is Python's own: it is removed, by the ritual named in
      '__delete_ritual__', when the cute object goes.

      What exists
      -----------

      Every function of Qt's
      QQmlJSMetaPropertyBinding::Content::TranslationString that has a ritual
      and that Python can call so far, 2 names in all: '__eq__', '__ne__'. It
      can be made from Python, in 2 ways; see '__init__'. The data members of
      Qt's QQmlJSMetaPropertyBinding::Content::TranslationString that Python
      can read are attributes, 4 in all: 'text', 'comment', 'context',
      'number'; see the section 'NAMESPACE'.

      What has a ritual and is left out, and why
      ------------------------------------------

      - Qt's 'QQmlJSMetaPropertyBinding::Content::TranslationString::
        ~TranslationString()': the destructor: Python removes its C++
        QQmlJSMetaPropertyBinding::Content::TranslationString by it, and has
        no other use for it.

      What to expect
      --------------

      - The C++ QQmlJSMetaPropertyBinding::Content::TranslationString is
        created at the first use, not by
        'QQmlJSMetaPropertyBinding::Content::TranslationString(...)'.
      - A wrong argument is refused in Python, with 'DispatchException', and
        never reaches C++.
      - None is taken wherever Qt takes an object by its address, or text as
        C has it, and is passed on as nothing. Whether Qt can do with nothing
        there is as in C++.
      - A function giving a
        QQmlJSMetaPropertyBinding::Content::TranslationString back gives a
        copy the ritual made for Python, in a new cute
        QQmlJSMetaPropertyBinding::Content::TranslationString.
      """

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      #  Class Variables
      #  The class of Qt this class stands for.
      __qt_class__ = 'QQmlJSMetaPropertyBinding::Content::TranslationString'

      #  Qt's '~QQmlJSMetaPropertyBinding::Content::TranslationString()'.
      #  Naming it makes this a value class: Python owns every C++
      #  QQmlJSMetaPropertyBinding::Content::TranslationString behind a cute
      #  one, and removes it by this ritual.
      __delete_ritual__ = (
          'ritual_ZN25QQmlJSMetaPropertyBinding7Content17TranslationStringD1Ev')

      #  Fallback Variables

      #  Private Variables

      #  Public Variables
      #  The data members of Qt's
      #  QQmlJSMetaPropertyBinding::Content::TranslationString, each read and
      #  written by rituals of its own. A member that is a value of a class
      #  is read in place: what reading it gives stands for the member
      #  itself, so a change made through it changes this object, as in C++.
      #  One that cannot be changed has no function writing it, and writing
      #  it is refused.
      text = Field()
      comment = Field()
      context = Field()
      number = Field()

      #  Virtual Variables

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @text.GET
      def _getText(self) -> str:
        """
        Reads Qt's data member 'QString
        QQmlJSMetaPropertyBinding::Content::TranslationString::text'.
        """
        #  reads the data member QString
        #      QQmlJSMetaPropertyBinding::Content::TranslationString::text
        return self.uglySide.call(
            'ritual_get_25QQmlJSMetaPropertyBinding7Content17TranslationStr'
            'ing4text',
        )

      @comment.GET
      def _getComment(self) -> str:
        """
        Reads Qt's data member 'QString
        QQmlJSMetaPropertyBinding::Content::TranslationString::comment'.
        """
        #  reads the data member QString
        #      QQmlJSMetaPropertyBinding::Content::TranslationString::comment
        return self.uglySide.call(
            'ritual_get_25QQmlJSMetaPropertyBinding7Content17TranslationStr'
            'ing7comment',
        )

      @context.GET
      def _getContext(self) -> str:
        """
        Reads Qt's data member 'QString
        QQmlJSMetaPropertyBinding::Content::TranslationString::context'.
        """
        #  reads the data member QString
        #      QQmlJSMetaPropertyBinding::Content::TranslationString::context
        return self.uglySide.call(
            'ritual_get_25QQmlJSMetaPropertyBinding7Content17TranslationStr'
            'ing7context',
        )

      @number.GET
      def _getNumber(self) -> int:
        """
        Reads Qt's data member 'int
        QQmlJSMetaPropertyBinding::Content::TranslationString::number'.
        """
        #  reads the data member int
        #      QQmlJSMetaPropertyBinding::Content::TranslationString::number
        return self.uglySide.call(
            'ritual_get_25QQmlJSMetaPropertyBinding7Content17TranslationStr'
            'ing6number',
        )

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @text.SET
      def _setText(self, value: str) -> None:
        """
        Writes Qt's data member 'QString
        QQmlJSMetaPropertyBinding::Content::TranslationString::text'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, str):
          raise TypeException('text', value, str)
        #  writes the data member QString
        #      QQmlJSMetaPropertyBinding::Content::TranslationString::text
        self.uglySide.call(
            'ritual_set_25QQmlJSMetaPropertyBinding7Content17TranslationStr'
            'ing4text',
            value,
        )

      @comment.SET
      def _setComment(self, value: str) -> None:
        """
        Writes Qt's data member 'QString
        QQmlJSMetaPropertyBinding::Content::TranslationString::comment'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, str):
          raise TypeException('comment', value, str)
        #  writes the data member QString
        #      QQmlJSMetaPropertyBinding::Content::TranslationString::comment
        self.uglySide.call(
            'ritual_set_25QQmlJSMetaPropertyBinding7Content17TranslationStr'
            'ing7comment',
            value,
        )

      @context.SET
      def _setContext(self, value: str) -> None:
        """
        Writes Qt's data member 'QString
        QQmlJSMetaPropertyBinding::Content::TranslationString::context'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, str):
          raise TypeException('context', value, str)
        #  writes the data member QString
        #      QQmlJSMetaPropertyBinding::Content::TranslationString::context
        self.uglySide.call(
            'ritual_set_25QQmlJSMetaPropertyBinding7Content17TranslationStr'
            'ing7context',
            value,
        )

      @number.SET
      def _setNumber(self, value: int) -> None:
        """
        Writes Qt's data member 'int
        QQmlJSMetaPropertyBinding::Content::TranslationString::number'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, int):
          raise TypeException('number', value, int)
        #  writes the data member int
        #      QQmlJSMetaPropertyBinding::Content::TranslationString::number
        self.uglySide.call(
            'ritual_set_25QQmlJSMetaPropertyBinding7Content17TranslationStr'
            'ing6number',
            value,
        )

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      def __copy__(self) -> TranslationString:
        """
        Gives a new QQmlJSMetaPropertyBinding::Content::TranslationString
        made by Qt's copy constructor: a C++
        QQmlJSMetaPropertyBinding::Content::TranslationString of its own,
        which Python owns, holding what this one holds.
        """
        return QQmlJSMetaPropertyBinding.Content.TranslationString(self)

      def __deepcopy__(self, memo: dict) -> TranslationString:
        """As '__copy__': C++ copies a QQmlJSMetaPropertyBinding::Content::TranslationString whole."""
        return QQmlJSMetaPropertyBinding.Content.TranslationString(self)

      @overload(THIS)
      def __eq__(
          self,
          b: QQmlJSMetaPropertyBinding.Content.TranslationString,
      ) -> bool:
        """
        Calls Qt's 'bool operator==(TranslationString a, TranslationString
        b)'.

        Qt's own words:
        https://doc.qt.io/qt-6/qqmljsmetapropertybinding-content-translationstring.html

        Parameters
        ----------

        b : QQmlJSMetaPropertyBinding.Content.TranslationString
          Passed on as a value: Qt reads the C++
          QQmlJSMetaPropertyBinding::Content::TranslationString, which stays
          Python's own.
        """
        #  bool operator==(TranslationString a, TranslationString b)
        return Rituals.callFrom(
            'QtQmlCompiler',
            'ritual_ZeqN25QQmlJSMetaPropertyBinding7Content17TranslationStr'
            'ingES1_',
            CuteMixin._valueOf(self), CuteMixin._valueOf(b),
        )

      @overload.fallback
      def __eq__(self, *args: object) -> object:
        """
        Tells Python that no function of this name takes what it was
        handed, with Python's own word for it. Python then asks the
        other side of the operator.
        """
        return NotImplemented

      @overload(THIS)
      def __ne__(
          self,
          b: QQmlJSMetaPropertyBinding.Content.TranslationString,
      ) -> bool:
        """
        Calls Qt's 'bool operator!=(TranslationString a, TranslationString
        b)'.

        Qt's own words:
        https://doc.qt.io/qt-6/qqmljsmetapropertybinding-content-translationstring.html

        Parameters
        ----------

        b : QQmlJSMetaPropertyBinding.Content.TranslationString
          Passed on as a value: Qt reads the C++
          QQmlJSMetaPropertyBinding::Content::TranslationString, which stays
          Python's own.
        """
        #  bool operator!=(TranslationString a, TranslationString b)
        return Rituals.callFrom(
            'QtQmlCompiler',
            'ritual_ZneN25QQmlJSMetaPropertyBinding7Content17TranslationStr'
            'ingES1_',
            CuteMixin._valueOf(self), CuteMixin._valueOf(b),
        )

      @overload.fallback
      def __ne__(self, *args: object) -> object:
        """
        Tells Python that no function of this name takes what it was
        handed, with Python's own word for it. Python then asks the
        other side of the operator.
        """
        return NotImplemented

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @overload()
      def __init__(self) -> None:
        """
        Notes what was given, for Qt's
        'QQmlJSMetaPropertyBinding::Content::TranslationString::
        TranslationString()', which is called at the first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qqmljsmetapropertybinding-content-translationstring.html
        """
        #  QQmlJSMetaPropertyBinding::Content::TranslationString::
        #      TranslationString()
        self._noteCreation(
            QQmlJSMetaPropertyBinding.Content.TranslationString,
            lambda: Rituals.callFrom(
                'QtQmlCompiler',
                'ritual_ZN25QQmlJSMetaPropertyBinding7Content17TranslationS'
                'tringC1Ev',
            ))

      @overload(THIS)
      def __init__(
          self,
          other: QQmlJSMetaPropertyBinding.Content.TranslationString,
      ) -> None:
        """
        Notes what was given, for Qt's
        'QQmlJSMetaPropertyBinding::Content::TranslationString::
        TranslationString(const
        QQmlJSMetaPropertyBinding::Content::TranslationString &other)', which
        is called at the first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qqmljsmetapropertybinding-content-translationstring.html

        Parameters
        ----------

        other : QQmlJSMetaPropertyBinding.Content.TranslationString
          Passed on as a value: Qt reads the C++
          QQmlJSMetaPropertyBinding::Content::TranslationString, which stays
          Python's own.
        """
        #  QQmlJSMetaPropertyBinding::Content::TranslationString::
        #      TranslationString(const
        #      QQmlJSMetaPropertyBinding::Content::TranslationString &other)
        self._noteCreation(
            QQmlJSMetaPropertyBinding.Content.TranslationString,
            lambda: Rituals.callFrom(
                'QtQmlCompiler',
                'ritual_ZN25QQmlJSMetaPropertyBinding7Content17TranslationS'
                'tringC1ERKS1_',
                self._valueOf(other),
            ))

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    class ValueSource(CuteMixin, metaclass=MetaCute):
      """
      The cute side of Qt's QQmlJSMetaPropertyBinding::Content::ValueSource:
      a plain Python object standing in front of one C++
      QQmlJSMetaPropertyBinding::Content::ValueSource.

      C++ hands a QQmlJSMetaPropertyBinding::Content::ValueSource around as a
      copy, so every C++ QQmlJSMetaPropertyBinding::Content::ValueSource
      behind a cute one is Python's own: it is removed, by the ritual named
      in '__delete_ritual__', when the cute object goes.

      What exists
      -----------

      Every function of Qt's QQmlJSMetaPropertyBinding::Content::ValueSource
      that has a ritual and that Python can call so far, 2 names in all:
      '__eq__', '__ne__'. It can be made from Python, in 2 ways; see
      '__init__'. The data members of Qt's
      QQmlJSMetaPropertyBinding::Content::ValueSource that Python can read
      are attributes, 1 in all: 'typeName'; see the section 'NAMESPACE'.

      What has a ritual and is left out, and why
      ------------------------------------------

      - Qt's
        'QQmlJSMetaPropertyBinding::Content::ValueSource::~ValueSource()':
        the destructor: Python removes its C++
        QQmlJSMetaPropertyBinding::Content::ValueSource by it, and has no
        other use for it.

      What to expect
      --------------

      - The C++ QQmlJSMetaPropertyBinding::Content::ValueSource is created at
        the first use, not by
        'QQmlJSMetaPropertyBinding::Content::ValueSource(...)'.
      - A wrong argument is refused in Python, with 'DispatchException', and
        never reaches C++.
      - None is taken wherever Qt takes an object by its address, or text as
        C has it, and is passed on as nothing. Whether Qt can do with nothing
        there is as in C++.
      - A function giving a QQmlJSMetaPropertyBinding::Content::ValueSource
        back gives a copy the ritual made for Python, in a new cute
        QQmlJSMetaPropertyBinding::Content::ValueSource.
      """

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      #  Class Variables
      #  The class of Qt this class stands for.
      __qt_class__ = 'QQmlJSMetaPropertyBinding::Content::ValueSource'

      #  Qt's '~QQmlJSMetaPropertyBinding::Content::ValueSource()'. Naming it
      #  makes this a value class: Python owns every C++
      #  QQmlJSMetaPropertyBinding::Content::ValueSource behind a cute one,
      #  and removes it by this ritual.
      __delete_ritual__ = (
          'ritual_ZN25QQmlJSMetaPropertyBinding7Content11ValueSourceD1Ev')

      #  Fallback Variables

      #  Private Variables

      #  Public Variables
      #  The data members of Qt's
      #  QQmlJSMetaPropertyBinding::Content::ValueSource, each read and
      #  written by rituals of its own. A member that is a value of a class
      #  is read in place: what reading it gives stands for the member
      #  itself, so a change made through it changes this object, as in C++.
      #  One that cannot be changed has no function writing it, and writing
      #  it is refused.
      typeName = Field()

      #  Virtual Variables

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @typeName.GET
      def _getTypeName(self) -> str:
        """
        Reads Qt's data member 'QString
        QQmlJSMetaPropertyBinding::Content::ValueSource::typeName'.
        """
        #  reads the data member QString
        #      QQmlJSMetaPropertyBinding::Content::ValueSource::typeName
        return self.uglySide.call(
            'ritual_get_25QQmlJSMetaPropertyBinding7Content11ValueSource8ty'
            'peName',
        )

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @typeName.SET
      def _setTypeName(self, value: str) -> None:
        """
        Writes Qt's data member 'QString
        QQmlJSMetaPropertyBinding::Content::ValueSource::typeName'. Anything
        but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, str):
          raise TypeException('typeName', value, str)
        #  writes the data member QString
        #      QQmlJSMetaPropertyBinding::Content::ValueSource::typeName
        self.uglySide.call(
            'ritual_set_25QQmlJSMetaPropertyBinding7Content11ValueSource8ty'
            'peName',
            value,
        )

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      def __copy__(self) -> ValueSource:
        """
        Gives a new QQmlJSMetaPropertyBinding::Content::ValueSource made by
        Qt's copy constructor: a C++
        QQmlJSMetaPropertyBinding::Content::ValueSource of its own, which
        Python owns, holding what this one holds.
        """
        return QQmlJSMetaPropertyBinding.Content.ValueSource(self)

      def __deepcopy__(self, memo: dict) -> ValueSource:
        """As '__copy__': C++ copies a QQmlJSMetaPropertyBinding::Content::ValueSource whole."""
        return QQmlJSMetaPropertyBinding.Content.ValueSource(self)

      @overload(THIS)
      def __eq__(
          self,
          b: QQmlJSMetaPropertyBinding.Content.ValueSource,
      ) -> bool:
        """
        Calls Qt's 'bool operator==(ValueSource a, ValueSource b)'.

        Qt's own words:
        https://doc.qt.io/qt-6/qqmljsmetapropertybinding-content-valuesource.html

        Parameters
        ----------

        b : QQmlJSMetaPropertyBinding.Content.ValueSource
          Passed on as a value: Qt reads the C++
          QQmlJSMetaPropertyBinding::Content::ValueSource, which stays
          Python's own.
        """
        #  bool operator==(ValueSource a, ValueSource b)
        return Rituals.callFrom(
            'QtQmlCompiler',
            'ritual_ZeqN25QQmlJSMetaPropertyBinding7Content11ValueSourceES1'
            '_',
            CuteMixin._valueOf(self), CuteMixin._valueOf(b),
        )

      @overload.fallback
      def __eq__(self, *args: object) -> object:
        """
        Tells Python that no function of this name takes what it was
        handed, with Python's own word for it. Python then asks the
        other side of the operator.
        """
        return NotImplemented

      @overload(THIS)
      def __ne__(
          self,
          b: QQmlJSMetaPropertyBinding.Content.ValueSource,
      ) -> bool:
        """
        Calls Qt's 'bool operator!=(ValueSource a, ValueSource b)'.

        Qt's own words:
        https://doc.qt.io/qt-6/qqmljsmetapropertybinding-content-valuesource.html

        Parameters
        ----------

        b : QQmlJSMetaPropertyBinding.Content.ValueSource
          Passed on as a value: Qt reads the C++
          QQmlJSMetaPropertyBinding::Content::ValueSource, which stays
          Python's own.
        """
        #  bool operator!=(ValueSource a, ValueSource b)
        return Rituals.callFrom(
            'QtQmlCompiler',
            'ritual_ZneN25QQmlJSMetaPropertyBinding7Content11ValueSourceES1'
            '_',
            CuteMixin._valueOf(self), CuteMixin._valueOf(b),
        )

      @overload.fallback
      def __ne__(self, *args: object) -> object:
        """
        Tells Python that no function of this name takes what it was
        handed, with Python's own word for it. Python then asks the
        other side of the operator.
        """
        return NotImplemented

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @overload()
      def __init__(self) -> None:
        """
        Notes what was given, for Qt's
        'QQmlJSMetaPropertyBinding::Content::ValueSource::ValueSource()',
        which is called at the first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qqmljsmetapropertybinding-content-valuesource.html
        """
        #  QQmlJSMetaPropertyBinding::Content::ValueSource::ValueSource()
        self._noteCreation(
            QQmlJSMetaPropertyBinding.Content.ValueSource,
            lambda: Rituals.callFrom(
                'QtQmlCompiler',
                'ritual_ZN25QQmlJSMetaPropertyBinding7Content11ValueSourceC'
                '1Ev',
            ))

      @overload(THIS)
      def __init__(
          self,
          other: QQmlJSMetaPropertyBinding.Content.ValueSource,
      ) -> None:
        """
        Notes what was given, for Qt's
        'QQmlJSMetaPropertyBinding::Content::ValueSource::ValueSource(const
        QQmlJSMetaPropertyBinding::Content::ValueSource &other)', which is
        called at the first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qqmljsmetapropertybinding-content-valuesource.html

        Parameters
        ----------

        other : QQmlJSMetaPropertyBinding.Content.ValueSource
          Passed on as a value: Qt reads the C++
          QQmlJSMetaPropertyBinding::Content::ValueSource, which stays
          Python's own.
        """
        #  QQmlJSMetaPropertyBinding::Content::ValueSource::ValueSource(const
        #      QQmlJSMetaPropertyBinding::Content::ValueSource &other)
        self._noteCreation(
            QQmlJSMetaPropertyBinding.Content.ValueSource,
            lambda: Rituals.callFrom(
                'QtQmlCompiler',
                'ritual_ZN25QQmlJSMetaPropertyBinding7Content11ValueSourceC'
                '1ERKS1_',
                self._valueOf(other),
            ))

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQmlJSMetaPropertyBinding::Content'

    #  Qt's '~QQmlJSMetaPropertyBinding::Content()'. Naming it makes this a
    #  value class: Python owns every C++ QQmlJSMetaPropertyBinding::Content
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN25QQmlJSMetaPropertyBinding7ContentD1Ev'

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

    def __copy__(self) -> Content:
      """
      Gives a new QQmlJSMetaPropertyBinding::Content made by Qt's copy
      constructor: a C++ QQmlJSMetaPropertyBinding::Content of its own, which
      Python owns, holding what this one holds.
      """
      return QQmlJSMetaPropertyBinding.Content(self)

    def __deepcopy__(self, memo: dict) -> Content:
      """As '__copy__': C++ copies a QQmlJSMetaPropertyBinding::Content whole."""
      return QQmlJSMetaPropertyBinding.Content(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQmlJSMetaPropertyBinding::Content::Content()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljsmetapropertybinding-content.html#Content
      """
      #  QQmlJSMetaPropertyBinding::Content::Content()
      self._noteCreation(
          QQmlJSMetaPropertyBinding.Content, lambda: Rituals.callFrom(
              'QtQmlCompiler',
              'ritual_ZN25QQmlJSMetaPropertyBinding7ContentC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QQmlJSMetaPropertyBinding.Content) -> None:
      """
      Notes what was given, for Qt's
      'QQmlJSMetaPropertyBinding::Content::Content(const
      QQmlJSMetaPropertyBinding::Content &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljsmetapropertybinding-content.html#Content

      Parameters
      ----------

      other : QQmlJSMetaPropertyBinding.Content
        Passed on as a value: Qt reads the C++
        QQmlJSMetaPropertyBinding::Content, which stays Python's own.
      """
      #  QQmlJSMetaPropertyBinding::Content::Content(const
      #      QQmlJSMetaPropertyBinding::Content &other)
      self._noteCreation(
          QQmlJSMetaPropertyBinding.Content, lambda: Rituals.callFrom(
              'QtQmlCompiler',
              'ritual_ZN25QQmlJSMetaPropertyBinding7ContentC1ERKS0_',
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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJSMetaPropertyBinding'

  #  What C++ makes a QQmlJSMetaPropertyBinding of, unasked, where a
  #  QQmlJSMetaPropertyBinding is taken: the one argument of each constructor
  #  Qt does not declare 'explicit'. A call given one of these where a
  #  QQmlJSMetaPropertyBinding is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QQmlJS.SourceLocation',)

  #  Qt's '~QQmlJSMetaPropertyBinding()'. Naming it makes this a value class:
  #  Python owns every C++ QQmlJSMetaPropertyBinding behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN25QQmlJSMetaPropertyBindingD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJSMetaPropertyBinding, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_sourceLocation = Field()
  m_propertyName = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_sourceLocation.GET
  def _getM_sourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJSMetaPropertyBinding::m_sourceLocation' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlJSMetaPropertyBinding. It keeps this object alive while it is held.
    """
    #  reads the data member QQmlJS::SourceLocation
    #      QQmlJSMetaPropertyBinding::m_sourceLocation
    address = self.uglySide.call(
        'ritual_get_25QQmlJSMetaPropertyBinding16m_sourceLocation',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @m_propertyName.GET
  def _getM_propertyName(self) -> str:
    """
    Reads Qt's data member 'QString
    QQmlJSMetaPropertyBinding::m_propertyName'.
    """
    #  reads the data member QString
    #      QQmlJSMetaPropertyBinding::m_propertyName
    return self.uglySide.call(
        'ritual_get_25QQmlJSMetaPropertyBinding14m_propertyName',
    )

  @overload()
  def isLiteralBinding(self) -> bool:
    """
    Calls Qt's 'bool QQmlJSMetaPropertyBinding::isLiteralBinding() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsmetapropertybinding.html#isLiteralBinding
    """
    #  bool QQmlJSMetaPropertyBinding::isLiteralBinding() const
    return self.uglySide.call(
        'ritual_ZNK25QQmlJSMetaPropertyBinding16isLiteralBindingEv',
    )

  @staticmethod
  @overload(QQmlSA.BindingType)
  def isLiteralBinding(type: QQmlSA.BindingType) -> bool:
    """
    Calls Qt's 'bool QQmlJSMetaPropertyBinding::isLiteralBinding(BindingType
    type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsmetapropertybinding.html#isLiteralBinding

    Parameters
    ----------

    type : QQmlSA.BindingType
      Passed on as its number.
    """
    #  bool QQmlJSMetaPropertyBinding::isLiteralBinding(BindingType type)
    return Rituals.callFrom(
        'QtQmlCompiler',
        'ritual_ZN25QQmlJSMetaPropertyBinding16isLiteralBindingEN6QQmlSA11B'
        'indingTypeE',
        type.value,
    )

  @overload(QQmlSA.BindingType)
  def isLiteralBinding(self, *args: object, **kwargs: object) -> bool:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as
    'QQmlJSMetaPropertyBinding.isLiteralBinding(...)', which calls Qt's
    'static bool QQmlJSMetaPropertyBinding::isLiteralBinding(BindingType
    type)'.
    """
    return QQmlJSMetaPropertyBinding.isLiteralBinding(*args, **kwargs)

  def propertyName(self) -> str:
    """
    Calls Qt's 'QString QQmlJSMetaPropertyBinding::propertyName() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsmetapropertybinding.html#propertyName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlJSMetaPropertyBinding::propertyName() const
    return self.uglySide.call(
        'ritual_ZNK25QQmlJSMetaPropertyBinding12propertyNameEv',
    )

  def sourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'const QQmlJS::SourceLocation
    &QQmlJSMetaPropertyBinding::sourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsmetapropertybinding.html#sourceLocation

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  const QQmlJS::SourceLocation
    #      &QQmlJSMetaPropertyBinding::sourceLocation() const
    address = self.uglySide.call(
        'ritual_ZNK25QQmlJSMetaPropertyBinding14sourceLocationEv',
    )
    return QQmlJS.SourceLocation._cuteOwning(address)

  def bindingType(self) -> QQmlSA.BindingType:
    """
    Calls Qt's 'BindingType QQmlJSMetaPropertyBinding::bindingType() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsmetapropertybinding.html#bindingType

    Returns
    -------

    QQmlSA.BindingType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QQmlSA.BindingType(number)' gives.
    """
    #  BindingType QQmlJSMetaPropertyBinding::bindingType() const
    return QQmlSA.BindingType(self.uglySide.call(
        'ritual_ZNK25QQmlJSMetaPropertyBinding11bindingTypeEv',
    ))

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QQmlJSMetaPropertyBinding::isValid() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsmetapropertybinding.html#isValid
    """
    #  bool QQmlJSMetaPropertyBinding::isValid() const
    return self.uglySide.call(
        'ritual_ZNK25QQmlJSMetaPropertyBinding7isValidEv',
    )

  def boolValue(self) -> bool:
    """
    Calls Qt's 'bool QQmlJSMetaPropertyBinding::boolValue() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsmetapropertybinding.html#boolValue
    """
    #  bool QQmlJSMetaPropertyBinding::boolValue() const
    return self.uglySide.call(
        'ritual_ZNK25QQmlJSMetaPropertyBinding9boolValueEv',
    )

  def numberValue(self) -> float:
    """
    Calls Qt's 'double QQmlJSMetaPropertyBinding::numberValue() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsmetapropertybinding.html#numberValue
    """
    #  double QQmlJSMetaPropertyBinding::numberValue() const
    return self.uglySide.call(
        'ritual_ZNK25QQmlJSMetaPropertyBinding11numberValueEv',
    )

  def stringValue(self) -> str:
    """
    Calls Qt's 'QString QQmlJSMetaPropertyBinding::stringValue() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsmetapropertybinding.html#stringValue

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlJSMetaPropertyBinding::stringValue() const
    return self.uglySide.call(
        'ritual_ZNK25QQmlJSMetaPropertyBinding11stringValueEv',
    )

  def regExpValue(self) -> str:
    """
    Calls Qt's 'QString QQmlJSMetaPropertyBinding::regExpValue() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsmetapropertybinding.html#regExpValue

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlJSMetaPropertyBinding::regExpValue() const
    return self.uglySide.call(
        'ritual_ZNK25QQmlJSMetaPropertyBinding11regExpValueEv',
    )

  @overload()
  @overload(str)
  def translationDataValue(
      self,
      qmlFileNameForContext: str = '',
  ) -> QQmlTranslation:
    """
    Calls Qt's 'QQmlTranslation
    QQmlJSMetaPropertyBinding::translationDataValue(QString
    qmlFileNameForContext) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsmetapropertybinding.html

    Parameters
    ----------

    qmlFileNameForContext : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.

    Returns
    -------

    QQmlTranslation
      A new cute QQmlTranslation around the copy Qt gave back. Python owns
      it.
    """
    #  QQmlTranslation
    #      QQmlJSMetaPropertyBinding::translationDataValue(QString
    #      qmlFileNameForContext) const
    address = self.uglySide.call(
        'ritual_ZNK25QQmlJSMetaPropertyBinding20translationDataValueE7QStri'
        'ng',
        qmlFileNameForContext,
    )
    from ..QtQml import QQmlTranslation
    return QQmlTranslation._cuteOwning(address)

  def scriptIndex(self) -> QQmlJSMetaMethod.RelativeFunctionIndex:
    """
    Calls Qt's 'QQmlJSMetaMethod::RelativeFunctionIndex
    QQmlJSMetaPropertyBinding::scriptIndex() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsmetapropertybinding.html#scriptIndex

    Returns
    -------

    QQmlJSMetaMethod.RelativeFunctionIndex
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QQmlJSMetaMethod.RelativeFunctionIndex(number)' gives.
    """
    #  QQmlJSMetaMethod::RelativeFunctionIndex
    #      QQmlJSMetaPropertyBinding::scriptIndex() const
    return QQmlJSMetaMethod.RelativeFunctionIndex(self.uglySide.call(
        'ritual_ZNK25QQmlJSMetaPropertyBinding11scriptIndexEv',
    ))

  def scriptKind(self) -> QQmlSA.ScriptBindingKind:
    """
    Calls Qt's 'ScriptBindingKind QQmlJSMetaPropertyBinding::scriptKind()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsmetapropertybinding.html#scriptKind

    Returns
    -------

    QQmlSA.ScriptBindingKind
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QQmlSA.ScriptBindingKind(number)' gives.
    """
    #  ScriptBindingKind QQmlJSMetaPropertyBinding::scriptKind() const
    return QQmlSA.ScriptBindingKind(self.uglySide.call(
        'ritual_ZNK25QQmlJSMetaPropertyBinding10scriptKindEv',
    ))

  def scriptValueType(self) -> ScriptBindingValueType:
    """
    Calls Qt's 'ScriptBindingValueType
    QQmlJSMetaPropertyBinding::scriptValueType() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsmetapropertybinding.html#scriptValueType

    Returns
    -------

    ScriptBindingValueType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'ScriptBindingValueType(number)' gives.
    """
    #  ScriptBindingValueType QQmlJSMetaPropertyBinding::scriptValueType()
    #      const
    return ScriptBindingValueType(self.uglySide.call(
        'ritual_ZNK25QQmlJSMetaPropertyBinding15scriptValueTypeEv',
    ))

  def objectTypeName(self) -> str:
    """
    Calls Qt's 'QString QQmlJSMetaPropertyBinding::objectTypeName() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsmetapropertybinding.html#objectTypeName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlJSMetaPropertyBinding::objectTypeName() const
    return self.uglySide.call(
        'ritual_ZNK25QQmlJSMetaPropertyBinding14objectTypeNameEv',
    )

  def interceptorTypeName(self) -> str:
    """
    Calls Qt's 'QString QQmlJSMetaPropertyBinding::interceptorTypeName()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsmetapropertybinding.html#interceptorTypeName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlJSMetaPropertyBinding::interceptorTypeName() const
    return self.uglySide.call(
        'ritual_ZNK25QQmlJSMetaPropertyBinding19interceptorTypeNameEv',
    )

  def valueSourceTypeName(self) -> str:
    """
    Calls Qt's 'QString QQmlJSMetaPropertyBinding::valueSourceTypeName()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsmetapropertybinding.html#valueSourceTypeName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlJSMetaPropertyBinding::valueSourceTypeName() const
    return self.uglySide.call(
        'ritual_ZNK25QQmlJSMetaPropertyBinding19valueSourceTypeNameEv',
    )

  def hasLiteral(self) -> bool:
    """
    Calls Qt's 'bool QQmlJSMetaPropertyBinding::hasLiteral() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsmetapropertybinding.html#hasLiteral
    """
    #  bool QQmlJSMetaPropertyBinding::hasLiteral() const
    return self.uglySide.call(
        'ritual_ZNK25QQmlJSMetaPropertyBinding10hasLiteralEv',
    )

  def hasObject(self) -> bool:
    """
    Calls Qt's 'bool QQmlJSMetaPropertyBinding::hasObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsmetapropertybinding.html#hasObject
    """
    #  bool QQmlJSMetaPropertyBinding::hasObject() const
    return self.uglySide.call(
        'ritual_ZNK25QQmlJSMetaPropertyBinding9hasObjectEv',
    )

  def hasInterceptor(self) -> bool:
    """
    Calls Qt's 'bool QQmlJSMetaPropertyBinding::hasInterceptor() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsmetapropertybinding.html#hasInterceptor
    """
    #  bool QQmlJSMetaPropertyBinding::hasInterceptor() const
    return self.uglySide.call(
        'ritual_ZNK25QQmlJSMetaPropertyBinding14hasInterceptorEv',
    )

  def hasValueSource(self) -> bool:
    """
    Calls Qt's 'bool QQmlJSMetaPropertyBinding::hasValueSource() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsmetapropertybinding.html#hasValueSource
    """
    #  bool QQmlJSMetaPropertyBinding::hasValueSource() const
    return self.uglySide.call(
        'ritual_ZNK25QQmlJSMetaPropertyBinding14hasValueSourceEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_sourceLocation.SET
  def _setM_sourceLocation(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJSMetaPropertyBinding::m_sourceLocation'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('m_sourceLocation', value, QQmlJS.SourceLocation)
    #  writes the data member QQmlJS::SourceLocation
    #      QQmlJSMetaPropertyBinding::m_sourceLocation
    self.uglySide.call(
        'ritual_set_25QQmlJSMetaPropertyBinding16m_sourceLocation',
        self._valueOf(value),
    )

  @m_propertyName.SET
  def _setM_propertyName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QQmlJSMetaPropertyBinding::m_propertyName'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_propertyName', value, str)
    #  writes the data member QString
    #      QQmlJSMetaPropertyBinding::m_propertyName
    self.uglySide.call(
        'ritual_set_25QQmlJSMetaPropertyBinding14m_propertyName', value,
    )

  @overload(str)
  def setPropertyName(self, propertyName: str) -> None:
    """
    Calls Qt's 'void QQmlJSMetaPropertyBinding::setPropertyName(const QString
    &propertyName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsmetapropertybinding.html#setPropertyName

    Parameters
    ----------

    propertyName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQmlJSMetaPropertyBinding::setPropertyName(const QString
    #      &propertyName)
    self.uglySide.call(
        'ritual_ZN25QQmlJSMetaPropertyBinding15setPropertyNameERK7QString',
        propertyName,
    )

  @overload(str)
  def setStringLiteral(self, value: str) -> None:
    """
    Calls Qt's 'void
    QQmlJSMetaPropertyBinding::setStringLiteral(QAnyStringView value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsmetapropertybinding.html#setStringLiteral

    Parameters
    ----------

    value : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQmlJSMetaPropertyBinding::setStringLiteral(QAnyStringView value)
    self.uglySide.call(
        'ritual_ZN25QQmlJSMetaPropertyBinding16setStringLiteralE14QAnyStrin'
        'gView',
        value,
    )

  @overload(QQmlJSMetaMethod.RelativeFunctionIndex, QQmlSA.ScriptBindingKind)
  @overload(
      QQmlJSMetaMethod.RelativeFunctionIndex, QQmlSA.ScriptBindingKind,
      ScriptBindingValueType,
  )
  def setScriptBinding(
      self,
      value: QQmlJSMetaMethod.RelativeFunctionIndex,
      kind: QQmlSA.ScriptBindingKind,
      valueType: ScriptBindingValueType = (
          ScriptBindingValueType.ScriptValue_Unknown),
  ) -> None:
    """
    Calls Qt's 'void
    QQmlJSMetaPropertyBinding::setScriptBinding(QQmlJSMetaMethod::
    RelativeFunctionIndex value, ScriptBindingKind kind,
    ScriptBindingValueType valueType)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsmetapropertybinding.html#setScriptBinding

    Parameters
    ----------

    value : QQmlJSMetaMethod.RelativeFunctionIndex
      Passed on as its number.

    kind : QQmlSA.ScriptBindingKind
      Passed on as its number.

    valueType : ScriptBindingValueType
      Passed on as its number. May be left out, as in Qt: it is then
      ScriptBindingValueType.ScriptValue_Unknown.
    """
    #  void QQmlJSMetaPropertyBinding::setScriptBinding(QQmlJSMetaMethod::
    #      RelativeFunctionIndex value, ScriptBindingKind kind,
    #      ScriptBindingValueType valueType)
    self.uglySide.call(
        'ritual_ZN25QQmlJSMetaPropertyBinding16setScriptBindingEN16QQmlJSMe'
        'taMethod21RelativeFunctionIndexEN6QQmlSA17ScriptBindingKindE22Scri'
        'ptBindingValueType',
        value.value, kind.value, valueType.value,
    )

  @overload(bool)
  def setBoolLiteral(self, value: bool) -> None:
    """
    Calls Qt's 'void QQmlJSMetaPropertyBinding::setBoolLiteral(bool value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsmetapropertybinding.html#setBoolLiteral

    Parameters
    ----------

    value : bool
      Passed on as it is.
    """
    #  void QQmlJSMetaPropertyBinding::setBoolLiteral(bool value)
    self.uglySide.call(
        'ritual_ZN25QQmlJSMetaPropertyBinding14setBoolLiteralEb', value,
    )

  def setNullLiteral(self) -> None:
    """
    Calls Qt's 'void QQmlJSMetaPropertyBinding::setNullLiteral()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsmetapropertybinding.html#setNullLiteral
    """
    #  void QQmlJSMetaPropertyBinding::setNullLiteral()
    self.uglySide.call(
        'ritual_ZN25QQmlJSMetaPropertyBinding14setNullLiteralEv',
    )

  @overload(float)
  def setNumberLiteral(self, value: float) -> None:
    """
    Calls Qt's 'void QQmlJSMetaPropertyBinding::setNumberLiteral(double
    value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsmetapropertybinding.html#setNumberLiteral

    Parameters
    ----------

    value : float
      Passed on as it is.
    """
    #  void QQmlJSMetaPropertyBinding::setNumberLiteral(double value)
    self.uglySide.call(
        'ritual_ZN25QQmlJSMetaPropertyBinding16setNumberLiteralEd', value,
    )

  @overload(str)
  def setRegexpLiteral(self, value: str) -> None:
    """
    Calls Qt's 'void
    QQmlJSMetaPropertyBinding::setRegexpLiteral(QAnyStringView value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsmetapropertybinding.html#setRegexpLiteral

    Parameters
    ----------

    value : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQmlJSMetaPropertyBinding::setRegexpLiteral(QAnyStringView value)
    self.uglySide.call(
        'ritual_ZN25QQmlJSMetaPropertyBinding16setRegexpLiteralE14QAnyStrin'
        'gView',
        value,
    )

  @overload(str, str, str, int)
  def setTranslation(
      self,
      text: str,
      comment: str,
      context: str,
      number: int,
  ) -> None:
    """
    Calls Qt's 'void QQmlJSMetaPropertyBinding::setTranslation(QStringView
    text, QStringView comment, QStringView context, int number)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsmetapropertybinding.html#setTranslation

    Parameters
    ----------

    text : str
      Passed on as it is: a QString is made of it for the call.

    comment : str
      Passed on as it is: a QString is made of it for the call.

    context : str
      Passed on as it is: a QString is made of it for the call.

    number : int
      Passed on as it is.
    """
    #  void QQmlJSMetaPropertyBinding::setTranslation(QStringView text,
    #      QStringView comment, QStringView context, int number)
    self.uglySide.call(
        'ritual_ZN25QQmlJSMetaPropertyBinding14setTranslationE11QStringView'
        'S0_S0_i',
        text, comment, context, number,
    )

  @overload(str, int)
  def setTranslationId(self, id: str, number: int) -> None:
    """
    Calls Qt's 'void QQmlJSMetaPropertyBinding::setTranslationId(QStringView
    id, int number)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsmetapropertybinding.html#setTranslationId

    Parameters
    ----------

    id : str
      Passed on as it is: a QString is made of it for the call.

    number : int
      Passed on as it is.
    """
    #  void QQmlJSMetaPropertyBinding::setTranslationId(QStringView id, int
    #      number)
    self.uglySide.call(
        'ritual_ZN25QQmlJSMetaPropertyBinding16setTranslationIdE11QStringVi'
        'ewi',
        id, number,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQmlJSMetaPropertyBinding:
    """
    Gives a new QQmlJSMetaPropertyBinding made by Qt's copy constructor: a
    C++ QQmlJSMetaPropertyBinding of its own, which Python owns, holding what
    this one holds.
    """
    return QQmlJSMetaPropertyBinding(self)

  def __deepcopy__(self, memo: dict) -> QQmlJSMetaPropertyBinding:
    """As '__copy__': C++ copies a QQmlJSMetaPropertyBinding whole."""
    return QQmlJSMetaPropertyBinding(self)

  @overload(THIS)
  def __eq__(self, b: QQmlJSMetaPropertyBinding) -> bool:
    """
    Calls Qt's 'bool operator==(const QQmlJSMetaPropertyBinding &a, const
    QQmlJSMetaPropertyBinding &b)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsmetapropertybinding.html#operator==

    Parameters
    ----------

    b : QQmlJSMetaPropertyBinding
      Passed on as a value: Qt reads the C++ QQmlJSMetaPropertyBinding, which
      stays Python's own.
    """
    #  bool operator==(const QQmlJSMetaPropertyBinding &a, const
    #      QQmlJSMetaPropertyBinding &b)
    return Rituals.callFrom(
        'QtQmlCompiler', 'ritual_ZeqRK25QQmlJSMetaPropertyBindingS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(b),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __ne__(self, b: QQmlJSMetaPropertyBinding) -> bool:
    """
    Calls Qt's 'bool operator!=(const QQmlJSMetaPropertyBinding &a, const
    QQmlJSMetaPropertyBinding &b)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsmetapropertybinding.html#operator!=

    Parameters
    ----------

    b : QQmlJSMetaPropertyBinding
      Passed on as a value: Qt reads the C++ QQmlJSMetaPropertyBinding, which
      stays Python's own.
    """
    #  bool operator!=(const QQmlJSMetaPropertyBinding &a, const
    #      QQmlJSMetaPropertyBinding &b)
    return Rituals.callFrom(
        'QtQmlCompiler', 'ritual_ZneRK25QQmlJSMetaPropertyBindingS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(b),
    )

  @overload.fallback
  def __ne__(self, *args: object) -> object:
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
    'QQmlJSMetaPropertyBinding::QQmlJSMetaPropertyBinding()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsmetapropertybinding.html
    """
    #  QQmlJSMetaPropertyBinding::QQmlJSMetaPropertyBinding()
    self._noteCreation(QQmlJSMetaPropertyBinding, lambda: Rituals.callFrom(
        'QtQmlCompiler', 'ritual_ZN25QQmlJSMetaPropertyBindingC1Ev',
    ))

  @overload(WAIT['QQmlJS.SourceLocation'])
  def __init__(self, location: QQmlJS.SourceLocation) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJSMetaPropertyBinding::QQmlJSMetaPropertyBinding(QQmlJS::
    SourceLocation location)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsmetapropertybinding.html

    Parameters
    ----------

    location : QQmlJS.SourceLocation
      Passed on as a value: Qt reads the C++ QQmlJS::SourceLocation, which
      stays Python's own.
    """
    #  QQmlJSMetaPropertyBinding::QQmlJSMetaPropertyBinding(QQmlJS::
    #      SourceLocation location)
    self._noteCreation(QQmlJSMetaPropertyBinding, lambda: Rituals.callFrom(
        'QtQmlCompiler',
        'ritual_ZN25QQmlJSMetaPropertyBindingC1EN6QQmlJS14SourceLocationE',
        self._valueOf(location),
    ))

  @overload(WAIT['QQmlJS.SourceLocation'], str)
  def __init__(self, location: QQmlJS.SourceLocation, propName: str) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJSMetaPropertyBinding::QQmlJSMetaPropertyBinding(QQmlJS::
    SourceLocation location, const QString &propName)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsmetapropertybinding.html

    Parameters
    ----------

    location : QQmlJS.SourceLocation
      Passed on as a value: Qt reads the C++ QQmlJS::SourceLocation, which
      stays Python's own.

    propName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  QQmlJSMetaPropertyBinding::QQmlJSMetaPropertyBinding(QQmlJS::
    #      SourceLocation location, const QString &propName)
    self._noteCreation(QQmlJSMetaPropertyBinding, lambda: Rituals.callFrom(
        'QtQmlCompiler',
        'ritual_ZN25QQmlJSMetaPropertyBindingC1EN6QQmlJS14SourceLocationERK'
        '7QString',
        self._valueOf(location), propName,
    ))

  @overload(WAIT['QQmlJS.SourceLocation'], QQmlJSMetaProperty)
  def __init__(
      self,
      location: QQmlJS.SourceLocation,
      prop: QQmlJSMetaProperty,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJSMetaPropertyBinding::QQmlJSMetaPropertyBinding(QQmlJS::
    SourceLocation location, const QQmlJSMetaProperty &prop)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsmetapropertybinding.html

    Parameters
    ----------

    location : QQmlJS.SourceLocation
      Passed on as a value: Qt reads the C++ QQmlJS::SourceLocation, which
      stays Python's own.

    prop : QQmlJSMetaProperty
      Passed on as a value: Qt reads the C++ QQmlJSMetaProperty, which stays
      Python's own.
    """
    #  QQmlJSMetaPropertyBinding::QQmlJSMetaPropertyBinding(QQmlJS::
    #      SourceLocation location, const QQmlJSMetaProperty &prop)
    self._noteCreation(QQmlJSMetaPropertyBinding, lambda: Rituals.callFrom(
        'QtQmlCompiler',
        'ritual_ZN25QQmlJSMetaPropertyBindingC1EN6QQmlJS14SourceLocationERK'
        '18QQmlJSMetaProperty',
        self._valueOf(location), self._valueOf(prop),
    ))

  @overload(THIS)
  def __init__(self, other: QQmlJSMetaPropertyBinding) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJSMetaPropertyBinding::QQmlJSMetaPropertyBinding(const
    QQmlJSMetaPropertyBinding &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsmetapropertybinding.html

    Parameters
    ----------

    other : QQmlJSMetaPropertyBinding
      Passed on as a value: Qt reads the C++ QQmlJSMetaPropertyBinding, which
      stays Python's own.
    """
    #  QQmlJSMetaPropertyBinding::QQmlJSMetaPropertyBinding(const
    #      QQmlJSMetaPropertyBinding &other)
    self._noteCreation(QQmlJSMetaPropertyBinding, lambda: Rituals.callFrom(
        'QtQmlCompiler', 'ritual_ZN25QQmlJSMetaPropertyBindingC1ERKS_',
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

  def ensureSetBindingTypeOnce(self) -> None:
    """
    Calls Qt's 'void QQmlJSMetaPropertyBinding::ensureSetBindingTypeOnce()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsmetapropertybinding.html
    """
    #  void QQmlJSMetaPropertyBinding::ensureSetBindingTypeOnce()
    self.uglySide.call(
        'ritual_ZN25QQmlJSMetaPropertyBinding24ensureSetBindingTypeOnceEv',
    )

  @staticmethod
  def attachedType(*__, **_) -> Never:
    """
    Qt's 'QSharedPointer<const QQmlJSScope>
    QQmlJSMetaPropertyBinding::attachedType() const': gives a type Python has
    no way to take yet.
    """
    raise NotImplementedError(
        "'QQmlJSMetaPropertyBinding.attachedType' has no cute function yet. "
        "Qt's 'QSharedPointer<const QQmlJSScope> "
        "QQmlJSMetaPropertyBinding::attachedType() const': gives a type "
        "Python has no way to take yet.")

  @staticmethod
  def groupType(*__, **_) -> Never:
    """
    Qt's 'QSharedPointer<const QQmlJSScope>
    QQmlJSMetaPropertyBinding::groupType() const': gives a type Python has no
    way to take yet.
    """
    raise NotImplementedError(
        "'QQmlJSMetaPropertyBinding.groupType' has no cute function yet. "
        "Qt's 'QSharedPointer<const QQmlJSScope> "
        "QQmlJSMetaPropertyBinding::groupType() const': gives a type Python "
        "has no way to take yet.")

  @staticmethod
  def interceptorType(*__, **_) -> Never:
    """
    Qt's 'QSharedPointer<const QQmlJSScope>
    QQmlJSMetaPropertyBinding::interceptorType() const': gives a type Python
    has no way to take yet.
    """
    raise NotImplementedError(
        "'QQmlJSMetaPropertyBinding.interceptorType' has no cute function "
        "yet. Qt's 'QSharedPointer<const QQmlJSScope> "
        "QQmlJSMetaPropertyBinding::interceptorType() const': gives a type "
        "Python has no way to take yet.")

  @staticmethod
  def literalType(*__, **_) -> Never:
    """
    Qt's 'QSharedPointer<const QQmlJSScope>
    QQmlJSMetaPropertyBinding::literalType(const QQmlJSTypeResolver
    *resolver) const': gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QQmlJSMetaPropertyBinding.literalType' has no cute function yet. "
        "Qt's 'QSharedPointer<const QQmlJSScope> "
        "QQmlJSMetaPropertyBinding::literalType(const QQmlJSTypeResolver "
        "*resolver) const': gives a type Python has no way to take yet.")

  @staticmethod
  def objectType(*__, **_) -> Never:
    """
    Qt's 'QSharedPointer<const QQmlJSScope>
    QQmlJSMetaPropertyBinding::objectType() const': gives a type Python has
    no way to take yet.
    """
    raise NotImplementedError(
        "'QQmlJSMetaPropertyBinding.objectType' has no cute function yet. "
        "Qt's 'QSharedPointer<const QQmlJSScope> "
        "QQmlJSMetaPropertyBinding::objectType() const': gives a type "
        "Python has no way to take yet.")

  @staticmethod
  def setAttachedBinding(*__, **_) -> Never:
    """
    Qt's 'void QQmlJSMetaPropertyBinding::setAttachedBinding(const
    QSharedPointer<const QQmlJSScope> &attachingScope)': names
    'QSharedPointer<const QQmlJSScope>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlJSMetaPropertyBinding.setAttachedBinding' has no cute "
        "function yet. Qt's 'void "
        "QQmlJSMetaPropertyBinding::setAttachedBinding(const "
        "QSharedPointer<const QQmlJSScope> &attachingScope)': names "
        "'QSharedPointer<const QQmlJSScope>', which has no cute class yet.")

  @staticmethod
  def setGroupBinding(*__, **_) -> Never:
    """
    Qt's 'void QQmlJSMetaPropertyBinding::setGroupBinding(const
    QSharedPointer<const QQmlJSScope> &groupScope)': names
    'QSharedPointer<const QQmlJSScope>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlJSMetaPropertyBinding.setGroupBinding' has no cute function "
        "yet. Qt's 'void QQmlJSMetaPropertyBinding::setGroupBinding(const "
        "QSharedPointer<const QQmlJSScope> &groupScope)': names "
        "'QSharedPointer<const QQmlJSScope>', which has no cute class yet.")

  @staticmethod
  def setInterceptor(*__, **_) -> Never:
    """
    Qt's 'void QQmlJSMetaPropertyBinding::setInterceptor(const QString
    &typeName, const QSharedPointer<const QQmlJSScope> &type)': names
    'QSharedPointer<const QQmlJSScope>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlJSMetaPropertyBinding.setInterceptor' has no cute function "
        "yet. Qt's 'void QQmlJSMetaPropertyBinding::setInterceptor(const "
        "QString &typeName, const QSharedPointer<const QQmlJSScope> "
        "&type)': names 'QSharedPointer<const QQmlJSScope>', which has no "
        "cute class yet.")

  @staticmethod
  def setObject(*__, **_) -> Never:
    """
    Qt's 'void QQmlJSMetaPropertyBinding::setObject(const QString &typeName,
    const QSharedPointer<const QQmlJSScope> &type)': names
    'QSharedPointer<const QQmlJSScope>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlJSMetaPropertyBinding.setObject' has no cute function yet. "
        "Qt's 'void QQmlJSMetaPropertyBinding::setObject(const QString "
        "&typeName, const QSharedPointer<const QQmlJSScope> &type)': names "
        "'QSharedPointer<const QQmlJSScope>', which has no cute class yet.")

  @staticmethod
  def setValueSource(*__, **_) -> Never:
    """
    Qt's 'void QQmlJSMetaPropertyBinding::setValueSource(const QString
    &typeName, const QSharedPointer<const QQmlJSScope> &type)': names
    'QSharedPointer<const QQmlJSScope>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlJSMetaPropertyBinding.setValueSource' has no cute function "
        "yet. Qt's 'void QQmlJSMetaPropertyBinding::setValueSource(const "
        "QString &typeName, const QSharedPointer<const QQmlJSScope> "
        "&type)': names 'QSharedPointer<const QQmlJSScope>', which has no "
        "cute class yet.")

  @staticmethod
  def valueSourceType(*__, **_) -> Never:
    """
    Qt's 'QSharedPointer<const QQmlJSScope>
    QQmlJSMetaPropertyBinding::valueSourceType() const': gives a type Python
    has no way to take yet.
    """
    raise NotImplementedError(
        "'QQmlJSMetaPropertyBinding.valueSourceType' has no cute function "
        "yet. Qt's 'QSharedPointer<const QQmlJSScope> "
        "QQmlJSMetaPropertyBinding::valueSourceType() const': gives a type "
        "Python has no way to take yet.")


#  Qt's 'QList<QQmlJSMetaPropertyBinding>': the list of
#  QQmlJSMetaPropertyBinding, which 'QList[QQmlJSMetaPropertyBinding]' gives.
#  It is made here, so that there is one as soon as there can be a
#  QQmlJSMetaPropertyBinding.
QList.createSpecialization(
    QQmlJSMetaPropertyBinding, 'value',
    make='ritual_list_make_QQmlJSMetaPropertyBinding',
    add='ritual_list_add_QQmlJSMetaPropertyBinding',
    size='ritual_list_size_QQmlJSMetaPropertyBinding',
    at='ritual_list_at_QQmlJSMetaPropertyBinding',
    drop='ritual_list_drop_QQmlJSMetaPropertyBinding',
)


#  Qt's 'QMultiHash<QString, QQmlJSMetaPropertyBinding>', which
#  'QMultiHash[str, QQmlJSMetaPropertyBinding]' gives. It is completed here,
#  in the file of the class whose rituals it has.
QMultiHash.createSpecialization(
    str, QQmlJSMetaPropertyBinding, 'value',
    make='ritual_map_make_QMultiHash_QString_QQmlJSMetaPropertyBinding',
    put='ritual_map_put_QMultiHash_QString_QQmlJSMetaPropertyBinding',
    size='ritual_map_size_QMultiHash_QString_QQmlJSMetaPropertyBinding',
    key='ritual_map_key_QMultiHash_QString_QQmlJSMetaPropertyBinding',
    value='ritual_map_value_QMultiHash_QString_QQmlJSMetaPropertyBinding',
    has='ritual_map_has_QMultiHash_QString_QQmlJSMetaPropertyBinding',
    get='ritual_map_get_QMultiHash_QString_QQmlJSMetaPropertyBinding',
    drop='ritual_map_drop_QMultiHash_QString_QQmlJSMetaPropertyBinding',
)
