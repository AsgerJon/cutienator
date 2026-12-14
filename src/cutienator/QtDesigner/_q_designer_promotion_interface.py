"""
QDesignerPromotionInterface binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/abstractpromotioninterface.h, Qt 6.12.0. Changes made here are
#  lost, save '_createPromotedClassList', 'promotedClasses',
#  '__virtual_functions__', written by hand on 2026-12-07 and kept by hand;
#  see bin/dev_tooling/by_hand.txt. Taken out by hand on 2026-12-07:
#  '__virtual_left_out__', which held the function promotedClasses alone, now
#  among the virtual functions.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import AbstractCute, CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList, QSet

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QString
  from . import QDesignerWidgetDataBaseItemInterface
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QString = WAIT['QString']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QDesignerPromotionInterface(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QDesignerPromotionInterface: a plain Python object
  standing in front of one C++ QDesignerPromotionInterface.

  What exists
  -----------

  Every function of Qt's QDesignerPromotionInterface that has a ritual and
  that Python can call so far, 7 names in all:
  'referencedPromotedClassNames', 'addPromotedClass', 'removePromotedClass',
  'changePromotedClassName', 'setPromotedClassIncludeFile',
  'promotionBaseClasses', 'promotedClasses'. It can be made from Python, in
  1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDesignerPromotionInterface::~QDesignerPromotionInterface()': the
    destructor: Python never removes a C++ QDesignerPromotionInterface.

  What has no ritual
  ------------------

  4 of the 13 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ QDesignerPromotionInterface is created at the first use, not by
    'QDesignerPromotionInterface(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QDesignerPromotionInterface.
  - 'promotedClasses' is written by hand, as the other abstract methods are
    written: a class built on QDesignerPromotionInterface writes it, giving
    a 'QList[QDesignerPromotionInterface.PromotedClass]' (or a list or tuple
    of PromotedClass, made into one), and Qt calls what it wrote. That list
    of Qt, Qt's 'PromotedClasses', is completed at the end of this file by
    '_createPromotedClassList', on rituals written by hand on 2026-12-07.
  """

  #  The classes Qt writes inside QDesignerPromotionInterface, each a class
  #  in here as in C++.

  class PromotedClass(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QDesignerPromotionInterface::PromotedClass: a plain
    Python object standing in front of one C++
    QDesignerPromotionInterface::PromotedClass.

    C++ hands a QDesignerPromotionInterface::PromotedClass around as a copy,
    so every C++ QDesignerPromotionInterface::PromotedClass behind a cute one
    is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QDesignerPromotionInterface::PromotedClass yet. It
    can be made from Python, in 2 ways; see '__init__'. The data members of
    Qt's QDesignerPromotionInterface::PromotedClass that Python can read are
    attributes, 2 in all: 'baseItem', 'promotedItem'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QDesignerPromotionInterface::PromotedClass::~PromotedClass()':
      the destructor: Python removes its C++
      QDesignerPromotionInterface::PromotedClass by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QDesignerPromotionInterface::PromotedClass is created by
      'QDesignerPromotionInterface::PromotedClass(...)' at once where it is
      handed a cute object, a list, a map or memory, which Qt reads as it is
      then, as C++ does; else at the first use.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QDesignerPromotionInterface::PromotedClass back
      gives a copy the ritual made for Python, in a new cute
      QDesignerPromotionInterface::PromotedClass.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QDesignerPromotionInterface::PromotedClass'

    #  Qt's '~QDesignerPromotionInterface::PromotedClass()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QDesignerPromotionInterface::PromotedClass behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN27QDesignerPromotionInterface13PromotedClassD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QDesignerPromotionInterface::PromotedClass,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    baseItem = Field()
    promotedItem = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @baseItem.GET
    def _getBaseItem(self) -> Optional[QDesignerWidgetDataBaseItemInterface]:
      """
      Reads Qt's data member 'QDesignerWidgetDataBaseItemInterface *
      QDesignerPromotionInterface::PromotedClass::baseItem'.
      """
      #  reads the data member QDesignerWidgetDataBaseItemInterface *
      #      QDesignerPromotionInterface::PromotedClass::baseItem
      address = self.uglySide.call(
          'ritual_get_27QDesignerPromotionInterface13PromotedClass8baseItem',
      )
      from . import QDesignerWidgetDataBaseItemInterface
      return QDesignerWidgetDataBaseItemInterface._cuteAt(address)

    @promotedItem.GET
    def _getPromotedItem(
        self,
    ) -> Optional[QDesignerWidgetDataBaseItemInterface]:
      """
      Reads Qt's data member 'QDesignerWidgetDataBaseItemInterface *
      QDesignerPromotionInterface::PromotedClass::promotedItem'.
      """
      #  reads the data member QDesignerWidgetDataBaseItemInterface *
      #      QDesignerPromotionInterface::PromotedClass::promotedItem
      address = self.uglySide.call(
          'ritual_get_27QDesignerPromotionInterface13PromotedClass12promote'
          'dItem',
      )
      from . import QDesignerWidgetDataBaseItemInterface
      return QDesignerWidgetDataBaseItemInterface._cuteAt(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @baseItem.SET
    def _setBaseItem(
        self,
        value: QDesignerWidgetDataBaseItemInterface,
    ) -> None:
      """
      Writes Qt's data member 'QDesignerWidgetDataBaseItemInterface *
      QDesignerPromotionInterface::PromotedClass::baseItem'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      from . import QDesignerWidgetDataBaseItemInterface
      if not isinstance(value, (QDesignerWidgetDataBaseItemInterface, NoneType)):
        raise TypeException(
            'baseItem', value, QDesignerWidgetDataBaseItemInterface, NoneType)
      #  writes the data member QDesignerWidgetDataBaseItemInterface *
      #      QDesignerPromotionInterface::PromotedClass::baseItem
      self.uglySide.call(
          'ritual_set_27QDesignerPromotionInterface13PromotedClass8baseItem',
          self._addressOf(value),
      )

    @promotedItem.SET
    def _setPromotedItem(
        self,
        value: QDesignerWidgetDataBaseItemInterface,
    ) -> None:
      """
      Writes Qt's data member 'QDesignerWidgetDataBaseItemInterface *
      QDesignerPromotionInterface::PromotedClass::promotedItem'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      from . import QDesignerWidgetDataBaseItemInterface
      if not isinstance(value, (QDesignerWidgetDataBaseItemInterface, NoneType)):
        raise TypeException(
            'promotedItem', value, QDesignerWidgetDataBaseItemInterface, NoneType)
      #  writes the data member QDesignerWidgetDataBaseItemInterface *
      #      QDesignerPromotionInterface::PromotedClass::promotedItem
      self.uglySide.call(
          'ritual_set_27QDesignerPromotionInterface13PromotedClass12promote'
          'dItem',
          self._addressOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> PromotedClass:
      """
      Gives a new QDesignerPromotionInterface::PromotedClass made by Qt's
      copy constructor: a C++ QDesignerPromotionInterface::PromotedClass of
      its own, which Python owns, holding what this one holds.
      """
      return QDesignerPromotionInterface.PromotedClass(self)

    def __deepcopy__(self, memo: dict) -> PromotedClass:
      """As '__copy__': C++ copies a QDesignerPromotionInterface::PromotedClass whole."""
      return QDesignerPromotionInterface.PromotedClass(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QDesignerPromotionInterface::PromotedClass::PromotedClass()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qdesignerpromotioninterface-promotedclass.html
      """
      #  QDesignerPromotionInterface::PromotedClass::PromotedClass()
      self._noteCreation(
          QDesignerPromotionInterface.PromotedClass,
          lambda: Rituals.callFrom(
              'QtDesigner',
              'ritual_ZN27QDesignerPromotionInterface13PromotedClassC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QDesignerPromotionInterface.PromotedClass,
    ) -> None:
      """
      Calls Qt's
      'QDesignerPromotionInterface::PromotedClass::PromotedClass(const
      QDesignerPromotionInterface::PromotedClass &other)' at once, as C++
      does: Qt reads what it is handed as it is now.

      Qt's own words:
      https://doc.qt.io/qt-6/qdesignerpromotioninterface-promotedclass.html

      Parameters
      ----------

      other : QDesignerPromotionInterface.PromotedClass
        Passed on as a value: Qt reads the C++
        QDesignerPromotionInterface::PromotedClass, which stays Python's own.
      """
      #  QDesignerPromotionInterface::PromotedClass::PromotedClass(const
      #      QDesignerPromotionInterface::PromotedClass &other)
      self._noteCreation(
          QDesignerPromotionInterface.PromotedClass,
          lambda: Rituals.callFrom(
              'QtDesigner',
              'ritual_ZN27QDesignerPromotionInterface13PromotedClassC1ERKS0'
              '_',
              self._valueOf(other),
          ))
      self._getUglySide()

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

  #  Qt's 'QList<QDesignerPromotionInterface::PromotedClass>': the list of
  #  QDesignerPromotionInterface::PromotedClass, which 'QList[PromotedClass]'
  #  gives. It is made here, so that there is one as soon as there can be a
  #  QDesignerPromotionInterface::PromotedClass.
  QList.createSpecialization(
      PromotedClass, 'value',
      make='ritual_list_make_QDesignerPromotionInterface__PromotedClass',
      add='ritual_list_add_QDesignerPromotionInterface__PromotedClass',
      size='ritual_list_size_QDesignerPromotionInterface__PromotedClass',
      at='ritual_list_at_QDesignerPromotionInterface__PromotedClass',
      drop='ritual_list_drop_QDesignerPromotionInterface__PromotedClass',
  )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDesignerPromotionInterface'

  #  A C++ QDesignerPromotionInterface Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QDesignerPromotionInterface'

  #  The functions Qt calls itself that QDesignerPromotionInterface is the
  #  first to declare. A class of a program built on it can write one anew,
  #  and Qt then calls that. For each name: the key C++ knows the function
  #  by, what it gives, and what it takes.
  __virtual_functions__ = {
      'promotedClasses': (
          ('_ZNK27QDesignerPromotionInterface15promotedClassesEv',
           ('address', 'list',
            'QList|QtDesigner:QDesignerPromotionInterface.PromotedClass'),
           ()),
      ),
      'referencedPromotedClassNames': (
          ('_ZNK27QDesignerPromotionInterface28referencedPromotedClassNames'
           'Ev',
           ('address', 'list', 'QSet|text'),
           ()),
      ),
      'addPromotedClass': (
          ('_ZN27QDesignerPromotionInterface16addPromotedClassERK7QStringS2'
           '_S2_PS0_',
           ('bool', 'number', ''),
           (
               ('address', 'text', ''),
               ('address', 'text', ''),
               ('address', 'text', ''),
               ('address', 'address', 'QtCore:QString'),
           )),
      ),
      'removePromotedClass': (
          ('_ZN27QDesignerPromotionInterface19removePromotedClassERK7QStrin'
           'gPS0_',
           ('bool', 'number', ''),
           (
               ('address', 'text', ''),
               ('address', 'address', 'QtCore:QString'),
           )),
      ),
      'changePromotedClassName': (
          ('_ZN27QDesignerPromotionInterface23changePromotedClassNameERK7QS'
           'tringS2_PS0_',
           ('bool', 'number', ''),
           (
               ('address', 'text', ''),
               ('address', 'text', ''),
               ('address', 'address', 'QtCore:QString'),
           )),
      ),
      'setPromotedClassIncludeFile': (
          ('_ZN27QDesignerPromotionInterface27setPromotedClassIncludeFileER'
           'K7QStringS2_PS0_',
           ('bool', 'number', ''),
           (
               ('address', 'text', ''),
               ('address', 'text', ''),
               ('address', 'address', 'QtCore:QString'),
           )),
      ),
      'promotionBaseClasses': (
          ('_ZNK27QDesignerPromotionInterface20promotionBaseClassesEv',
           ('address', 'list',
            'QList|QtDesigner:QDesignerWidgetDataBaseItemInterface'),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @AbstractCute
  def promotedClasses(
      self,
  ) -> QList[QDesignerPromotionInterface.PromotedClass]:
    """
    Qt's 'PromotedClasses QDesignerPromotionInterface::promotedClasses()
    const', an abstract method: a class built on QDesignerPromotionInterface
    writes it, and Qt calls what it wrote. worktoy's '@abstract' makes no
    object of a class that leaves it unwritten. Written by hand on
    2026-12-07, as the other abstract methods of the class are written,
    once Qt's list of promoted classes had rituals; see
    '_createPromotedClassList'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerpromotioninterface.html#promotedClasses

    Returns
    -------

    QList[QDesignerPromotionInterface.PromotedClass]
      The list Qt is handed, Qt's 'PromotedClasses'. A list or tuple of
      PromotedClass is made into one; anything else is refused with
      'TypeError' where Qt calls the function.

    Called on an object Qt made of a class of its own, it calls Qt's,
    which that class writes in C++.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerPromotionInterface, as 'super().promotedClasses(...)': Qt has
      no 'promotedClasses' of its own to run.
    """
    #  Written by hand on 2026-12-14 (the ledger's P79): the call to Qt,
    #  for an object Qt made of a class of its own, in the shape of
    #  'promotionBaseClasses' below. The list is a copy the ritual made
    #  for Python, which Python removes.
    #  PromotedClasses QDesignerPromotionInterface::promotedClasses() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerPromotionInterface has no
      'promotedClasses' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZNK27QDesignerPromotionInterface15promotedClassesEv',
    )
    return QList[QDesignerPromotionInterface.PromotedClass]._cuteOwning(
        address)

  @AbstractCute
  def referencedPromotedClassNames(self) -> QSet[str]:
    """
    Qt's 'QSet<QString>
    QDesignerPromotionInterface::referencedPromotedClassNames() const', an
    abstract method: a class built on QDesignerPromotionInterface writes it,
    and Qt calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerpromotioninterface.html

    Returns
    -------

    QSet[str]
      A new cute set around the copy Qt gave back. Python owns it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerPromotionInterface, as
      'super().referencedPromotedClassNames()': Qt has no
      'referencedPromotedClassNames' of its own to run.
    """
    #  QSet<QString>
    #      QDesignerPromotionInterface::referencedPromotedClassNames() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerPromotionInterface has no
      'referencedPromotedClassNames' of its own: it is an abstract method,
      which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZNK27QDesignerPromotionInterface28referencedPromotedClassNa'
        'mesEv',
    )
    return QSet[str]._cuteOwning(address)

  @AbstractCute
  def promotionBaseClasses(
      self,
  ) -> QList[QDesignerWidgetDataBaseItemInterface]:
    """
    Qt's 'QList<QDesignerWidgetDataBaseItemInterface *>
    QDesignerPromotionInterface::promotionBaseClasses() const', an abstract
    method: a class built on QDesignerPromotionInterface writes it, and Qt
    calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerpromotioninterface.html

    Returns
    -------

    QList[QDesignerWidgetDataBaseItemInterface]
      A new cute list around the copy Qt gave back. Python owns it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerPromotionInterface, as 'super().promotionBaseClasses()': Qt
      has no 'promotionBaseClasses' of its own to run.
    """
    #  QList<QDesignerWidgetDataBaseItemInterface *>
    #      QDesignerPromotionInterface::promotionBaseClasses() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerPromotionInterface has no
      'promotionBaseClasses' of its own: it is an abstract method, which
      '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZNK27QDesignerPromotionInterface20promotionBaseClassesEv',
    )
    from . import QDesignerWidgetDataBaseItemInterface
    return QList[QDesignerWidgetDataBaseItemInterface]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str, str, QString)
  @overload(str, str, NoneType)
  @AbstractCute
  def setPromotedClassIncludeFile(
      self,
      className: str,
      includeFile: str,
      errorMessage: Optional[QString],
  ) -> bool:
    """
    Qt's 'bool QDesignerPromotionInterface::setPromotedClassIncludeFile(const
    QString &className, const QString &includeFile, QString *errorMessage)',
    an abstract method: a class built on QDesignerPromotionInterface writes
    it, and Qt calls what it wrote. No object is made of a class that leaves
    it unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt
    made of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerpromotioninterface.html

    Parameters
    ----------

    className : str
      Passed on as it is: a QString is made of it for the call.

    includeFile : str
      Passed on as it is: a QString is made of it for the call.

    errorMessage : Optional[QString]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerPromotionInterface, as
      'super().setPromotedClassIncludeFile(className, includeFile,
      errorMessage)': Qt has no 'setPromotedClassIncludeFile' of its own to
      run.
    """
    #  bool QDesignerPromotionInterface::setPromotedClassIncludeFile(const
    #      QString &className, const QString &includeFile, QString
    #      *errorMessage)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerPromotionInterface has no
      'setPromotedClassIncludeFile' of its own: it is an abstract method,
      which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZN27QDesignerPromotionInterface27setPromotedClassIncludeFil'
        'eERK7QStringS2_PS0_',
        className, includeFile, self._addressOf(errorMessage),
    )

  @staticmethod
  def _createPromotedClassList() -> type:
    """
    Completes and gives the class of Qt's
    'QList<QDesignerPromotionInterface::PromotedClass>', Qt's
    'QDesignerPromotionInterface::PromotedClasses', which
    'QList[QDesignerPromotionInterface.PromotedClass]' gives, on the
    rituals written by hand on 2026-12-07 in 'q_list_of_promoted_classes.cpp'
    of QtDesigner: RitualGenerator's ListExpert wrote none in the ritual
    file of PromotedClass. A PromotedClass crosses as a value. Called at
    the end of this file; completing it again changes nothing.
    """
    return QList.createSpecialization(
        QDesignerPromotionInterface.PromotedClass, 'value',
        make='ritual_cute_promoted_class_list_make',
        add='ritual_cute_promoted_class_list_add',
        size='ritual_cute_promoted_class_list_size',
        at='ritual_cute_promoted_class_list_at',
        drop='ritual_cute_promoted_class_list_drop',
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
    'QDesignerPromotionInterface::QDesignerPromotionInterface()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerpromotioninterface.html
    """
    #  QDesignerPromotionInterface::QDesignerPromotionInterface()
    self._noteCreation(QDesignerPromotionInterface, lambda: Rituals.callFrom(
        'QtDesigner', 'ritual_ZN27QDesignerPromotionInterfaceC1Ev',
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

  @overload(str, str, str, QString)
  @overload(str, str, str, NoneType)
  @AbstractCute
  def addPromotedClass(
      self,
      baseClass: str,
      className: str,
      includeFile: str,
      errorMessage: Optional[QString],
  ) -> bool:
    """
    Qt's 'bool QDesignerPromotionInterface::addPromotedClass(const QString
    &baseClass, const QString &className, const QString &includeFile, QString
    *errorMessage)', an abstract method: a class built on
    QDesignerPromotionInterface writes it, and Qt calls what it wrote. No
    object is made of a class that leaves it unwritten; see 'AbstractCute'.
    Called on an eldritch object, one Qt made of a class of its own that
    writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerpromotioninterface.html#addPromotedClass

    Parameters
    ----------

    baseClass : str
      Passed on as it is: a QString is made of it for the call.

    className : str
      Passed on as it is: a QString is made of it for the call.

    includeFile : str
      Passed on as it is: a QString is made of it for the call.

    errorMessage : Optional[QString]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerPromotionInterface, as 'super().addPromotedClass(baseClass,
      className, includeFile, errorMessage)': Qt has no 'addPromotedClass' of
      its own to run.
    """
    #  bool QDesignerPromotionInterface::addPromotedClass(const QString
    #      &baseClass, const QString &className, const QString &includeFile,
    #      QString *errorMessage)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerPromotionInterface has no
      'addPromotedClass' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZN27QDesignerPromotionInterface16addPromotedClassERK7QStrin'
        'gS2_S2_PS0_',
        baseClass, className, includeFile, self._addressOf(errorMessage),
    )

  @overload(str, QString)
  @overload(str, NoneType)
  @AbstractCute
  def removePromotedClass(
      self,
      className: str,
      errorMessage: Optional[QString],
  ) -> bool:
    """
    Qt's 'bool QDesignerPromotionInterface::removePromotedClass(const QString
    &className, QString *errorMessage)', an abstract method: a class built on
    QDesignerPromotionInterface writes it, and Qt calls what it wrote. No
    object is made of a class that leaves it unwritten; see 'AbstractCute'.
    Called on an eldritch object, one Qt made of a class of its own that
    writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerpromotioninterface.html

    Parameters
    ----------

    className : str
      Passed on as it is: a QString is made of it for the call.

    errorMessage : Optional[QString]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerPromotionInterface, as 'super().removePromotedClass(className,
      errorMessage)': Qt has no 'removePromotedClass' of its own to run.
    """
    #  bool QDesignerPromotionInterface::removePromotedClass(const QString
    #      &className, QString *errorMessage)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerPromotionInterface has no
      'removePromotedClass' of its own: it is an abstract method, which
      '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZN27QDesignerPromotionInterface19removePromotedClassERK7QSt'
        'ringPS0_',
        className, self._addressOf(errorMessage),
    )

  @overload(str, str, QString)
  @overload(str, str, NoneType)
  @AbstractCute
  def changePromotedClassName(
      self,
      oldClassName: str,
      newClassName: str,
      errorMessage: Optional[QString],
  ) -> bool:
    """
    Qt's 'bool QDesignerPromotionInterface::changePromotedClassName(const
    QString &oldClassName, const QString &newClassName, QString
    *errorMessage)', an abstract method: a class built on
    QDesignerPromotionInterface writes it, and Qt calls what it wrote. No
    object is made of a class that leaves it unwritten; see 'AbstractCute'.
    Called on an eldritch object, one Qt made of a class of its own that
    writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerpromotioninterface.html

    Parameters
    ----------

    oldClassName : str
      Passed on as it is: a QString is made of it for the call.

    newClassName : str
      Passed on as it is: a QString is made of it for the call.

    errorMessage : Optional[QString]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerPromotionInterface, as
      'super().changePromotedClassName(oldClassName, newClassName,
      errorMessage)': Qt has no 'changePromotedClassName' of its own to run.
    """
    #  bool QDesignerPromotionInterface::changePromotedClassName(const
    #      QString &oldClassName, const QString &newClassName, QString
    #      *errorMessage)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerPromotionInterface has no
      'changePromotedClassName' of its own: it is an abstract method,
      which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZN27QDesignerPromotionInterface23changePromotedClassNameERK'
        '7QStringS2_PS0_',
        oldClassName, newClassName, self._addressOf(errorMessage),
    )


#  Qt's 'QList<QDesignerPromotionInterface::PromotedClass>', completed by
#  hand on 2026-12-07; see '_createPromotedClassList'.
QDesignerPromotionInterface._createPromotedClassList()
