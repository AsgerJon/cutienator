"""
QTextDocumentFragmentPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qtextdocumentfragment_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QTextDocumentFragmentPrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QTextDocumentFragmentPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QTextDocumentFragmentPrivate: a plain Python object
  standing in front of one C++ QTextDocumentFragmentPrivate.

  What exists
  -----------

  No function of Qt's QTextDocumentFragmentPrivate yet. None can be made from
  Python: one comes out of a function of another class that gives one back.
  The data members of Qt's QTextDocumentFragmentPrivate that Python can read
  are attributes, 3 in all: 'ref', 'doc', 'importedFromPlainText'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QTextDocumentFragmentPrivate::~QTextDocumentFragmentPrivate()': the
    destructor: Python never removes a C++ QTextDocumentFragmentPrivate.

  What has no ritual
  ------------------

  6 of the 7 functions Qt declares: 4 forbidden; 2 leans on 'QTextCopyHelper.

  What to expect
  --------------

  - The C++ QTextDocumentFragmentPrivate is created at the first use, not by
    'QTextDocumentFragmentPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QTextDocumentFragmentPrivate.
  - Each name of Qt's QTextDocumentFragmentPrivate that has no cute function
    yet, '__init__', 'insert', holds a function that raises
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
  __qt_class__ = 'QTextDocumentFragmentPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QTextDocumentFragmentPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  ref = Field()
  doc = Field()
  importedFromPlainText = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @ref.GET
  def _getRef(self) -> QAtomicInt:
    """
    Reads Qt's data member 'QAtomicInt QTextDocumentFragmentPrivate::ref' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QTextDocumentFragmentPrivate. It keeps this
    object alive while it is held.
    """
    #  reads the data member QAtomicInt QTextDocumentFragmentPrivate::ref
    address = self.uglySide.call(
        'ritual_get_28QTextDocumentFragmentPrivate3ref',
    )
    from ..QtCore import QAtomicInt
    return QAtomicInt._cuteInside(address, self)

  @doc.GET
  def _getDoc(self) -> Optional[QTextDocument]:
    """
    Reads Qt's data member 'QTextDocument *
    QTextDocumentFragmentPrivate::doc'.
    """
    #  reads the data member QTextDocument *
    #      QTextDocumentFragmentPrivate::doc
    address = self.uglySide.call(
        'ritual_get_28QTextDocumentFragmentPrivate3doc',
    )
    from . import QTextDocument
    return QTextDocument._cuteAt(address)

  @importedFromPlainText.GET
  def _getImportedFromPlainText(self) -> int:
    """
    Reads Qt's data member 'uint
    QTextDocumentFragmentPrivate::importedFromPlainText'.
    """
    #  reads the data member uint
    #      QTextDocumentFragmentPrivate::importedFromPlainText
    return self.uglySide.call(
        'ritual_get_28QTextDocumentFragmentPrivate21importedFromPlainText',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @ref.SET
  def _setRef(self, value: QAtomicInt) -> None:
    """
    Writes Qt's data member 'QAtomicInt QTextDocumentFragmentPrivate::ref'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QAtomicInt
    if not isinstance(value, QAtomicInt):
      raise TypeException('ref', value, QAtomicInt)
    #  writes the data member QAtomicInt QTextDocumentFragmentPrivate::ref
    self.uglySide.call(
        'ritual_set_28QTextDocumentFragmentPrivate3ref',
        self._valueOf(value),
    )

  @doc.SET
  def _setDoc(self, value: QTextDocument) -> None:
    """
    Writes Qt's data member 'QTextDocument *
    QTextDocumentFragmentPrivate::doc'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QTextDocument
    if not isinstance(value, (QTextDocument, NoneType)):
      raise TypeException('doc', value, QTextDocument, NoneType)
    #  writes the data member QTextDocument *
    #      QTextDocumentFragmentPrivate::doc
    self.uglySide.call(
        'ritual_set_28QTextDocumentFragmentPrivate3doc',
        self._addressOf(value),
    )

  @importedFromPlainText.SET
  def _setImportedFromPlainText(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    QTextDocumentFragmentPrivate::importedFromPlainText'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('importedFromPlainText', value, int)
    #  writes the data member uint
    #      QTextDocumentFragmentPrivate::importedFromPlainText
    self.uglySide.call(
        'ritual_set_28QTextDocumentFragmentPrivate21importedFromPlainText',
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QTextDocumentFragmentPrivate::QTextDocumentFragmentPrivate(const
    QTextCursor &cursor)': leans on
    'QTextCopyHelper::QTextCopyHelper(QTextCursor const&, QTextCursor const&,
    bool, QTextCharFormat const&)', which Qt's source does not mark for use
    from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QTextDocumentFragmentPrivate.__init__' has no cute function yet. "
        "Qt's "
        "'QTextDocumentFragmentPrivate::QTextDocumentFragmentPrivate(const "
        "QTextCursor &cursor)': leans on "
        "'QTextCopyHelper::QTextCopyHelper(QTextCursor const&, QTextCursor "
        "const&, bool, QTextCharFormat const&)', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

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
  def insert(*__, **_) -> Never:
    """
    Qt's 'void QTextDocumentFragmentPrivate::insert(QTextCursor &cursor)
    const': leans on 'QTextCopyHelper::QTextCopyHelper(QTextCursor const&,
    QTextCursor const&, bool, QTextCharFormat const&)', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QTextDocumentFragmentPrivate.insert' has no cute function yet. "
        "Qt's 'void QTextDocumentFragmentPrivate::insert(QTextCursor "
        "&cursor) const': leans on "
        "'QTextCopyHelper::QTextCopyHelper(QTextCursor const&, QTextCursor "
        "const&, bool, QTextCharFormat const&)', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")
