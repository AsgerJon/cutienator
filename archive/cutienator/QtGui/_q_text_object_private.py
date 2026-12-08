"""
QTextObjectPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qtextobject_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QTextObjectPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QObjectPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QTextDocument, QTextObject
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QTextDocument = WAIT['QTextDocument']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QTextObjectPrivate(QObjectPrivate):
  """
  The cute side of Qt's QTextObjectPrivate: a plain Python object standing in
  front of one C++ QTextObjectPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QTextObjectPrivate is
  built on Qt's QObjectPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QTextObjectPrivate that has a ritual and that Python
  can call so far, 1 name in all: 'q_func'. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's QTextObjectPrivate that
  Python can read are attributes, 2 in all: 'pieceTable', 'objectIndex'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QTextObject *QTextObjectPrivate::q_func() const': takes in
    Python what 'QTextObject *QTextObjectPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ QTextObjectPrivate is created at the first use, not by
    'QTextObjectPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QTextObjectPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTextObjectPrivate'

  #  What C++ makes a QTextObjectPrivate of, unasked, where a
  #  QTextObjectPrivate is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QTextObjectPrivate is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QTextDocument',)

  #  A C++ QTextObjectPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QTextObjectPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QTextObjectPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  pieceTable = Field()
  objectIndex = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @pieceTable.GET
  def _getPieceTable(self) -> Optional[QTextDocumentPrivate]:
    """
    Reads Qt's data member 'QTextDocumentPrivate *
    QTextObjectPrivate::pieceTable'.
    """
    #  reads the data member QTextDocumentPrivate *
    #      QTextObjectPrivate::pieceTable
    address = self.uglySide.call(
        'ritual_get_18QTextObjectPrivate10pieceTable',
    )
    from . import QTextDocumentPrivate
    return QTextDocumentPrivate._cuteAt(address)

  @objectIndex.GET
  def _getObjectIndex(self) -> int:
    """
    Reads Qt's data member 'int QTextObjectPrivate::objectIndex'.
    """
    #  reads the data member int QTextObjectPrivate::objectIndex
    return self.uglySide.call('ritual_get_18QTextObjectPrivate11objectIndex')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @pieceTable.SET
  def _setPieceTable(self, value: QTextDocumentPrivate) -> None:
    """
    Writes Qt's data member 'QTextDocumentPrivate *
    QTextObjectPrivate::pieceTable'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QTextDocumentPrivate
    if not isinstance(value, (QTextDocumentPrivate, NoneType)):
      raise TypeException(
          'pieceTable', value, QTextDocumentPrivate, NoneType)
    #  writes the data member QTextDocumentPrivate *
    #      QTextObjectPrivate::pieceTable
    self.uglySide.call(
        'ritual_set_18QTextObjectPrivate10pieceTable',
        self._addressOf(value),
    )

  @objectIndex.SET
  def _setObjectIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int QTextObjectPrivate::objectIndex'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('objectIndex', value, int)
    #  writes the data member int QTextObjectPrivate::objectIndex
    self.uglySide.call('ritual_set_18QTextObjectPrivate11objectIndex', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QTextDocument)
  @overload(NoneType)
  def __init__(self, doc: Optional[QTextDocument]) -> None:
    """
    Notes what was given, for Qt's
    'QTextObjectPrivate::QTextObjectPrivate(QTextDocument *doc)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextobjectprivate.html#QTextObjectPrivate

    Parameters
    ----------

    doc : Optional[QTextDocument]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QTextObjectPrivate::QTextObjectPrivate(QTextDocument *doc)
    self._noteCreation(QTextObjectPrivate, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN18QTextObjectPrivateC1EP13QTextDocument',
        self._addressOf(doc),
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

  def q_func(self) -> Optional[QTextObject]:
    """
    Calls Qt's 'QTextObject *QTextObjectPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qtextobjectprivate.html#q_func

    Returns
    -------

    Optional[QTextObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QTextObject *QTextObjectPrivate::q_func()
    address = self.uglySide.call('ritual_ZN18QTextObjectPrivate6q_funcEv')
    from . import QTextObject
    return QTextObject._cuteAt(address)
