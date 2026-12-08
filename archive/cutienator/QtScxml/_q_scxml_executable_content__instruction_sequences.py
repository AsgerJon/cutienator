"""
QScxmlExecutableContent::InstructionSequences binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtScxml/6.12.0/QtScxml/private/qscxmlexecutablecontent_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QScxmlExecutableContent::InstructionSequences to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import QScxmlExecutableContent

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class InstructionSequences(QScxmlExecutableContent.Instruction):
  """
  The cute side of Qt's QScxmlExecutableContent::InstructionSequences: a
  plain Python object standing in front of one C++
  QScxmlExecutableContent::InstructionSequences.

  It is built on the cute 'QScxmlExecutableContent::Instruction', as Qt's
  QScxmlExecutableContent::InstructionSequences is built on Qt's
  QScxmlExecutableContent::Instruction, and has everything that class has.

  C++ hands a QScxmlExecutableContent::InstructionSequences around as a copy,
  so every C++ QScxmlExecutableContent::InstructionSequences behind a cute
  one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QScxmlExecutableContent::InstructionSequences that
  has a ritual and that Python can call so far, 4 names in all: 'kind',
  'sequences', 'size', 'at'. It can be made from Python, in 2 ways; see
  '__init__'. The data members of Qt's
  QScxmlExecutableContent::InstructionSequences that Python can read are
  attributes, 2 in all: 'sequenceCount', 'entryCount'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QScxmlExecutableContent::InstructionSequences::~InstructionSequences()':
    the destructor: Python removes its C++
    QScxmlExecutableContent::InstructionSequences by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QScxmlExecutableContent::InstructionSequences is created at the
    first use, not by 'QScxmlExecutableContent::InstructionSequences(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QScxmlExecutableContent::InstructionSequences back
    gives a copy the ritual made for Python, in a new cute
    QScxmlExecutableContent::InstructionSequences.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def kind() -> QScxmlExecutableContent.Instruction.InstructionType:
    """
    Calls Qt's 'InstructionType
    QScxmlExecutableContent::InstructionSequences::kind()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlexecutablecontent-instructionsequences.html

    Returns
    -------

    QScxmlExecutableContent.Instruction.InstructionType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QScxmlExecutableContent.Instruction.InstructionType(number)' gives.
    """
    #  InstructionType QScxmlExecutableContent::InstructionSequences::kind()
    return QScxmlExecutableContent.Instruction.InstructionType(
        Rituals.callFrom(
            'QtScxml',
            'ritual_ZN23QScxmlExecutableContent20InstructionSequences4kindE'
            'v',
        ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QScxmlExecutableContent::InstructionSequences'

  #  Qt's '~QScxmlExecutableContent::InstructionSequences()'. Naming it makes
  #  this a value class: Python owns every C++
  #  QScxmlExecutableContent::InstructionSequences behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN23QScxmlExecutableContent20InstructionSequencesD1Ev')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QScxmlExecutableContent::InstructionSequences,
  #  each read and written by rituals of its own. A member that is a value of
  #  a class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  sequenceCount = Field()
  entryCount = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @sequenceCount.GET
  def _getSequenceCount(self) -> int:
    """
    Reads Qt's data member 'qint32
    QScxmlExecutableContent::InstructionSequences::sequenceCount'.
    """
    #  reads the data member qint32
    #      QScxmlExecutableContent::InstructionSequences::sequenceCount
    return self.uglySide.call(
        'ritual_get_23QScxmlExecutableContent20InstructionSequences13sequen'
        'ceCount',
    )

  @entryCount.GET
  def _getEntryCount(self) -> int:
    """
    Reads Qt's data member 'qint32
    QScxmlExecutableContent::InstructionSequences::entryCount'.
    """
    #  reads the data member qint32
    #      QScxmlExecutableContent::InstructionSequences::entryCount
    return self.uglySide.call(
        'ritual_get_23QScxmlExecutableContent20InstructionSequences10entryC'
        'ount',
    )

  def sequences(
      self,
  ) -> Optional[QScxmlExecutableContent.InstructionSequence]:
    """
    Calls Qt's 'const InstructionSequence
    *QScxmlExecutableContent::InstructionSequences::sequences() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlexecutablecontent-instructionsequences.html

    Returns
    -------

    Optional[QScxmlExecutableContent.InstructionSequence]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const InstructionSequence
    #      *QScxmlExecutableContent::InstructionSequences::sequences() const
    address = self.uglySide.call(
        'ritual_ZNK23QScxmlExecutableContent20InstructionSequences9sequence'
        'sEv',
    )
    return QScxmlExecutableContent.InstructionSequence._cuteAt(address)

  def size(self) -> int:
    """
    Calls Qt's 'int QScxmlExecutableContent::InstructionSequences::size()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlexecutablecontent-instructionsequences.html
    """
    #  int QScxmlExecutableContent::InstructionSequences::size() const
    return self.uglySide.call(
        'ritual_ZNK23QScxmlExecutableContent20InstructionSequences4sizeEv',
    )

  @overload(int)
  def at(self, pos: int) -> Optional[int]:
    """
    Calls Qt's 'const InstructionId
    *QScxmlExecutableContent::InstructionSequences::at(int pos) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlexecutablecontent-instructionsequences.html

    Parameters
    ----------

    pos : int
      Passed on as it is.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'const
      QScxmlExecutableContent::InstructionId *', as a number; None when Qt
      gave back no address.
    """
    #  const InstructionId
    #      *QScxmlExecutableContent::InstructionSequences::at(int pos) const
    return self.uglySide.call(
        'ritual_ZNK23QScxmlExecutableContent20InstructionSequences2atEi',
        pos,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @sequenceCount.SET
  def _setSequenceCount(self, value: int) -> None:
    """
    Writes Qt's data member 'qint32
    QScxmlExecutableContent::InstructionSequences::sequenceCount'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('sequenceCount', value, int)
    #  writes the data member qint32
    #      QScxmlExecutableContent::InstructionSequences::sequenceCount
    self.uglySide.call(
        'ritual_set_23QScxmlExecutableContent20InstructionSequences13sequen'
        'ceCount',
        value,
    )

  @entryCount.SET
  def _setEntryCount(self, value: int) -> None:
    """
    Writes Qt's data member 'qint32
    QScxmlExecutableContent::InstructionSequences::entryCount'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('entryCount', value, int)
    #  writes the data member qint32
    #      QScxmlExecutableContent::InstructionSequences::entryCount
    self.uglySide.call(
        'ritual_set_23QScxmlExecutableContent20InstructionSequences10entryC'
        'ount',
        value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> InstructionSequences:
    """
    Gives a new QScxmlExecutableContent::InstructionSequences made by Qt's
    copy constructor: a C++ QScxmlExecutableContent::InstructionSequences of
    its own, which Python owns, holding what this one holds.
    """
    return InstructionSequences(self)

  def __deepcopy__(self, memo: dict) -> InstructionSequences:
    """As '__copy__': C++ copies a QScxmlExecutableContent::InstructionSequences whole."""
    return InstructionSequences(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QScxmlExecutableContent::InstructionSequences::InstructionSequences()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlexecutablecontent-instructionsequences.html
    """
    #  QScxmlExecutableContent::InstructionSequences::InstructionSequences()
    self._noteCreation(InstructionSequences, lambda: Rituals.callFrom(
        'QtScxml',
        'ritual_ZN23QScxmlExecutableContent20InstructionSequencesC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: InstructionSequences) -> None:
    """
    Notes what was given, for Qt's
    'QScxmlExecutableContent::InstructionSequences::InstructionSequences(
    const QScxmlExecutableContent::InstructionSequences &other)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlexecutablecontent-instructionsequences.html

    Parameters
    ----------

    other : InstructionSequences
      Passed on as a value: Qt reads the C++
      QScxmlExecutableContent::InstructionSequences, which stays Python's
      own.
    """
    #  QScxmlExecutableContent::InstructionSequences::
    #      InstructionSequences(const
    #      QScxmlExecutableContent::InstructionSequences &other)
    self._noteCreation(InstructionSequences, lambda: Rituals.callFrom(
        'QtScxml',
        'ritual_ZN23QScxmlExecutableContent20InstructionSequencesC1ERKS0_',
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
