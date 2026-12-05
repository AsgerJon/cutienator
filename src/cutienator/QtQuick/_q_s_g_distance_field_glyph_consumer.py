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

from worktoy.dispatch import abstract, overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList


class QSGDistanceFieldGlyphConsumer(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSGDistanceFieldGlyphConsumer: a plain Python object
  standing in front of one C++ QSGDistanceFieldGlyphConsumer.

  What exists
  -----------

  Every function of Qt's QSGDistanceFieldGlyphConsumer that has a ritual and
  that Python can call so far, 1 name in all: 'invalidateGlyphs'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  QSGDistanceFieldGlyphConsumer that Python can read are attributes, 1 in
  all: 'node'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSGDistanceFieldGlyphConsumer::~QSGDistanceFieldGlyphConsumer()':
    the destructor: Python never removes a C++ QSGDistanceFieldGlyphConsumer.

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

  #  A C++ QSGDistanceFieldGlyphConsumer Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSGDistanceFieldGlyphConsumer'

  #  The functions Qt calls itself that QSGDistanceFieldGlyphConsumer is the
  #  first to declare. A class of a program built on it can write one anew,
  #  and Qt then calls that. For each name: the key C++ knows the function
  #  by, what it gives, and what it takes.
  __virtual_functions__ = {
      'invalidateGlyphs': (
          ('_ZN29QSGDistanceFieldGlyphConsumer16invalidateGlyphsERK5QListIj'
           'E',
           ('nothing', 'nothing', ''),
           (
               ('address', 'list', 'QList|number:quint32'),
           )),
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

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSGDistanceFieldGlyphConsumer::QSGDistanceFieldGlyphConsumer()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdistancefieldglyphconsumer.html
    """
    #  QSGDistanceFieldGlyphConsumer::QSGDistanceFieldGlyphConsumer()
    self._noteCreation(
        QSGDistanceFieldGlyphConsumer, lambda: Rituals.callFrom(
            'QtQuick', 'ritual_ZN29QSGDistanceFieldGlyphConsumerC1Ev',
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

  @overload(QList['quint32'])
  @abstract
  def invalidateGlyphs(self, glyphs: QList['quint32']) -> None:
    """
    Qt's 'void QSGDistanceFieldGlyphConsumer::invalidateGlyphs(const
    QList<quint32> &glyphs)', an abstract method: a class built on
    QSGDistanceFieldGlyphConsumer writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdistancefieldglyphconsumer.html

    Parameters
    ----------

    glyphs : QList['quint32']
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
