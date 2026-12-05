"""
QSGNodeDumper binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qsgrenderer_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QSGNodeDumper to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from . import QSGNodeVisitor

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QSGNode
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QSGNode = WAIT['QSGNode']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSGNodeDumper(QSGNodeVisitor):
  """
  The cute side of Qt's QSGNodeDumper: a plain Python object standing in
  front of one C++ QSGNodeDumper.

  It is built on the cute 'QSGNodeVisitor', as Qt's QSGNodeDumper is built on
  Qt's QSGNodeVisitor, and has everything that class has.

  C++ hands a QSGNodeDumper around as a copy, so every C++ QSGNodeDumper
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSGNodeDumper that has a ritual and that Python can
  call so far, 3 names in all: 'dump', 'visitNode', 'visitChildren'. It can
  be made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QSGNodeDumper that Python can read are attributes, 1 in all: 'm_indent';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSGNodeDumper::~QSGNodeDumper()': the destructor: Python removes
    its C++ QSGNodeDumper by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QSGNodeDumper is created at the first use, not by
    'QSGNodeDumper(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSGNodeDumper back gives a copy the ritual made for
    Python, in a new cute QSGNodeDumper.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QSGNode)
  @overload(NoneType)
  def dump(n: Optional[QSGNode]) -> None:
    """
    Calls Qt's 'void QSGNodeDumper::dump(QSGNode *n)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgnodedumper.html#dump

    Parameters
    ----------

    n : Optional[QSGNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGNodeDumper::dump(QSGNode *n)
    Rituals.callFrom(
        'QtQuick', 'ritual_ZN13QSGNodeDumper4dumpEP7QSGNode',
        CuteMixin._addressOf(n, 'QSGNode'),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSGNodeDumper'

  #  Qt's '~QSGNodeDumper()'. Naming it makes this a value class: Python owns
  #  every C++ QSGNodeDumper behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN13QSGNodeDumperD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSGNodeDumper, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_indent = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_indent.GET
  def _getM_indent(self) -> int:
    """
    Reads Qt's data member 'int QSGNodeDumper::m_indent'.
    """
    #  reads the data member int QSGNodeDumper::m_indent
    return self.uglySide.call('ritual_get_13QSGNodeDumper8m_indent')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_indent.SET
  def _setM_indent(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSGNodeDumper::m_indent'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_indent', value, int)
    #  writes the data member int QSGNodeDumper::m_indent
    self.uglySide.call('ritual_set_13QSGNodeDumper8m_indent', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSGNodeDumper:
    """
    Gives a new QSGNodeDumper made by Qt's copy constructor: a C++
    QSGNodeDumper of its own, which Python owns, holding what this one holds.
    """
    return QSGNodeDumper(self)

  def __deepcopy__(self, memo: dict) -> QSGNodeDumper:
    """As '__copy__': C++ copies a QSGNodeDumper whole."""
    return QSGNodeDumper(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QSGNodeDumper::QSGNodeDumper()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qsgnodedumper.html#QSGNodeDumper
    """
    #  QSGNodeDumper::QSGNodeDumper()
    self._noteCreation(QSGNodeDumper, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN13QSGNodeDumperC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSGNodeDumper) -> None:
    """
    Notes what was given, for Qt's 'QSGNodeDumper::QSGNodeDumper(const
    QSGNodeDumper &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qsgnodedumper.html#QSGNodeDumper

    Parameters
    ----------

    other : QSGNodeDumper
      Passed on as a value: Qt reads the C++ QSGNodeDumper, which stays
      Python's own.
    """
    #  QSGNodeDumper::QSGNodeDumper(const QSGNodeDumper &other)
    self._noteCreation(QSGNodeDumper, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN13QSGNodeDumperC1ERKS_', self._valueOf(other),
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

  @overload(QSGNode)
  @overload(NoneType)
  def visitNode(self, n: Optional[QSGNode]) -> None:
    """
    Calls Qt's 'void QSGNodeDumper::visitNode(QSGNode *n)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgnodedumper.html#visitNode

    Parameters
    ----------

    n : Optional[QSGNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGNodeDumper::visitNode(QSGNode *n)
    ritual = 'ritual_ZN13QSGNodeDumper9visitNodeEP7QSGNode'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN13QSGNodeDumper9visitNodeEP7QSGNode'
    self.uglySide.call(ritual, self._addressOf(n, 'QSGNode'))

  @overload(QSGNode)
  @overload(NoneType)
  def visitChildren(self, n: Optional[QSGNode]) -> None:
    """
    Calls Qt's 'void QSGNodeDumper::visitChildren(QSGNode *n)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgnodedumper.html#visitChildren

    Parameters
    ----------

    n : Optional[QSGNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGNodeDumper::visitChildren(QSGNode *n)
    ritual = 'ritual_ZN13QSGNodeDumper13visitChildrenEP7QSGNode'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN13QSGNodeDumper13visitChildrenEP7QSGNode'
    self.uglySide.call(ritual, self._addressOf(n, 'QSGNode'))
