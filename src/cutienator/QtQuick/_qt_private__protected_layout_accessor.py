"""
QtPrivate::ProtectedLayoutAccessor binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquicktextdocument_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QtPrivate::ProtectedLayoutAccessor to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..QtGui import QAbstractTextDocumentLayout

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never

  from ..QtGui import QTextCharFormat


class ProtectedLayoutAccessor(QAbstractTextDocumentLayout):
  """
  The cute side of Qt's QtPrivate::ProtectedLayoutAccessor: a plain Python
  object standing in front of one C++ QtPrivate::ProtectedLayoutAccessor.

  It is built on the cute 'QAbstractTextDocumentLayout', as Qt's
  QtPrivate::ProtectedLayoutAccessor is built on Qt's
  QAbstractTextDocumentLayout, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QtPrivate::ProtectedLayoutAccessor that has a ritual
  and that Python can call so far, 1 name in all: 'formatAccessor'. None can
  be made from Python: one comes out of a function of another class that
  gives one back.

  What has no ritual
  ------------------

  1 of the 2 functions Qt declares: 1 the compiler refuses its ritual as it
  would be written here.

  What to expect
  --------------

  - The C++ QtPrivate::ProtectedLayoutAccessor is created at the first use,
    not by 'QtPrivate::ProtectedLayoutAccessor(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QtPrivate::ProtectedLayoutAccessor.
  - Qt tells when it has removed the C++ QtPrivate::ProtectedLayoutAccessor.
    Every call on the cute object, and every use of it as an argument, then
    raises 'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QtPrivate::ProtectedLayoutAccessor that has no cute
    function yet, '__init__', holds a function that raises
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
  __qt_class__ = 'QtPrivate::ProtectedLayoutAccessor'

  #  A C++ QtPrivate::ProtectedLayoutAccessor Python makes is of a C++ class
  #  of ours, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QtPrivate_ProtectedLayoutAccessor'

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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QtPrivate::ProtectedLayoutAccessor::ProtectedLayoutAccessor()': the
    compiler refuses its ritual as it would be written here: call to
    implicitly-deleted default constructor of
    'CuteQtPrivate_ProtectedLayoutAccessor'.
    """
    raise NotImplementedError(
        "'QtPrivate.ProtectedLayoutAccessor.__init__' has no cute function "
        "yet. Qt's "
        "'QtPrivate::ProtectedLayoutAccessor::ProtectedLayoutAccessor()': "
        "the compiler refuses its ritual as it would be written here: call "
        "to implicitly-deleted default constructor of "
        "'CuteQtPrivate_ProtectedLayoutAccessor'.")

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

  @overload(int)
  def formatAccessor(self, pos: int) -> QTextCharFormat:
    """
    Calls Qt's 'QTextCharFormat
    QtPrivate::ProtectedLayoutAccessor::formatAccessor(int pos)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-protectedlayoutaccessor.html

    Parameters
    ----------

    pos : int
      Passed on as it is.

    Returns
    -------

    QTextCharFormat
      A new cute QTextCharFormat around the copy Qt gave back. Python owns
      it.
    """
    #  QTextCharFormat QtPrivate::ProtectedLayoutAccessor::formatAccessor(int
    #      pos)
    address = self.uglySide.call(
        'ritual_ZN9QtPrivate23ProtectedLayoutAccessor14formatAccessorEi',
        pos,
    )
    from ..QtGui import QTextCharFormat
    return QTextCharFormat._cuteOwning(address)
