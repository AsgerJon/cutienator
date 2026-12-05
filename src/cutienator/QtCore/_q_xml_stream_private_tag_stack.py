"""
QXmlStreamPrivateTagStack binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qxmlstream_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QXmlStreamPrivateTagStack to be private: it declares the class in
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
from . import QtPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QXmlStreamPrivateTagStack(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QXmlStreamPrivateTagStack: a plain Python object
  standing in front of one C++ QXmlStreamPrivateTagStack.

  What exists
  -----------

  Every function of Qt's QXmlStreamPrivateTagStack that has a ritual and that
  Python can call so far, 3 names in all: 'addToStringStorage',
  'tagStack_pop', 'tagStack_push'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QXmlStreamPrivateTagStack that Python
  can read are attributes, 4 in all: 'tagStackStringStorage',
  'tagStackStringStorageSize', 'initialTagStackStringStorageSize',
  'tagsDone'; see the section 'NAMESPACE'.

  What has no ritual
  ------------------

  4 of the 8 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ QXmlStreamPrivateTagStack is created at the first use, not by
    'QXmlStreamPrivateTagStack(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QXmlStreamPrivateTagStack.
  """

  #  The classes Qt writes inside QXmlStreamPrivateTagStack, each a class in
  #  here as in C++.

  class NamespaceDeclaration(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QXmlStreamPrivateTagStack::NamespaceDeclaration: a
    plain Python object standing in front of one C++
    QXmlStreamPrivateTagStack::NamespaceDeclaration.

    C++ hands a QXmlStreamPrivateTagStack::NamespaceDeclaration around as a
    copy, so every C++ QXmlStreamPrivateTagStack::NamespaceDeclaration behind
    a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QXmlStreamPrivateTagStack::NamespaceDeclaration yet.
    It can be made from Python, in 2 ways; see '__init__'. The data members
    of Qt's QXmlStreamPrivateTagStack::NamespaceDeclaration that Python can
    read are attributes, 2 in all: 'prefix', 'namespaceUri'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QXmlStreamPrivateTagStack::NamespaceDeclaration::
      ~NamespaceDeclaration()': the destructor: Python removes its C++
      QXmlStreamPrivateTagStack::NamespaceDeclaration by it, and has no other
      use for it.

    What to expect
    --------------

    - The C++ QXmlStreamPrivateTagStack::NamespaceDeclaration is created at
      the first use, not by
      'QXmlStreamPrivateTagStack::NamespaceDeclaration(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QXmlStreamPrivateTagStack::NamespaceDeclaration
      back gives a copy the ritual made for Python, in a new cute
      QXmlStreamPrivateTagStack::NamespaceDeclaration.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QXmlStreamPrivateTagStack::NamespaceDeclaration'

    #  Qt's '~QXmlStreamPrivateTagStack::NamespaceDeclaration()'. Naming it
    #  makes this a value class: Python owns every C++
    #  QXmlStreamPrivateTagStack::NamespaceDeclaration behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN25QXmlStreamPrivateTagStack20NamespaceDeclarationD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QXmlStreamPrivateTagStack::NamespaceDeclaration, each read and written
    #  by rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    prefix = Field()
    namespaceUri = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @prefix.GET
    def _getPrefix(self) -> QtPrivate.XmlStringRef:
      """
      Reads Qt's data member 'QXmlStreamPrivateTagStack::XmlStringRef
      QXmlStreamPrivateTagStack::NamespaceDeclaration::prefix' in place: what
      it gives stands for the member itself, and a change made through it
      changes this QXmlStreamPrivateTagStack::NamespaceDeclaration. It keeps
      this object alive while it is held.
      """
      #  reads the data member XmlStringRef
      #      QXmlStreamPrivateTagStack::NamespaceDeclaration::prefix
      address = self.uglySide.call(
          'ritual_get_25QXmlStreamPrivateTagStack20NamespaceDeclaration6pre'
          'fix',
      )
      return QtPrivate.XmlStringRef._cuteInside(address, self)

    @namespaceUri.GET
    def _getNamespaceUri(self) -> QtPrivate.XmlStringRef:
      """
      Reads Qt's data member 'QXmlStreamPrivateTagStack::XmlStringRef
      QXmlStreamPrivateTagStack::NamespaceDeclaration::namespaceUri' in
      place: what it gives stands for the member itself, and a change made
      through it changes this
      QXmlStreamPrivateTagStack::NamespaceDeclaration. It keeps this object
      alive while it is held.
      """
      #  reads the data member XmlStringRef
      #      QXmlStreamPrivateTagStack::NamespaceDeclaration::namespaceUri
      address = self.uglySide.call(
          'ritual_get_25QXmlStreamPrivateTagStack20NamespaceDeclaration12na'
          'mespaceUri',
      )
      return QtPrivate.XmlStringRef._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @prefix.SET
    def _setPrefix(self, value: QtPrivate.XmlStringRef) -> None:
      """
      Writes Qt's data member 'QXmlStreamPrivateTagStack::XmlStringRef
      QXmlStreamPrivateTagStack::NamespaceDeclaration::prefix'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QtPrivate.XmlStringRef):
        raise TypeException('prefix', value, QtPrivate.XmlStringRef)
      #  writes the data member XmlStringRef
      #      QXmlStreamPrivateTagStack::NamespaceDeclaration::prefix
      self.uglySide.call(
          'ritual_set_25QXmlStreamPrivateTagStack20NamespaceDeclaration6pre'
          'fix',
          self._valueOf(value),
      )

    @namespaceUri.SET
    def _setNamespaceUri(self, value: QtPrivate.XmlStringRef) -> None:
      """
      Writes Qt's data member 'QXmlStreamPrivateTagStack::XmlStringRef
      QXmlStreamPrivateTagStack::NamespaceDeclaration::namespaceUri'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QtPrivate.XmlStringRef):
        raise TypeException('namespaceUri', value, QtPrivate.XmlStringRef)
      #  writes the data member XmlStringRef
      #      QXmlStreamPrivateTagStack::NamespaceDeclaration::namespaceUri
      self.uglySide.call(
          'ritual_set_25QXmlStreamPrivateTagStack20NamespaceDeclaration12na'
          'mespaceUri',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> NamespaceDeclaration:
      """
      Gives a new QXmlStreamPrivateTagStack::NamespaceDeclaration made by
      Qt's copy constructor: a C++
      QXmlStreamPrivateTagStack::NamespaceDeclaration of its own, which
      Python owns, holding what this one holds.
      """
      return QXmlStreamPrivateTagStack.NamespaceDeclaration(self)

    def __deepcopy__(self, memo: dict) -> NamespaceDeclaration:
      """As '__copy__': C++ copies a QXmlStreamPrivateTagStack::NamespaceDeclaration whole."""
      return QXmlStreamPrivateTagStack.NamespaceDeclaration(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QXmlStreamPrivateTagStack::NamespaceDeclaration::NamespaceDeclaration(
      )', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qxmlstreamprivatetagstack-namespacedeclaration.html
      """
      #  QXmlStreamPrivateTagStack::NamespaceDeclaration::
      #      NamespaceDeclaration()
      self._noteCreation(
          QXmlStreamPrivateTagStack.NamespaceDeclaration,
          lambda: Rituals.callFrom(
              'QtCore',
              'ritual_ZN25QXmlStreamPrivateTagStack20NamespaceDeclarationC1'
              'Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QXmlStreamPrivateTagStack.NamespaceDeclaration,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QXmlStreamPrivateTagStack::NamespaceDeclaration::NamespaceDeclaration(
      const QXmlStreamPrivateTagStack::NamespaceDeclaration &other)', which
      is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qxmlstreamprivatetagstack-namespacedeclaration.html

      Parameters
      ----------

      other : QXmlStreamPrivateTagStack.NamespaceDeclaration
        Passed on as a value: Qt reads the C++
        QXmlStreamPrivateTagStack::NamespaceDeclaration, which stays Python's
        own.
      """
      #  QXmlStreamPrivateTagStack::NamespaceDeclaration::
      #      NamespaceDeclaration(const
      #      QXmlStreamPrivateTagStack::NamespaceDeclaration &other)
      self._noteCreation(
          QXmlStreamPrivateTagStack.NamespaceDeclaration,
          lambda: Rituals.callFrom(
              'QtCore',
              'ritual_ZN25QXmlStreamPrivateTagStack20NamespaceDeclarationC1'
              'ERKS0_',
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

  class Tag(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QXmlStreamPrivateTagStack::Tag: a plain Python
    object standing in front of one C++ QXmlStreamPrivateTagStack::Tag.

    C++ hands a QXmlStreamPrivateTagStack::Tag around as a copy, so every C++
    QXmlStreamPrivateTagStack::Tag behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QXmlStreamPrivateTagStack::Tag yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QXmlStreamPrivateTagStack::Tag that Python can read are attributes, 4 in
    all: 'name', 'qualifiedName', 'tagStackStringStorageSize',
    'namespaceDeclarationsSize'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QXmlStreamPrivateTagStack::Tag::~Tag()': the destructor: Python
      removes its C++ QXmlStreamPrivateTagStack::Tag by it, and has no other
      use for it.
    - Qt's 'reads the data member NamespaceDeclaration
      QXmlStreamPrivateTagStack::Tag::namespaceDeclaration': names
      'QXmlStreamPrivateTagStack::NamespaceDeclaration', which stands beside
      this class inside 'QXmlStreamPrivateTagStack' and cannot be named from
      here.

    What to expect
    --------------

    - The C++ QXmlStreamPrivateTagStack::Tag is created at the first use, not
      by 'QXmlStreamPrivateTagStack::Tag(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QXmlStreamPrivateTagStack::Tag back gives a copy
      the ritual made for Python, in a new cute
      QXmlStreamPrivateTagStack::Tag.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QXmlStreamPrivateTagStack::Tag'

    #  Qt's '~QXmlStreamPrivateTagStack::Tag()'. Naming it makes this a value
    #  class: Python owns every C++ QXmlStreamPrivateTagStack::Tag behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN25QXmlStreamPrivateTagStack3TagD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QXmlStreamPrivateTagStack::Tag, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    name = Field()
    qualifiedName = Field()
    tagStackStringStorageSize = Field()
    namespaceDeclarationsSize = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.GET
    def _getName(self) -> QtPrivate.XmlStringRef:
      """
      Reads Qt's data member 'QXmlStreamPrivateTagStack::XmlStringRef
      QXmlStreamPrivateTagStack::Tag::name' in place: what it gives stands
      for the member itself, and a change made through it changes this
      QXmlStreamPrivateTagStack::Tag. It keeps this object alive while it is
      held.
      """
      #  reads the data member XmlStringRef
      #      QXmlStreamPrivateTagStack::Tag::name
      address = self.uglySide.call(
          'ritual_get_25QXmlStreamPrivateTagStack3Tag4name',
      )
      return QtPrivate.XmlStringRef._cuteInside(address, self)

    @qualifiedName.GET
    def _getQualifiedName(self) -> QtPrivate.XmlStringRef:
      """
      Reads Qt's data member 'QXmlStreamPrivateTagStack::XmlStringRef
      QXmlStreamPrivateTagStack::Tag::qualifiedName' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QXmlStreamPrivateTagStack::Tag. It keeps this object alive while it is
      held.
      """
      #  reads the data member XmlStringRef
      #      QXmlStreamPrivateTagStack::Tag::qualifiedName
      address = self.uglySide.call(
          'ritual_get_25QXmlStreamPrivateTagStack3Tag13qualifiedName',
      )
      return QtPrivate.XmlStringRef._cuteInside(address, self)

    @tagStackStringStorageSize.GET
    def _getTagStackStringStorageSize(self) -> int:
      """
      Reads Qt's data member 'qsizetype
      QXmlStreamPrivateTagStack::Tag::tagStackStringStorageSize'.
      """
      #  reads the data member qsizetype
      #      QXmlStreamPrivateTagStack::Tag::tagStackStringStorageSize
      return self.uglySide.call(
          'ritual_get_25QXmlStreamPrivateTagStack3Tag25tagStackStringStorag'
          'eSize',
      )

    @namespaceDeclarationsSize.GET
    def _getNamespaceDeclarationsSize(self) -> int:
      """
      Reads Qt's data member 'qsizetype
      QXmlStreamPrivateTagStack::Tag::namespaceDeclarationsSize'.
      """
      #  reads the data member qsizetype
      #      QXmlStreamPrivateTagStack::Tag::namespaceDeclarationsSize
      return self.uglySide.call(
          'ritual_get_25QXmlStreamPrivateTagStack3Tag25namespaceDeclaration'
          'sSize',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.SET
    def _setName(self, value: QtPrivate.XmlStringRef) -> None:
      """
      Writes Qt's data member 'QXmlStreamPrivateTagStack::XmlStringRef
      QXmlStreamPrivateTagStack::Tag::name'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, QtPrivate.XmlStringRef):
        raise TypeException('name', value, QtPrivate.XmlStringRef)
      #  writes the data member XmlStringRef
      #      QXmlStreamPrivateTagStack::Tag::name
      self.uglySide.call(
          'ritual_set_25QXmlStreamPrivateTagStack3Tag4name',
          self._valueOf(value),
      )

    @qualifiedName.SET
    def _setQualifiedName(self, value: QtPrivate.XmlStringRef) -> None:
      """
      Writes Qt's data member 'QXmlStreamPrivateTagStack::XmlStringRef
      QXmlStreamPrivateTagStack::Tag::qualifiedName'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QtPrivate.XmlStringRef):
        raise TypeException('qualifiedName', value, QtPrivate.XmlStringRef)
      #  writes the data member XmlStringRef
      #      QXmlStreamPrivateTagStack::Tag::qualifiedName
      self.uglySide.call(
          'ritual_set_25QXmlStreamPrivateTagStack3Tag13qualifiedName',
          self._valueOf(value),
      )

    @tagStackStringStorageSize.SET
    def _setTagStackStringStorageSize(self, value: int) -> None:
      """
      Writes Qt's data member 'qsizetype
      QXmlStreamPrivateTagStack::Tag::tagStackStringStorageSize'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('tagStackStringStorageSize', value, int)
      #  writes the data member qsizetype
      #      QXmlStreamPrivateTagStack::Tag::tagStackStringStorageSize
      self.uglySide.call(
          'ritual_set_25QXmlStreamPrivateTagStack3Tag25tagStackStringStorag'
          'eSize',
          value,
      )

    @namespaceDeclarationsSize.SET
    def _setNamespaceDeclarationsSize(self, value: int) -> None:
      """
      Writes Qt's data member 'qsizetype
      QXmlStreamPrivateTagStack::Tag::namespaceDeclarationsSize'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('namespaceDeclarationsSize', value, int)
      #  writes the data member qsizetype
      #      QXmlStreamPrivateTagStack::Tag::namespaceDeclarationsSize
      self.uglySide.call(
          'ritual_set_25QXmlStreamPrivateTagStack3Tag25namespaceDeclaration'
          'sSize',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Tag:
      """
      Gives a new QXmlStreamPrivateTagStack::Tag made by Qt's copy
      constructor: a C++ QXmlStreamPrivateTagStack::Tag of its own, which
      Python owns, holding what this one holds.
      """
      return QXmlStreamPrivateTagStack.Tag(self)

    def __deepcopy__(self, memo: dict) -> Tag:
      """As '__copy__': C++ copies a QXmlStreamPrivateTagStack::Tag whole."""
      return QXmlStreamPrivateTagStack.Tag(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QXmlStreamPrivateTagStack::Tag::Tag()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qxmlstreamprivatetagstack-tag.html#Tag
      """
      #  QXmlStreamPrivateTagStack::Tag::Tag()
      self._noteCreation(
          QXmlStreamPrivateTagStack.Tag, lambda: Rituals.callFrom(
              'QtCore', 'ritual_ZN25QXmlStreamPrivateTagStack3TagC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QXmlStreamPrivateTagStack.Tag) -> None:
      """
      Notes what was given, for Qt's
      'QXmlStreamPrivateTagStack::Tag::Tag(const
      QXmlStreamPrivateTagStack::Tag &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qxmlstreamprivatetagstack-tag.html#Tag

      Parameters
      ----------

      other : QXmlStreamPrivateTagStack.Tag
        Passed on as a value: Qt reads the C++
        QXmlStreamPrivateTagStack::Tag, which stays Python's own.
      """
      #  QXmlStreamPrivateTagStack::Tag::Tag(const
      #      QXmlStreamPrivateTagStack::Tag &other)
      self._noteCreation(
          QXmlStreamPrivateTagStack.Tag, lambda: Rituals.callFrom(
              'QtCore', 'ritual_ZN25QXmlStreamPrivateTagStack3TagC1ERKS0_',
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
  __qt_class__ = 'QXmlStreamPrivateTagStack'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QXmlStreamPrivateTagStack, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  tagStackStringStorage = Field()
  tagStackStringStorageSize = Field()
  initialTagStackStringStorageSize = Field()
  tagsDone = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @tagStackStringStorage.GET
  def _getTagStackStringStorage(self) -> str:
    """
    Reads Qt's data member 'QString
    QXmlStreamPrivateTagStack::tagStackStringStorage'.
    """
    #  reads the data member QString
    #      QXmlStreamPrivateTagStack::tagStackStringStorage
    return self._callAs(
        'QXmlStreamPrivateTagStack',
        'ritual_get_25QXmlStreamPrivateTagStack21tagStackStringStorage',
    )

  @tagStackStringStorageSize.GET
  def _getTagStackStringStorageSize(self) -> int:
    """
    Reads Qt's data member 'qsizetype
    QXmlStreamPrivateTagStack::tagStackStringStorageSize'.
    """
    #  reads the data member qsizetype
    #      QXmlStreamPrivateTagStack::tagStackStringStorageSize
    return self._callAs(
        'QXmlStreamPrivateTagStack',
        'ritual_get_25QXmlStreamPrivateTagStack25tagStackStringStorageSize',
    )

  @initialTagStackStringStorageSize.GET
  def _getInitialTagStackStringStorageSize(self) -> int:
    """
    Reads Qt's data member 'qsizetype
    QXmlStreamPrivateTagStack::initialTagStackStringStorageSize'.
    """
    #  reads the data member qsizetype
    #      QXmlStreamPrivateTagStack::initialTagStackStringStorageSize
    return self._callAs(
        'QXmlStreamPrivateTagStack',
        'ritual_get_25QXmlStreamPrivateTagStack32initialTagStackStringStora'
        'geSize',
    )

  @tagsDone.GET
  def _getTagsDone(self) -> bool:
    """
    Reads Qt's data member 'bool QXmlStreamPrivateTagStack::tagsDone'.
    """
    #  reads the data member bool QXmlStreamPrivateTagStack::tagsDone
    return self._callAs(
        'QXmlStreamPrivateTagStack',
        'ritual_get_25QXmlStreamPrivateTagStack8tagsDone',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @tagStackStringStorage.SET
  def _setTagStackStringStorage(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QXmlStreamPrivateTagStack::tagStackStringStorage'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('tagStackStringStorage', value, str)
    #  writes the data member QString
    #      QXmlStreamPrivateTagStack::tagStackStringStorage
    self._callAs(
        'QXmlStreamPrivateTagStack',
        'ritual_set_25QXmlStreamPrivateTagStack21tagStackStringStorage',
        value,
    )

  @tagStackStringStorageSize.SET
  def _setTagStackStringStorageSize(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype
    QXmlStreamPrivateTagStack::tagStackStringStorageSize'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('tagStackStringStorageSize', value, int)
    #  writes the data member qsizetype
    #      QXmlStreamPrivateTagStack::tagStackStringStorageSize
    self._callAs(
        'QXmlStreamPrivateTagStack',
        'ritual_set_25QXmlStreamPrivateTagStack25tagStackStringStorageSize',
        value,
    )

  @initialTagStackStringStorageSize.SET
  def _setInitialTagStackStringStorageSize(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype
    QXmlStreamPrivateTagStack::initialTagStackStringStorageSize'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('initialTagStackStringStorageSize', value, int)
    #  writes the data member qsizetype
    #      QXmlStreamPrivateTagStack::initialTagStackStringStorageSize
    self._callAs(
        'QXmlStreamPrivateTagStack',
        'ritual_set_25QXmlStreamPrivateTagStack32initialTagStackStringStora'
        'geSize',
        value,
    )

  @tagsDone.SET
  def _setTagsDone(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QXmlStreamPrivateTagStack::tagsDone'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('tagsDone', value, bool)
    #  writes the data member bool QXmlStreamPrivateTagStack::tagsDone
    self._callAs(
        'QXmlStreamPrivateTagStack',
        'ritual_set_25QXmlStreamPrivateTagStack8tagsDone',
        value,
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

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QXmlStreamPrivateTagStack::QXmlStreamPrivateTagStack()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlstreamprivatetagstack.html
    """
    #  QXmlStreamPrivateTagStack::QXmlStreamPrivateTagStack()
    self._noteCreation(QXmlStreamPrivateTagStack, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN25QXmlStreamPrivateTagStackC1Ev',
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

  @overload(str)
  def addToStringStorage(self, s: str) -> QtPrivate.XmlStringRef:
    """
    Calls Qt's 'XmlStringRef
    QXmlStreamPrivateTagStack::addToStringStorage(QAnyStringView s)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlstreamprivatetagstack.html#addToStringStorage

    Parameters
    ----------

    s : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QtPrivate.XmlStringRef
      A new cute QtPrivate::XmlStringRef around the copy Qt gave back. Python
      owns it.
    """
    #  XmlStringRef
    #      QXmlStreamPrivateTagStack::addToStringStorage(QAnyStringView s)
    address = self._callAs(
        'QXmlStreamPrivateTagStack',
        'ritual_ZN25QXmlStreamPrivateTagStack18addToStringStorageE14QAnyStr'
        'ingView',
        s,
    )
    return QtPrivate.XmlStringRef._cuteOwning(address)

  def tagStack_pop(self) -> Tag:
    """
    Calls Qt's 'Tag QXmlStreamPrivateTagStack::tagStack_pop()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlstreamprivatetagstack.html#tagStack_pop

    Returns
    -------

    Tag
      A new cute QXmlStreamPrivateTagStack::Tag around the copy Qt gave back.
      Python owns it.
    """
    #  Tag QXmlStreamPrivateTagStack::tagStack_pop()
    address = self._callAs(
        'QXmlStreamPrivateTagStack',
        'ritual_ZN25QXmlStreamPrivateTagStack12tagStack_popEv',
    )
    return QXmlStreamPrivateTagStack.Tag._cuteOwning(address)

  def tagStack_push(self) -> Optional[Tag]:
    """
    Calls Qt's 'Tag &QXmlStreamPrivateTagStack::tagStack_push()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlstreamprivatetagstack.html#tagStack_push

    Returns
    -------

    Optional[Tag]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  Tag &QXmlStreamPrivateTagStack::tagStack_push()
    address = self._callAs(
        'QXmlStreamPrivateTagStack',
        'ritual_ZN25QXmlStreamPrivateTagStack13tagStack_pushEv',
    )
    return QXmlStreamPrivateTagStack.Tag._cuteAt(address)
