"""
QSGDistanceFieldGlyphConsumer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qsgadaptationlayer_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QSGDistanceFieldGlyphConsumer to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class QSGDistanceFieldGlyphConsumer(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSGDistanceFieldGlyphConsumer: a plain Python object
  standing in front of one C++ QSGDistanceFieldGlyphConsumer.

  What exists
  -----------

  Every function of Qt's QSGDistanceFieldGlyphConsumer that has a ritual and
  that Python can call so far, 1 name in all: 'invalidateGlyphs'. None can be
  made from Python: one comes out of a function of another class that gives
  one back. The data members of Qt's QSGDistanceFieldGlyphConsumer that
  Python can read are attributes, 1 in all: 'node'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSGDistanceFieldGlyphConsumer::~QSGDistanceFieldGlyphConsumer()':
    the destructor: Python never removes a C++ QSGDistanceFieldGlyphConsumer.

  What has no ritual
  ------------------

  1 of the 3 functions Qt declares: 1 the class is abstract, so C++ cannot
  make one, and the C++ class of ours does not fill in every function it
  leaves open.

  What to expect
  --------------

  - The C++ QSGDistanceFieldGlyphConsumer is created at the first use, not by
    'QSGDistanceFieldGlyphConsumer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSGDistanceFieldGlyphConsumer.
  - Each name of Qt's QSGDistanceFieldGlyphConsumer that has no cute function
    yet, '__init__', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSGDistanceFieldGlyphConsumer'

  #  The functions Qt calls itself that QSGDistanceFieldGlyphConsumer is the
  #  first to declare and that cannot be handed to Python yet, each as Qt
  #  declares it. A class of a program that writes one of them anew is
  #  refused, since Qt would never call what it wrote; see
  #  'CuteMixin._refuseLeftOut'.
  __virtual_left_out__ = {
      'invalidateGlyphs': (
          'void QSGDistanceFieldGlyphConsumer::invalidateGlyphs(const '
          'QList<quint32> &)',
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSGDistanceFieldGlyphConsumer, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  node = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @node.GET
  def _getNode(self) -> QIntrusiveListNode:
    """
    Reads Qt's data member 'QIntrusiveListNode
    QSGDistanceFieldGlyphConsumer::node' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QSGDistanceFieldGlyphConsumer. It keeps this object alive while it is
    held.
    """
    #  reads the data member QIntrusiveListNode
    #      QSGDistanceFieldGlyphConsumer::node
    address = self._callAs(
        'QSGDistanceFieldGlyphConsumer',
        'ritual_get_29QSGDistanceFieldGlyphConsumer4node',
    )
    from ..QtQml import QIntrusiveListNode
    return QIntrusiveListNode._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @node.SET
  def _setNode(self, value: QIntrusiveListNode) -> None:
    """
    Writes Qt's data member 'QIntrusiveListNode
    QSGDistanceFieldGlyphConsumer::node'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtQml import QIntrusiveListNode
    if not isinstance(value, QIntrusiveListNode):
      raise TypeException('node', value, QIntrusiveListNode)
    #  writes the data member QIntrusiveListNode
    #      QSGDistanceFieldGlyphConsumer::node
    self._callAs(
        'QSGDistanceFieldGlyphConsumer',
        'ritual_set_29QSGDistanceFieldGlyphConsumer4node',
        self._valueOf(value),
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
    Qt's 'QSGDistanceFieldGlyphConsumer::QSGDistanceFieldGlyphConsumer()':
    the class is abstract, so C++ cannot make one, and the C++ class of ours
    does not fill in every function it leaves open.
    """
    raise NotImplementedError(
        "'QSGDistanceFieldGlyphConsumer.__init__' has no cute function yet. "
        "Qt's "
        "'QSGDistanceFieldGlyphConsumer::QSGDistanceFieldGlyphConsumer()': "
        "the class is abstract, so C++ cannot make one, and the C++ class "
        "of ours does not fill in every function it leaves open.")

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

  @overload(QList['quint32'])
  def invalidateGlyphs(self, glyphs: QList['quint32']) -> None:
    """
    Calls Qt's 'void QSGDistanceFieldGlyphConsumer::invalidateGlyphs(const
    QList<quint32> &glyphs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdistancefieldglyphconsumer.html

    Parameters
    ----------

    glyphs : QList['quint32']
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QSGDistanceFieldGlyphConsumer::invalidateGlyphs(const
    #      QList<quint32> &glyphs)
    self._callAs(
        'QSGDistanceFieldGlyphConsumer',
        'ritual_ZN29QSGDistanceFieldGlyphConsumer16invalidateGlyphsERK5QLis'
        'tIjE',
        self._valueOf(glyphs),
    )
