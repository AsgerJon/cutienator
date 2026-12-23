"""
QResourceBuilder binding of Qt Designer's resourcebuilder_p.h
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-21 (his order of 2026-12-14) from Qt
#  Designer's private header 'resourcebuilder_p.h', Qt 6.12.0, and kept by
#  hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ._dom_children import domCheckWhole, domHandBack

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QDir, QStringList, QVariant
  from . import DomProperty, DomResourceIcon
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDir = WAIT['QDir']
  QVariant = WAIT['QVariant']
  DomProperty = WAIT['DomProperty']
  DomResourceIcon = WAIT['DomResourceIcon']


class QResourceBuilder(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt Designer's QResourceBuilder: what a form builder
  reads the icons and pictures of a form with, as 'load' makes a QIcon or
  a QPixmap of an element '<iconset>' or '<pixmap>', and writes them with,
  as 'save' does. Qt declares it in its private header
  'resourcebuilder_p.h'. A program makes one as 'QResourceBuilder()', and
  a class of a program built on QAbstractFormBuilder is handed the one the
  form builder uses by 'resourceBuilder', and hands it another by
  'setResourceBuilder'.

  What exists
  -----------

  Every function Qt declares, 9 names: 'loadResource', 'toNativeValue',
  'saveResource', 'isResourceProperty', 'isResourceType',
  'themeIconNames', 'themeIconIndex', 'fullyQualifiedThemeIconName',
  'iconStateFlags'; and Qt's enum 'IconStateFlags', in here. It can be
  made from Python, in 2 ways; see '__init__'.

  What to expect
  --------------

  - Python owns each C++ QResourceBuilder it makes, and removes it when
    the cute object goes, until it is handed to a form builder by
    'setResourceBuilder': Qt owns it from there on, and deletes it as
    another one takes its place, when every use of it raises
    'RuntimeError'.
  - A class of a program built on QResourceBuilder can write anew
    'loadResource', 'toNativeValue', 'saveResource', 'isResourceProperty'
    and 'isResourceType': a form builder holding the object calls it as
    it reads or writes a form. The DomProperty Qt hands such a function is
    lent for that call alone, as Qt deletes the form it read when 'load'
    ends: what the program keeps of it, and what it read of it, raises
    'RuntimeError' from then on. The DomProperty a 'saveResource' of a
    program gives back is the program's own, new, and Qt's from then on:
    its use ends as it is given; None says there is none, as Qt's own
    'saveResource' always gives. One Qt lent, or one in a tree already, is
    refused with 'ValueError', as Qt would delete it twice.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++: None among them where Qt reads the object without
    looking, as the DomProperty of 'loadResource'.
  - A DomProperty whose kind names a child 'take...' took out is refused
    with 'ValueError', as Qt reads that child without looking; see
    '_dom_children.domCheckWhole'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def themeIconNames() -> QStringList:
    """
    Calls Qt's 'const QStringList &QResourceBuilder::themeIconNames()': the
    names of the icons of a theme Qt knows by a member of
    'QIcon.ThemeIcon', in its order, as 'DocumentNew'.

    Returns
    -------

    QStringList
      A new cute list around a copy of Qt's. Python owns it.
    """
    #  const QStringList &QResourceBuilder::themeIconNames()
    address = Rituals.callFrom(
        'QtDesigner', 'ritual_cute_q_resource_builder_themeIconNames',
    )
    from ..QtCore import QStringList
    return QStringList._cuteOwning(address)

  @staticmethod
  @overload(str)
  def themeIconIndex(name: str) -> int:
    """
    Calls Qt's 'int QResourceBuilder::themeIconIndex(QStringView name)':
    the place of 'name' among 'themeIconNames', as the member of
    'QIcon.ThemeIcon' of that name has it, or -1. A name may be written
    whole, as 'QIcon::ThemeIcon::DocumentNew'.

    Parameters
    ----------

    name : str
      The name, which Qt reads for the call alone.
    """
    #  int QResourceBuilder::themeIconIndex(QStringView name)
    return Rituals.callFrom(
        'QtDesigner', 'ritual_cute_q_resource_builder_themeIconIndex', name,
    )

  @staticmethod
  @overload(int)
  def fullyQualifiedThemeIconName(i: int) -> str:
    """
    Calls Qt's 'QString QResourceBuilder::fullyQualifiedThemeIconName(int
    i)': the name at the place 'i' of 'themeIconNames', written whole, as
    'QIcon::ThemeIcon::DocumentNew'; '' where there is none, as for -1.

    Parameters
    ----------

    i : int
      Passed on as it is. Qt looks whether there is a name there.
    """
    #  QString QResourceBuilder::fullyQualifiedThemeIconName(int i)
    return Rituals.callFrom(
        'QtDesigner',
        'ritual_cute_q_resource_builder_fullyQualifiedThemeIconName', i,
    )

  @staticmethod
  @overload(DomResourceIcon)
  def iconStateFlags(resIcon: DomResourceIcon) -> int:
    """
    Calls Qt's 'int QResourceBuilder::iconStateFlags(const DomResourceIcon
    *resIcon)': which of the 8 files of the states of an icon 'resIcon'
    names, each a member of 'IconStateFlags', joined as numbers, as Qt
    gives them.

    Parameters
    ----------

    resIcon : DomResourceIcon
      The element '<iconset>', which Qt reads for the call alone. Not
      None: Qt reads it without looking.
    """
    #  int QResourceBuilder::iconStateFlags(const DomResourceIcon
    #      *resIcon)
    domCheckWhole(resIcon, 'iconStateFlags')
    return Rituals.callFrom(
        'QtDesigner', 'ritual_cute_q_resource_builder_iconStateFlags',
        CuteMixin._lentAddressOf(resIcon),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  The enum Qt writes inside QResourceBuilder, as in C++.

  class IconStateFlags(CuteNum):
    """
    The enum 'QResourceBuilder::IconStateFlags' of Qt: the states of an
    icon an element '<iconset>' may name a file for, each a bit of what
    'iconStateFlags' gives.
    """

    NormalOff = Kee[int](1)
    NormalOn = Kee[int](2)
    DisabledOff = Kee[int](4)
    DisabledOn = Kee[int](8)
    ActiveOff = Kee[int](16)
    ActiveOn = Kee[int](32)
    SelectedOff = Kee[int](64)
    SelectedOn = Kee[int](128)

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QResourceBuilder'

  #  A C++ QResourceBuilder Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_cute_q_resource_builder_take'

  #  The functions Qt calls itself that QResourceBuilder declares. A class
  #  of a program built on it can write one anew, and Qt then calls that.
  #  For each name: the key C++ knows the function by, what it gives, and
  #  what it takes. The DomProperty Qt hands is lent for the call alone, as
  #  a 'value' Qt copies none of; the one 'saveResource' gives back goes as
  #  'memory', the address '__virtual_turns__' gives.
  __virtual_functions__ = {
      'loadResource': (
          ('_ZNK16QResourceBuilder12loadResourceERK4QDirPK11DomProperty',
           ('address', 'value', 'QtCore:QVariant'),
           (
               ('address', 'value', 'QtCore:QDir'),
               ('address', 'value', 'QtDesigner:DomProperty'),
           )),
      ),
      'toNativeValue': (
          ('_ZNK16QResourceBuilder13toNativeValueERK8QVariant',
           ('address', 'value', 'QtCore:QVariant'),
           (
               ('address', 'value', 'QtCore:QVariant'),
           )),
      ),
      'saveResource': (
          ('_ZNK16QResourceBuilder12saveResourceERK4QDirRK8QVariant',
           ('address', 'memory', ''),
           (
               ('address', 'value', 'QtCore:QDir'),
               ('address', 'value', 'QtCore:QVariant'),
           )),
      ),
      'isResourceProperty': (
          ('_ZNK16QResourceBuilder18isResourcePropertyEPK11DomProperty',
           ('bool', 'number', ''),
           (
               ('address', 'value', 'QtDesigner:DomProperty'),
           )),
      ),
      'isResourceType': (
          ('_ZNK16QResourceBuilder14isResourceTypeERK8QVariant',
           ('bool', 'number', ''),
           (
               ('address', 'value', 'QtCore:QVariant'),
           )),
      ),
  }

  #  The function called in the place of 'saveResource' of a program, which
  #  calls that and gives Qt the address of the DomProperty it gave.
  __virtual_turns__ = {'saveResource': '_handResource'}

  #  Qt's '~QResourceBuilder()'. Python owns every C++ QResourceBuilder it
  #  makes, and removes it by this ritual, until it hands it to Qt.
  __delete_ritual__ = 'ritual_cute_q_resource_builder_delete'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QDir, DomProperty)
  def loadResource(
      self,
      workingDirectory: QDir,
      property: DomProperty,
  ) -> QVariant:
    """
    Calls Qt's 'QVariant QResourceBuilder::loadResource(const QDir
    &workingDirectory, const DomProperty *property) const': the QPixmap of
    an element '<pixmap>', or the QIcon of an element '<iconset>', its
    files read from 'workingDirectory'; an empty QVariant for any other.

    Parameters
    ----------

    workingDirectory : QDir
      Passed on as a value: Qt reads the C++ QDir, which stays Python's
      own.

    property : DomProperty
      The element of the form, which Qt reads for the call alone. Not
      None: Qt reads it without looking.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QResourceBuilder::loadResource(const QDir
    #      &workingDirectory, const DomProperty *property) const
    domCheckWhole(property, 'loadResource')
    ritual = 'ritual_cute_q_resource_builder_loadResource'
    if self.uglySide.isOurs():
      ritual = 'ritual_cute_q_resource_builder_own_loadResource'
    address = self.uglySide.call(
        ritual, self._valueOf(workingDirectory),
        self._lentAddressOf(property),
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  @overload(QVariant)
  def toNativeValue(self, value: QVariant) -> QVariant:
    """
    Calls Qt's 'QVariant QResourceBuilder::toNativeValue(const QVariant
    &value) const': what a form builder sets as the value of a property,
    of what 'loadResource' gave; Qt's own gives 'value' as it is.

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
    #  QVariant QResourceBuilder::toNativeValue(const QVariant &value) const
    ritual = 'ritual_cute_q_resource_builder_toNativeValue'
    if self.uglySide.isOurs():
      ritual = 'ritual_cute_q_resource_builder_own_toNativeValue'
    address = self.uglySide.call(ritual, self._valueOf(value))
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  @overload(QDir, QVariant)
  def saveResource(
      self,
      workingDirectory: QDir,
      value: QVariant,
  ) -> Optional[DomProperty]:
    """
    Calls Qt's 'DomProperty *QResourceBuilder::saveResource(const QDir
    &workingDirectory, const QVariant &value) const': the element of the
    form a form builder writes for an icon or a picture. Qt's own gives
    None, always; Qt Designer's writes one.

    Parameters
    ----------

    workingDirectory : QDir
      Passed on as a value: Qt reads the C++ QDir, which stays Python's
      own.

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays
      Python's own.

    Returns
    -------

    Optional[DomProperty]
      A new DomProperty, which Python owns, or None.
    """
    #  DomProperty *QResourceBuilder::saveResource(const QDir
    #      &workingDirectory, const QVariant &value) const
    ritual = 'ritual_cute_q_resource_builder_saveResource'
    if self.uglySide.isOurs():
      ritual = 'ritual_cute_q_resource_builder_own_saveResource'
    address = self.uglySide.call(
        ritual, self._valueOf(workingDirectory), self._valueOf(value),
    )
    if not address:
      return None
    from . import DomProperty
    return DomProperty._cuteOwning(address)

  @overload(DomProperty)
  def isResourceProperty(self, p: DomProperty) -> bool:
    """
    Calls Qt's 'bool QResourceBuilder::isResourceProperty(const DomProperty
    *p) const': whether a form builder hands 'p' to 'loadResource'; Qt's
    own says so for an element '<pixmap>' and one '<iconset>'.

    Parameters
    ----------

    p : DomProperty
      The element of the form, which Qt reads for the call alone. Not
      None: Qt reads it without looking.
    """
    #  bool QResourceBuilder::isResourceProperty(const DomProperty *p) const
    domCheckWhole(p, 'isResourceProperty')
    ritual = 'ritual_cute_q_resource_builder_isResourceProperty'
    if self.uglySide.isOurs():
      ritual = 'ritual_cute_q_resource_builder_own_isResourceProperty'
    return self.uglySide.call(ritual, self._lentAddressOf(p))

  @overload(QVariant)
  def isResourceType(self, value: QVariant) -> bool:
    """
    Calls Qt's 'bool QResourceBuilder::isResourceType(const QVariant &value)
    const': whether a form builder hands 'value' to 'saveResource'; Qt's
    own says so for a QPixmap and a QIcon.

    Parameters
    ----------

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays
      Python's own.
    """
    #  bool QResourceBuilder::isResourceType(const QVariant &value) const
    ritual = 'ritual_cute_q_resource_builder_isResourceType'
    if self.uglySide.isOurs():
      ritual = 'ritual_cute_q_resource_builder_own_isResourceType'
    return self.uglySide.call(ritual, self._valueOf(value))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QResourceBuilder:
    """
    Gives a new QResourceBuilder made by the copy constructor C++ writes
    itself: a C++ QResourceBuilder of its own, which Python owns. A
    QResourceBuilder holds nothing, so the copy is of Qt's class, whatever
    the class of this one.
    """
    return QResourceBuilder(self)

  def __deepcopy__(self, memo: dict) -> QResourceBuilder:
    """As '__copy__': C++ copies a QResourceBuilder whole."""
    return QResourceBuilder(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QResourceBuilder::QResourceBuilder()',
    which is called at the first use.
    """
    #  QResourceBuilder::QResourceBuilder()
    self._noteCreation(QResourceBuilder, lambda: Rituals.callFrom(
        'QtDesigner', 'ritual_cute_q_resource_builder_new',
    ))

  @overload(THIS)
  def __init__(self, other: QResourceBuilder) -> None:
    """
    Calls the copy constructor C++ writes itself,
    'QResourceBuilder::QResourceBuilder(const QResourceBuilder &other)', at
    once, as C++ does.

    Parameters
    ----------

    other : QResourceBuilder
      Passed on as a value: Qt reads the C++ QResourceBuilder, which stays
      whose it was.
    """
    #  QResourceBuilder::QResourceBuilder(const QResourceBuilder &other)
    self._noteCreation(QResourceBuilder, lambda: Rituals.callFrom(
        'QtDesigner', 'ritual_cute_q_resource_builder_copy',
        self._valueOf(other),
    ))
    self._getUglySide()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _handResource(
      self,
      workingDirectory: QDir,
      value: QVariant,
  ) -> Optional[int]:
    """Calls the 'saveResource' a class of the program wrote, and gives Qt
    the DomProperty it gave, or no address for None, as Qt looks; see
    '_dom_children.domHandBack'."""
    from . import DomProperty
    given = self._askVirtual('saveResource', workingDirectory, value)
    return domHandBack('saveResource', given, DomProperty, False)
