"""
QPdf::Stroker binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qpdf_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QPdf::Stroker to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from . import QPainter

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QPen
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPen = WAIT['QPen']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class Stroker(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QPdf::Stroker: a plain Python object standing in
  front of one C++ QPdf::Stroker.

  What exists
  -----------

  Every function of Qt's QPdf::Stroker that has a ritual and that Python can
  call so far, 1 name in all: 'setPen'. None can be made from Python: one
  comes out of a function of another class that gives one back. The data
  members of Qt's QPdf::Stroker that Python can read are attributes, 5 in
  all: 'stream', 'first', 'matrix', 'cosmeticPen', 'stroker'; see the section
  'NAMESPACE'.

  What has no ritual
  ------------------

  2 of the 3 functions Qt declares: 2 leans on 'QPdf.

  What to expect
  --------------

  - The C++ QPdf::Stroker is created at the first use, not by
    'QPdf::Stroker(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QPdf::Stroker.
  - Each name of Qt's QPdf::Stroker that has no cute function yet,
    '__init__', 'strokePath', holds a function that raises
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
  __qt_class__ = 'QPdf::Stroker'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPdf::Stroker, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  stream = Field()
  first = Field()
  matrix = Field()
  cosmeticPen = Field()
  stroker = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @stream.GET
  def _getStream(self) -> Optional[QPdf.ByteStream]:
    """
    Reads Qt's data member 'QPdf::ByteStream * QPdf::Stroker::stream'.
    """
    #  reads the data member ByteStream * QPdf::Stroker::stream
    address = self.uglySide.call('ritual_get_4QPdf7Stroker6stream')
    return QPdf.ByteStream._cuteAt(address)

  @first.GET
  def _getFirst(self) -> bool:
    """
    Reads Qt's data member 'bool QPdf::Stroker::first'.
    """
    #  reads the data member bool QPdf::Stroker::first
    return self.uglySide.call('ritual_get_4QPdf7Stroker5first')

  @matrix.GET
  def _getMatrix(self) -> QTransform:
    """
    Reads Qt's data member 'QTransform QPdf::Stroker::matrix' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QPdf::Stroker. It keeps this object alive while it is held.
    """
    #  reads the data member QTransform QPdf::Stroker::matrix
    address = self.uglySide.call('ritual_get_4QPdf7Stroker6matrix')
    from . import QTransform
    return QTransform._cuteInside(address, self)

  @cosmeticPen.GET
  def _getCosmeticPen(self) -> bool:
    """
    Reads Qt's data member 'bool QPdf::Stroker::cosmeticPen'.
    """
    #  reads the data member bool QPdf::Stroker::cosmeticPen
    return self.uglySide.call('ritual_get_4QPdf7Stroker11cosmeticPen')

  @stroker.GET
  def _getStroker(self) -> Optional[QStrokerOps]:
    """
    Reads Qt's data member 'QStrokerOps * QPdf::Stroker::stroker'.
    """
    #  reads the data member QStrokerOps * QPdf::Stroker::stroker
    address = self.uglySide.call('ritual_get_4QPdf7Stroker7stroker')
    from . import QStrokerOps
    return QStrokerOps._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @stream.SET
  def _setStream(self, value: QPdf.ByteStream) -> None:
    """
    Writes Qt's data member 'QPdf::ByteStream * QPdf::Stroker::stream'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QPdf.ByteStream, NoneType)):
      raise TypeException('stream', value, QPdf.ByteStream, NoneType)
    #  writes the data member ByteStream * QPdf::Stroker::stream
    self.uglySide.call(
        'ritual_set_4QPdf7Stroker6stream', self._addressOf(value),
    )

  @first.SET
  def _setFirst(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QPdf::Stroker::first'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('first', value, bool)
    #  writes the data member bool QPdf::Stroker::first
    self.uglySide.call('ritual_set_4QPdf7Stroker5first', value)

  @matrix.SET
  def _setMatrix(self, value: QTransform) -> None:
    """
    Writes Qt's data member 'QTransform QPdf::Stroker::matrix'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QTransform
    if not isinstance(value, QTransform):
      raise TypeException('matrix', value, QTransform)
    #  writes the data member QTransform QPdf::Stroker::matrix
    self.uglySide.call(
        'ritual_set_4QPdf7Stroker6matrix', self._valueOf(value),
    )

  @cosmeticPen.SET
  def _setCosmeticPen(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QPdf::Stroker::cosmeticPen'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('cosmeticPen', value, bool)
    #  writes the data member bool QPdf::Stroker::cosmeticPen
    self.uglySide.call('ritual_set_4QPdf7Stroker11cosmeticPen', value)

  @stroker.SET
  def _setStroker(self, value: QStrokerOps) -> None:
    """
    Writes Qt's data member 'QStrokerOps * QPdf::Stroker::stroker'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QStrokerOps
    if not isinstance(value, (QStrokerOps, NoneType)):
      raise TypeException('stroker', value, QStrokerOps, NoneType)
    #  writes the data member QStrokerOps * QPdf::Stroker::stroker
    self.uglySide.call(
        'ritual_set_4QPdf7Stroker7stroker', self._addressOf(value),
    )

  @overload(QPen, QPainter.RenderHints)
  def setPen(self, pen: QPen, hints: QPainter.RenderHints) -> None:
    """
    Calls Qt's 'void QPdf::Stroker::setPen(const QPen &pen,
    QPainter::RenderHints hints)'.

    Qt's own words: https://doc.qt.io/qt-6/qpdf-stroker.html#setPen

    Parameters
    ----------

    pen : QPen
      Passed on as a value: Qt reads the C++ QPen, which stays Python's own.

    hints : QPainter.RenderHints
      Passed on as its number.
    """
    #  void QPdf::Stroker::setPen(const QPen &pen, QPainter::RenderHints
    #      hints)
    self.uglySide.call(
        'ritual_ZN4QPdf7Stroker6setPenERK4QPen6QFlagsIN8QPainter10RenderHin'
        'tEE',
        self._valueOf(pen), hints.value,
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
    Qt's 'QPdf::Stroker::Stroker()': leans on
    'QPdf::ByteStream::operator<<(char const*)', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QPdf.Stroker.__init__' has no cute function yet. Qt's "
        "'QPdf::Stroker::Stroker()': leans on "
        "'QPdf::ByteStream::operator<<(char const*)', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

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
  def strokePath(*__, **_) -> Never:
    """
    Qt's 'void QPdf::Stroker::strokePath(const QPainterPath &path)': leans on
    'QPdf::ByteStream::operator<<(char const*)', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QPdf.Stroker.strokePath' has no cute function yet. Qt's 'void "
        "QPdf::Stroker::strokePath(const QPainterPath &path)': leans on "
        "'QPdf::ByteStream::operator<<(char const*)', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")
