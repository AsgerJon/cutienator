"""
QTextBuilder binding of Qt Designer's textbuilder_p.h
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-21 (his order of 2026-12-14) from Qt
#  Designer's private header 'textbuilder_p.h', Qt 6.12.0, and kept by
#  hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ._dom_children import domCheckWhole, domHandBack

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QVariant
  from . import DomProperty
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QVariant = WAIT['QVariant']
  DomProperty = WAIT['DomProperty']


class QTextBuilder(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt Designer's QTextBuilder: what a form builder reads
  the texts of a form with, as 'load' makes the text of an element
  '<string>', and writes them with, as 'save' does. Qt declares it in its
  private header 'textbuilder_p.h'. A program makes one as
  'QTextBuilder()', and a class of a program built on QAbstractFormBuilder
  is handed the one the form builder uses by 'textBuilder', and hands it
  another by 'setTextBuilder'.

  What exists
  -----------

  Every function Qt declares, 3 names: 'loadText', 'toNativeValue',
  'saveText'. It can be made from Python, in 2 ways; see '__init__'.

  What to expect
  --------------

  - Python owns each C++ QTextBuilder it makes, and removes it when the
    cute object goes, until it is handed to a form builder by
    'setTextBuilder': Qt owns it from there on, and deletes it as another
    one takes its place, when every use of it raises 'RuntimeError'.
  - A class of a program built on QTextBuilder can write anew 'loadText',
    'toNativeValue' and 'saveText': a form builder holding the object
    calls it as it reads or writes a form, as Qt's own 'QUiLoader' has
    one that translates each text. The DomProperty Qt hands such a
    function is lent for that call alone, as Qt deletes the form it read
    when 'load' ends: what the program keeps of it, and what it read of
    it, raises 'RuntimeError' from then on. The DomProperty a 'saveText'
    of a program gives back is the program's own, new, and Qt's from then
    on: its use ends as it is given; None says there is none, as Qt's own
    'saveText' always gives. One Qt lent, or one in a tree already, is
    refused with 'ValueError', as Qt would delete it twice.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++: None among them where Qt reads the object without
    looking, as the DomProperty of 'loadText'.
  - A DomProperty whose kind names a child 'take...' took out is refused
    with 'ValueError', as Qt reads that child without looking; see
    '_dom_children.domCheckWhole'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTextBuilder'

  #  A C++ QTextBuilder Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_cute_q_text_builder_take'

  #  The functions Qt calls itself that QTextBuilder declares. A class of a
  #  program built on it can write one anew, and Qt then calls that. For
  #  each name: the key C++ knows the function by, what it gives, and what
  #  it takes. The DomProperty Qt hands is lent for the call alone, as a
  #  'value' Qt copies none of; the one 'saveText' gives back goes as
  #  'memory', the address '__virtual_turns__' gives.
  __virtual_functions__ = {
      'loadText': (
          ('_ZNK12QTextBuilder8loadTextEPK11DomProperty',
           ('address', 'value', 'QtCore:QVariant'),
           (
               ('address', 'value', 'QtDesigner:DomProperty'),
           )),
      ),
      'toNativeValue': (
          ('_ZNK12QTextBuilder13toNativeValueERK8QVariant',
           ('address', 'value', 'QtCore:QVariant'),
           (
               ('address', 'value', 'QtCore:QVariant'),
           )),
      ),
      'saveText': (
          ('_ZNK12QTextBuilder8saveTextERK8QVariant',
           ('address', 'memory', ''),
           (
               ('address', 'value', 'QtCore:QVariant'),
           )),
      ),
  }

  #  The function called in the place of 'saveText' of a program, which
  #  calls that and gives Qt the address of the DomProperty it gave.
  __virtual_turns__ = {'saveText': '_handText'}

  #  Qt's '~QTextBuilder()'. Python owns every C++ QTextBuilder it makes,
  #  and removes it by this ritual, until it hands it to Qt.
  __delete_ritual__ = 'ritual_cute_q_text_builder_delete'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(DomProperty)
  def loadText(self, property: DomProperty) -> QVariant:
    """
    Calls Qt's 'QVariant QTextBuilder::loadText(const DomProperty
    *property) const': the text of an element '<string>'; an empty
    QVariant for any other.

    Parameters
    ----------

    property : DomProperty
      The element of the form, which Qt reads for the call alone. Not
      None: Qt reads it without looking.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QTextBuilder::loadText(const DomProperty *property) const
    domCheckWhole(property, 'loadText')
    ritual = 'ritual_cute_q_text_builder_loadText'
    if self.uglySide.isOurs():
      ritual = 'ritual_cute_q_text_builder_own_loadText'
    address = self.uglySide.call(ritual, self._lentAddressOf(property))
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  @overload(QVariant)
  def toNativeValue(self, value: QVariant) -> QVariant:
    """
    Calls Qt's 'QVariant QTextBuilder::toNativeValue(const QVariant &value)
    const': what a form builder sets as the value of a property, of what
    'loadText' gave; Qt's own gives 'value' as it is.

    Parameters
    ----------

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays
      Python's own.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QTextBuilder::toNativeValue(const QVariant &value) const
    ritual = 'ritual_cute_q_text_builder_toNativeValue'
    if self.uglySide.isOurs():
      ritual = 'ritual_cute_q_text_builder_own_toNativeValue'
    address = self.uglySide.call(ritual, self._valueOf(value))
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  @overload(QVariant)
  def saveText(self, value: QVariant) -> Optional[DomProperty]:
    """
    Calls Qt's 'DomProperty *QTextBuilder::saveText(const QVariant &value)
    const': the element of the form a form builder writes for a text. Qt's
    own gives None, always; Qt Designer's writes one.

    Parameters
    ----------

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays
      Python's own.

    Returns
    -------

    Optional[DomProperty]
      A new DomProperty, which Python owns, or None.
    """
    #  DomProperty *QTextBuilder::saveText(const QVariant &value) const
    ritual = 'ritual_cute_q_text_builder_saveText'
    if self.uglySide.isOurs():
      ritual = 'ritual_cute_q_text_builder_own_saveText'
    address = self.uglySide.call(ritual, self._valueOf(value))
    if not address:
      return None
    from . import DomProperty
    return DomProperty._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QTextBuilder:
    """
    Gives a new QTextBuilder made by the copy constructor C++ writes
    itself: a C++ QTextBuilder of its own, which Python owns. A
    QTextBuilder holds nothing, so the copy is of Qt's class, whatever the
    class of this one.
    """
    return QTextBuilder(self)

  def __deepcopy__(self, memo: dict) -> QTextBuilder:
    """As '__copy__': C++ copies a QTextBuilder whole."""
    return QTextBuilder(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QTextBuilder::QTextBuilder()', which is
    called at the first use.
    """
    #  QTextBuilder::QTextBuilder()
    self._noteCreation(QTextBuilder, lambda: Rituals.callFrom(
        'QtDesigner', 'ritual_cute_q_text_builder_new',
    ))

  @overload(THIS)
  def __init__(self, other: QTextBuilder) -> None:
    """
    Calls the copy constructor C++ writes itself,
    'QTextBuilder::QTextBuilder(const QTextBuilder &other)', at once, as
    C++ does.

    Parameters
    ----------

    other : QTextBuilder
      Passed on as a value: Qt reads the C++ QTextBuilder, which stays
      whose it was.
    """
    #  QTextBuilder::QTextBuilder(const QTextBuilder &other)
    self._noteCreation(QTextBuilder, lambda: Rituals.callFrom(
        'QtDesigner', 'ritual_cute_q_text_builder_copy',
        self._valueOf(other),
    ))
    self._getUglySide()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _handText(self, value: QVariant) -> Optional[int]:
    """Calls the 'saveText' a class of the program wrote, and gives Qt the
    DomProperty it gave, or no address for None, as Qt looks; see
    '_dom_children.domHandBack'."""
    from . import DomProperty
    given = self._askVirtual('saveText', value)
    return domHandBack('saveText', given, DomProperty, False)
