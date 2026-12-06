"""
QMessageDialogOptions binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/qpa/qplatformdialoghelper.h, Qt 6.12.0. Changes made
#  here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteFlags, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QList
from . import QPlatformDialogHelper

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QPixmap
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPixmap = WAIT['QPixmap']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QMessageDialogOptions(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QMessageDialogOptions: a plain Python object standing
  in front of one C++ QMessageDialogOptions.

  What exists
  -----------

  Every function of Qt's QMessageDialogOptions that has a ritual and that
  Python can call so far, 32 names in all: 'create', 'clone', 'windowTitle',
  'setWindowTitle', 'setStandardIcon', 'standardIcon', 'setIconPixmap',
  'iconPixmap', 'setText', 'text', 'setInformativeText', 'informativeText',
  'setDetailedText', 'detailedText', 'setOption', 'testOption', 'setOptions',
  'options', 'setStandardButtons', 'standardButtons', 'addButton',
  'removeButton', 'customButtons', 'customButton', 'clearCustomButtons',
  'setCheckBox', 'checkBoxLabel', 'checkBoxState', 'setEscapeButton',
  'escapeButton', 'setDefaultButton', 'defaultButton'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QMessageDialogOptions that Python can read are attributes, 1 in all: 'd';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QMessageDialogOptions::~QMessageDialogOptions()': the destructor:
    Python never removes a C++ QMessageDialogOptions.
  - Qt's 'writes the data member QMessageDialogOptionsPrivate *
    QMessageDialogOptions::d': a data member of a type Python has no way to
    hand over yet.

  What has no ritual
  ------------------

  5 of the 39 functions Qt declares: 3 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QMessageDialogOptions is created at the first use, not by
    'QMessageDialogOptions(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QMessageDialogOptions.
  """

  #  The enums Qt writes inside QMessageDialogOptions, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class Option(CuteFlags, scoped=True):
    """
    The flags enum 'QMessageDialogOptions::Option' of Qt, with the 1 names Qt
    gives in it. Qt names the type of its combinations
    'QMessageDialogOptions::Options'. C++ keeps these names inside the enum,
    so the class that holds the enum does not have them.
    """

    DontUseNativeDialog = 0x1

  Options = Option

  class StandardIcon(CuteNum):
    """
    The enum 'QMessageDialogOptions::StandardIcon' of Qt, with the 5 names Qt
    gives in it.
    """

    NoIcon = Kee[int](0)
    Information = Kee[int](1)
    Warning = Kee[int](2)
    Critical = Kee[int](3)
    Question = Kee[int](4)

  #  The classes Qt writes inside QMessageDialogOptions, each a class in here
  #  as in C++.

  class CustomButton(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QMessageDialogOptions::CustomButton: a plain Python
    object standing in front of one C++ QMessageDialogOptions::CustomButton.

    C++ hands a QMessageDialogOptions::CustomButton around as a copy, so
    every C++ QMessageDialogOptions::CustomButton behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QMessageDialogOptions::CustomButton yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QMessageDialogOptions::CustomButton that Python can read are attributes,
    4 in all: 'label', 'role', 'id', 'button'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QMessageDialogOptions::CustomButton::~CustomButton()': the
      destructor: Python removes its C++ QMessageDialogOptions::CustomButton
      by it, and has no other use for it.
    - Qt's 'writes the data member void *
      QMessageDialogOptions::CustomButton::button': a data member of a type
      Python has no way to hand over yet.

    What to expect
    --------------

    - The C++ QMessageDialogOptions::CustomButton is created at the first
      use, not by 'QMessageDialogOptions::CustomButton(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QMessageDialogOptions::CustomButton back gives a
      copy the ritual made for Python, in a new cute
      QMessageDialogOptions::CustomButton.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QMessageDialogOptions::CustomButton'

    #  Qt's '~QMessageDialogOptions::CustomButton()'. Naming it makes this a
    #  value class: Python owns every C++ QMessageDialogOptions::CustomButton
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN21QMessageDialogOptions12CustomButtonD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QMessageDialogOptions::CustomButton, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    label = Field()
    role = Field()
    id = Field()
    button = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @label.GET
    def _getLabel(self) -> str:
      """
      Reads Qt's data member 'QString
      QMessageDialogOptions::CustomButton::label'.
      """
      #  reads the data member QString
      #      QMessageDialogOptions::CustomButton::label
      return self.uglySide.call(
          'ritual_get_21QMessageDialogOptions12CustomButton5label',
      )

    @role.GET
    def _getRole(self) -> QPlatformDialogHelper.ButtonRole:
      """
      Reads Qt's data member 'QPlatformDialogHelper::ButtonRole
      QMessageDialogOptions::CustomButton::role'.
      """
      #  reads the data member QPlatformDialogHelper::ButtonRole
      #      QMessageDialogOptions::CustomButton::role
      return QPlatformDialogHelper.ButtonRole(self.uglySide.call(
          'ritual_get_21QMessageDialogOptions12CustomButton4role',
      ))

    @id.GET
    def _getId(self) -> int:
      """
      Reads Qt's data member 'int QMessageDialogOptions::CustomButton::id'.
      """
      #  reads the data member int QMessageDialogOptions::CustomButton::id
      return self.uglySide.call(
          'ritual_get_21QMessageDialogOptions12CustomButton2id',
      )

    @button.GET
    def _getButton(self) -> Optional[int]:
      """
      Reads Qt's data member 'void *
      QMessageDialogOptions::CustomButton::button'.
      """
      #  reads the data member void *
      #      QMessageDialogOptions::CustomButton::button
      return self.uglySide.call(
          'ritual_get_21QMessageDialogOptions12CustomButton6button',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @label.SET
    def _setLabel(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QMessageDialogOptions::CustomButton::label'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('label', value, str)
      #  writes the data member QString
      #      QMessageDialogOptions::CustomButton::label
      self.uglySide.call(
          'ritual_set_21QMessageDialogOptions12CustomButton5label', value,
      )

    @role.SET
    def _setRole(self, value: QPlatformDialogHelper.ButtonRole) -> None:
      """
      Writes Qt's data member 'QPlatformDialogHelper::ButtonRole
      QMessageDialogOptions::CustomButton::role'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QPlatformDialogHelper.ButtonRole):
        raise TypeException('role', value, QPlatformDialogHelper.ButtonRole)
      #  writes the data member QPlatformDialogHelper::ButtonRole
      #      QMessageDialogOptions::CustomButton::role
      self.uglySide.call(
          'ritual_set_21QMessageDialogOptions12CustomButton4role',
          value.value,
      )

    @id.SET
    def _setId(self, value: int) -> None:
      """
      Writes Qt's data member 'int QMessageDialogOptions::CustomButton::id'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('id', value, int)
      #  writes the data member int QMessageDialogOptions::CustomButton::id
      self.uglySide.call(
          'ritual_set_21QMessageDialogOptions12CustomButton2id', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> CustomButton:
      """
      Gives a new QMessageDialogOptions::CustomButton made by Qt's copy
      constructor: a C++ QMessageDialogOptions::CustomButton of its own,
      which Python owns, holding what this one holds.
      """
      return QMessageDialogOptions.CustomButton(self)

    def __deepcopy__(self, memo: dict) -> CustomButton:
      """As '__copy__': C++ copies a QMessageDialogOptions::CustomButton whole."""
      return QMessageDialogOptions.CustomButton(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(THIS)
    def __init__(self, other: QMessageDialogOptions.CustomButton) -> None:
      """
      Notes what was given, for Qt's
      'QMessageDialogOptions::CustomButton::CustomButton(const
      QMessageDialogOptions::CustomButton &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qmessagedialogoptions-custombutton.html

      Parameters
      ----------

      other : QMessageDialogOptions.CustomButton
        Passed on as a value: Qt reads the C++
        QMessageDialogOptions::CustomButton, which stays Python's own.
      """
      #  QMessageDialogOptions::CustomButton::CustomButton(const
      #      QMessageDialogOptions::CustomButton &other)
      self._noteCreation(
          QMessageDialogOptions.CustomButton, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN21QMessageDialogOptions12CustomButtonC1ERKS0_',
              self._valueOf(other),
          ))

    @overload()
    @overload(int)
    @overload(int, str)
    @overload(int, str, QPlatformDialogHelper.ButtonRole)
    @overload(int, str, QPlatformDialogHelper.ButtonRole, object)
    def __init__(
        self,
        id: int = -1,
        label: str = '',
        role: QPlatformDialogHelper.ButtonRole = (
            QPlatformDialogHelper.ButtonRole.InvalidRole),
        button: object = None,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QMessageDialogOptions::CustomButton::CustomButton(int id, const
      QString &label, QPlatformDialogHelper::ButtonRole role, void *button)',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qmessagedialogoptions-custombutton.html

      Parameters
      ----------

      id : int
        Passed on as it is. May be left out, as in Qt: it is then -1.

      label : str
        Passed on as it is: a QString is made of it for the call. May be left
        out, as in Qt: it is then ''.

      role : QPlatformDialogHelper.ButtonRole
        Passed on as its number. May be left out, as in Qt: it is then
        QPlatformDialogHelper.ButtonRole.InvalidRole.

      button : object
        Memory Qt writes: a writable object with the buffer protocol, as a
        bytearray, a writable memoryview or an array.array, as large as Qt
        needs: Python cannot know how much Qt writes there. Qt is handed
        where it begins. An int is taken as an address and passed on as it
        is, and None as no address. May be left out, as in Qt: it is then
        None.
      """
      #  QMessageDialogOptions::CustomButton::CustomButton(int id, const
      #      QString &label, QPlatformDialogHelper::ButtonRole role, void
      #      *button)
      button = self._memoryOf(button, None, True)
      self._noteCreation(
          QMessageDialogOptions.CustomButton, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN21QMessageDialogOptions12CustomButtonC1EiRK7QString'
              'N21QPlatformDialogHelper10ButtonRoleEPv',
              id, label, role.value, button[0],
          ))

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

  #  Qt's 'QList<QMessageDialogOptions::CustomButton>': the list of
  #  QMessageDialogOptions::CustomButton, which 'QList[CustomButton]' gives.
  #  It is made here, so that there is one as soon as there can be a
  #  QMessageDialogOptions::CustomButton.
  QList.createSpecialization(
      CustomButton, 'value',
      make='ritual_list_make_QMessageDialogOptions__CustomButton',
      add='ritual_list_add_QMessageDialogOptions__CustomButton',
      size='ritual_list_size_QMessageDialogOptions__CustomButton',
      at='ritual_list_at_QMessageDialogOptions__CustomButton',
      drop='ritual_list_drop_QMessageDialogOptions__CustomButton',
  )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def create() -> Optional[QMessageDialogOptions]:
    """
    Calls Qt's 'QSharedPointer<QMessageDialogOptions>
    QMessageDialogOptions::create()'.

    Qt's own words: https://doc.qt.io/qt-6/qmessagedialogoptions.html#create

    Returns
    -------

    Optional[QMessageDialogOptions]
      The cute object the QSharedPointer<QMessageDialogOptions> Qt gave back
      points at, which holds a copy of it, so the object lives as long as
      Python holds it; None when it points at none.
    """
    #  QSharedPointer<QMessageDialogOptions> QMessageDialogOptions::create()
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN21QMessageDialogOptions6createEv',
    )
    return QMessageDialogOptions._cuteShared(
        address,
        'QtGui',
        'QMessageDialogOptions__qsp_QMessageDialogOptions')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QMessageDialogOptions'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QMessageDialogOptions, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  d = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.GET
  def _getD(self) -> Optional[int]:
    """
    Reads Qt's data member 'QMessageDialogOptionsPrivate *
    QMessageDialogOptions::d'.
    """
    #  reads the data member QMessageDialogOptionsPrivate *
    #      QMessageDialogOptions::d
    return self.uglySide.call('ritual_get_21QMessageDialogOptions1d')

  def clone(self) -> Optional[QMessageDialogOptions]:
    """
    Calls Qt's 'QSharedPointer<QMessageDialogOptions>
    QMessageDialogOptions::clone() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmessagedialogoptions.html#clone

    Returns
    -------

    Optional[QMessageDialogOptions]
      The cute object the QSharedPointer<QMessageDialogOptions> Qt gave back
      points at, which holds a copy of it, so the object lives as long as
      Python holds it; None when it points at none.
    """
    #  QSharedPointer<QMessageDialogOptions> QMessageDialogOptions::clone()
    #      const
    address = self.uglySide.call('ritual_ZNK21QMessageDialogOptions5cloneEv')
    return QMessageDialogOptions._cuteShared(
        address,
        'QtGui',
        'QMessageDialogOptions__qsp_QMessageDialogOptions')

  def windowTitle(self) -> str:
    """
    Calls Qt's 'QString QMessageDialogOptions::windowTitle() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmessagedialogoptions.html#windowTitle

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QMessageDialogOptions::windowTitle() const
    return self.uglySide.call(
        'ritual_ZNK21QMessageDialogOptions11windowTitleEv',
    )

  def standardIcon(self) -> StandardIcon:
    """
    Calls Qt's 'StandardIcon QMessageDialogOptions::standardIcon() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmessagedialogoptions.html#standardIcon

    Returns
    -------

    StandardIcon
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'StandardIcon(number)'
      gives.
    """
    #  StandardIcon QMessageDialogOptions::standardIcon() const
    return QMessageDialogOptions.StandardIcon(self.uglySide.call(
        'ritual_ZNK21QMessageDialogOptions12standardIconEv',
    ))

  def iconPixmap(self) -> QPixmap:
    """
    Calls Qt's 'QPixmap QMessageDialogOptions::iconPixmap() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmessagedialogoptions.html#iconPixmap

    Returns
    -------

    QPixmap
      A new cute QPixmap around the copy Qt gave back. Python owns it.
    """
    #  QPixmap QMessageDialogOptions::iconPixmap() const
    address = self.uglySide.call(
        'ritual_ZNK21QMessageDialogOptions10iconPixmapEv',
    )
    from . import QPixmap
    return QPixmap._cuteOwning(address)

  def text(self) -> str:
    """
    Calls Qt's 'QString QMessageDialogOptions::text() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmessagedialogoptions.html#text

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QMessageDialogOptions::text() const
    return self.uglySide.call('ritual_ZNK21QMessageDialogOptions4textEv')

  def informativeText(self) -> str:
    """
    Calls Qt's 'QString QMessageDialogOptions::informativeText() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmessagedialogoptions.html#informativeText

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QMessageDialogOptions::informativeText() const
    return self.uglySide.call(
        'ritual_ZNK21QMessageDialogOptions15informativeTextEv',
    )

  def detailedText(self) -> str:
    """
    Calls Qt's 'QString QMessageDialogOptions::detailedText() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmessagedialogoptions.html#detailedText

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QMessageDialogOptions::detailedText() const
    return self.uglySide.call(
        'ritual_ZNK21QMessageDialogOptions12detailedTextEv',
    )

  @overload(Option)
  def testOption(self, option: Option) -> bool:
    """
    Calls Qt's 'bool QMessageDialogOptions::testOption(Option option) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmessagedialogoptions.html#testOption

    Parameters
    ----------

    option : Option
      Passed on as its number.
    """
    #  bool QMessageDialogOptions::testOption(Option option) const
    return self.uglySide.call(
        'ritual_ZNK21QMessageDialogOptions10testOptionENS_6OptionE',
        option.value,
    )

  def options(self) -> Options:
    """
    Calls Qt's 'Options QMessageDialogOptions::options() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmessagedialogoptions.html#options

    Returns
    -------

    Options
      The value standing for the combination Qt gave back.
    """
    #  Options QMessageDialogOptions::options() const
    return QMessageDialogOptions.Options(self.uglySide.call(
        'ritual_ZNK21QMessageDialogOptions7optionsEv',
    ))

  def standardButtons(self) -> QPlatformDialogHelper.StandardButtons:
    """
    Calls Qt's 'QPlatformDialogHelper::StandardButtons
    QMessageDialogOptions::standardButtons() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmessagedialogoptions.html#standardButtons

    Returns
    -------

    QPlatformDialogHelper.StandardButtons
      The value standing for the combination Qt gave back.
    """
    #  QPlatformDialogHelper::StandardButtons
    #      QMessageDialogOptions::standardButtons() const
    return QPlatformDialogHelper.StandardButtons(self.uglySide.call(
        'ritual_ZNK21QMessageDialogOptions15standardButtonsEv',
    ))

  def checkBoxLabel(self) -> str:
    """
    Calls Qt's 'QString QMessageDialogOptions::checkBoxLabel() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmessagedialogoptions.html#checkBoxLabel

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QMessageDialogOptions::checkBoxLabel() const
    return self.uglySide.call(
        'ritual_ZNK21QMessageDialogOptions13checkBoxLabelEv',
    )

  def checkBoxState(self) -> Qt.CheckState:
    """
    Calls Qt's 'Qt::CheckState QMessageDialogOptions::checkBoxState() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmessagedialogoptions.html#checkBoxState

    Returns
    -------

    Qt.CheckState
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Qt.CheckState(number)'
      gives.
    """
    #  Qt::CheckState QMessageDialogOptions::checkBoxState() const
    return Qt.CheckState(self.uglySide.call(
        'ritual_ZNK21QMessageDialogOptions13checkBoxStateEv',
    ))

  def escapeButton(self) -> int:
    """
    Calls Qt's 'int QMessageDialogOptions::escapeButton() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmessagedialogoptions.html#escapeButton
    """
    #  int QMessageDialogOptions::escapeButton() const
    return self.uglySide.call(
        'ritual_ZNK21QMessageDialogOptions12escapeButtonEv',
    )

  def defaultButton(self) -> int:
    """
    Calls Qt's 'int QMessageDialogOptions::defaultButton() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmessagedialogoptions.html#defaultButton
    """
    #  int QMessageDialogOptions::defaultButton() const
    return self.uglySide.call(
        'ritual_ZNK21QMessageDialogOptions13defaultButtonEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str)
  def setWindowTitle(self, title: str) -> None:
    """
    Calls Qt's 'void QMessageDialogOptions::setWindowTitle(const QString
    &a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmessagedialogoptions.html#setWindowTitle

    Parameters
    ----------

    title : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QMessageDialogOptions::setWindowTitle(const QString &a0)
    self.uglySide.call(
        'ritual_ZN21QMessageDialogOptions14setWindowTitleERK7QString', title,
    )

  @overload(StandardIcon)
  def setStandardIcon(self, icon: StandardIcon) -> None:
    """
    Calls Qt's 'void QMessageDialogOptions::setStandardIcon(StandardIcon
    icon)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmessagedialogoptions.html#setStandardIcon

    Parameters
    ----------

    icon : StandardIcon
      Passed on as its number.
    """
    #  void QMessageDialogOptions::setStandardIcon(StandardIcon icon)
    self.uglySide.call(
        'ritual_ZN21QMessageDialogOptions15setStandardIconENS_12StandardIco'
        'nE',
        icon.value,
    )

  @overload(QPixmap)
  def setIconPixmap(self, pixmap: QPixmap) -> None:
    """
    Calls Qt's 'void QMessageDialogOptions::setIconPixmap(const QPixmap
    &pixmap)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmessagedialogoptions.html#setIconPixmap

    Parameters
    ----------

    pixmap : QPixmap
      Passed on as a value: Qt reads the C++ QPixmap, which stays Python's
      own.
    """
    #  void QMessageDialogOptions::setIconPixmap(const QPixmap &pixmap)
    self.uglySide.call(
        'ritual_ZN21QMessageDialogOptions13setIconPixmapERK7QPixmap',
        self._valueOf(pixmap),
    )

  @overload(str)
  def setText(self, text: str) -> None:
    """
    Calls Qt's 'void QMessageDialogOptions::setText(const QString &text)'.

    Qt's own words: https://doc.qt.io/qt-6/qmessagedialogoptions.html#setText

    Parameters
    ----------

    text : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QMessageDialogOptions::setText(const QString &text)
    self.uglySide.call(
        'ritual_ZN21QMessageDialogOptions7setTextERK7QString', text,
    )

  @overload(str)
  def setInformativeText(self, text: str) -> None:
    """
    Calls Qt's 'void QMessageDialogOptions::setInformativeText(const QString
    &text)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmessagedialogoptions.html#setInformativeText

    Parameters
    ----------

    text : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QMessageDialogOptions::setInformativeText(const QString &text)
    self.uglySide.call(
        'ritual_ZN21QMessageDialogOptions18setInformativeTextERK7QString',
        text,
    )

  @overload(str)
  def setDetailedText(self, text: str) -> None:
    """
    Calls Qt's 'void QMessageDialogOptions::setDetailedText(const QString
    &text)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmessagedialogoptions.html#setDetailedText

    Parameters
    ----------

    text : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QMessageDialogOptions::setDetailedText(const QString &text)
    self.uglySide.call(
        'ritual_ZN21QMessageDialogOptions15setDetailedTextERK7QString', text,
    )

  @overload(Option)
  @overload(Option, bool)
  def setOption(self, option: Option, on: bool = True) -> None:
    """
    Calls Qt's 'void QMessageDialogOptions::setOption(Option option, bool
    on)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmessagedialogoptions.html#setOption

    Parameters
    ----------

    option : Option
      Passed on as its number.

    on : bool
      Passed on as it is. May be left out, as in Qt: it is then True.
    """
    #  void QMessageDialogOptions::setOption(Option option, bool on)
    self.uglySide.call(
        'ritual_ZN21QMessageDialogOptions9setOptionENS_6OptionEb',
        option.value, on,
    )

  @overload(Options)
  def setOptions(self, options: Options) -> None:
    """
    Calls Qt's 'void QMessageDialogOptions::setOptions(Options options)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmessagedialogoptions.html#setOptions

    Parameters
    ----------

    options : Options
      Passed on as its number.
    """
    #  void QMessageDialogOptions::setOptions(Options options)
    self.uglySide.call(
        'ritual_ZN21QMessageDialogOptions10setOptionsE6QFlagsINS_6OptionEE',
        options.value,
    )

  @overload(QPlatformDialogHelper.StandardButtons)
  def setStandardButtons(
      self,
      buttons: QPlatformDialogHelper.StandardButtons,
  ) -> None:
    """
    Calls Qt's 'void
    QMessageDialogOptions::setStandardButtons(QPlatformDialogHelper::
    StandardButtons buttons)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmessagedialogoptions.html#setStandardButtons

    Parameters
    ----------

    buttons : QPlatformDialogHelper.StandardButtons
      Passed on as its number.
    """
    #  void QMessageDialogOptions::setStandardButtons(QPlatformDialogHelper::
    #      StandardButtons buttons)
    self.uglySide.call(
        'ritual_ZN21QMessageDialogOptions18setStandardButtonsE6QFlagsIN21QP'
        'latformDialogHelper14StandardButtonEE',
        buttons.value,
    )

  @overload(str, Qt.CheckState)
  def setCheckBox(self, label: str, state: Qt.CheckState) -> None:
    """
    Calls Qt's 'void QMessageDialogOptions::setCheckBox(const QString &label,
    Qt::CheckState state)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmessagedialogoptions.html#setCheckBox

    Parameters
    ----------

    label : str
      Passed on as it is: a QString is made of it for the call.

    state : Qt.CheckState
      Passed on as its number.
    """
    #  void QMessageDialogOptions::setCheckBox(const QString &label,
    #      Qt::CheckState state)
    self.uglySide.call(
        'ritual_ZN21QMessageDialogOptions11setCheckBoxERK7QStringN2Qt10Chec'
        'kStateE',
        label, state.value,
    )

  @overload(int)
  def setEscapeButton(self, id: int) -> None:
    """
    Calls Qt's 'void QMessageDialogOptions::setEscapeButton(int id)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmessagedialogoptions.html#setEscapeButton

    Parameters
    ----------

    id : int
      Passed on as it is.
    """
    #  void QMessageDialogOptions::setEscapeButton(int id)
    self.uglySide.call(
        'ritual_ZN21QMessageDialogOptions15setEscapeButtonEi', id,
    )

  @overload(int)
  def setDefaultButton(self, id: int) -> None:
    """
    Calls Qt's 'void QMessageDialogOptions::setDefaultButton(int id)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmessagedialogoptions.html#setDefaultButton

    Parameters
    ----------

    id : int
      Passed on as it is.
    """
    #  void QMessageDialogOptions::setDefaultButton(int id)
    self.uglySide.call(
        'ritual_ZN21QMessageDialogOptions16setDefaultButtonEi', id,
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

  @overload(int)
  @overload(NoneType)
  def __init__(self, dd: Optional[int]) -> None:
    """
    Notes what was given, for Qt's
    'QMessageDialogOptions::QMessageDialogOptions(
    QMessageDialogOptionsPrivate *dd)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmessagedialogoptions.html#QMessageDialogOptions

    Parameters
    ----------

    dd : Optional[int]
      The address of a 'QMessageDialogOptionsPrivate', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.
    """
    #  QMessageDialogOptions::QMessageDialogOptions(
    #      QMessageDialogOptionsPrivate *dd)
    self._noteCreation(QMessageDialogOptions, lambda: Rituals.callFrom(
        'QtGui',
        'ritual_ZN21QMessageDialogOptionsC1EP28QMessageDialogOptionsPrivate',
        dd,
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

  @overload(str, QPlatformDialogHelper.ButtonRole)
  @overload(str, QPlatformDialogHelper.ButtonRole, object)
  @overload(str, QPlatformDialogHelper.ButtonRole, object, int)
  def addButton(
      self,
      label: str,
      role: QPlatformDialogHelper.ButtonRole,
      buttonImpl: object = None,
      buttonId: int = 0,
  ) -> int:
    """
    Calls Qt's 'int QMessageDialogOptions::addButton(const QString &label,
    QPlatformDialogHelper::ButtonRole role, void *buttonImpl, int buttonId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmessagedialogoptions.html#addButton

    Parameters
    ----------

    label : str
      Passed on as it is: a QString is made of it for the call.

    role : QPlatformDialogHelper.ButtonRole
      Passed on as its number.

    buttonImpl : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address. May be left out, as in Qt: it is then None.

    buttonId : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  int QMessageDialogOptions::addButton(const QString &label,
    #      QPlatformDialogHelper::ButtonRole role, void *buttonImpl, int
    #      buttonId)
    buttonImpl = self._memoryOf(buttonImpl, None, True)
    return self.uglySide.call(
        'ritual_ZN21QMessageDialogOptions9addButtonERK7QStringN21QPlatformD'
        'ialogHelper10ButtonRoleEPvi',
        label, role.value, buttonImpl[0], buttonId,
    )

  @overload(int)
  def removeButton(self, id: int) -> None:
    """
    Calls Qt's 'void QMessageDialogOptions::removeButton(int id)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmessagedialogoptions.html#removeButton

    Parameters
    ----------

    id : int
      Passed on as it is.
    """
    #  void QMessageDialogOptions::removeButton(int id)
    self.uglySide.call(
        'ritual_ZN21QMessageDialogOptions12removeButtonEi', id,
    )

  def customButtons(self) -> QList[CustomButton]:
    """
    Calls Qt's 'const QList<CustomButton>
    &QMessageDialogOptions::customButtons()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmessagedialogoptions.html#customButtons

    Returns
    -------

    QList[CustomButton]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  const QList<CustomButton> &QMessageDialogOptions::customButtons()
    address = self.uglySide.call(
        'ritual_ZN21QMessageDialogOptions13customButtonsEv',
    )
    return QList[QMessageDialogOptions.CustomButton]._cuteOwning(address)

  @overload(int)
  def customButton(self, id: int) -> Optional[CustomButton]:
    """
    Calls Qt's 'const CustomButton *QMessageDialogOptions::customButton(int
    id)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmessagedialogoptions.html#customButton

    Parameters
    ----------

    id : int
      Passed on as it is.

    Returns
    -------

    Optional[CustomButton]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const CustomButton *QMessageDialogOptions::customButton(int id)
    address = self.uglySide.call(
        'ritual_ZN21QMessageDialogOptions12customButtonEi', id,
    )
    return QMessageDialogOptions.CustomButton._cuteAt(address)

  def clearCustomButtons(self) -> None:
    """
    Calls Qt's 'void QMessageDialogOptions::clearCustomButtons()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmessagedialogoptions.html#clearCustomButtons
    """
    #  void QMessageDialogOptions::clearCustomButtons()
    self.uglySide.call(
        'ritual_ZN21QMessageDialogOptions18clearCustomButtonsEv',
    )
