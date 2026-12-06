"""
QQuickFontDialogImplAttachedPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickDialogs2QuickImpl/6.12.0/QtQuickDialogs2QuickImpl/private/qquickfontdialogimpl_p_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickFontDialogImplAttachedPrivate to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QObjectPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtGui import QFont
  from . import QQuickFontDialogImplAttached
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QFont = WAIT['QFont']


class QQuickFontDialogImplAttachedPrivate(QObjectPrivate):
  """
  The cute side of Qt's QQuickFontDialogImplAttachedPrivate: a plain Python
  object standing in front of one C++ QQuickFontDialogImplAttachedPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's
  QQuickFontDialogImplAttachedPrivate is built on Qt's QObjectPrivate, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickFontDialogImplAttachedPrivate that has a
  ritual and that Python can call so far, 2 names in all:
  'currentFontChanged', 'q_func'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QQuickFontDialogImplAttachedPrivate
  that Python can read are attributes, 11 in all: 'buttonBox',
  'familyListView', 'styleListView', 'sizeListView', 'sampleEdit',
  'writingSystemComboBox', 'underlineCheckBox', 'strikeoutCheckBox',
  'familyEdit', 'styleEdit', 'sizeEdit'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuickFontDialogImplAttached
    *QQuickFontDialogImplAttachedPrivate::q_func() const': takes in Python
    what 'QQuickFontDialogImplAttached
    *QQuickFontDialogImplAttachedPrivate::q_func()' takes.
  - Qt's 'writes the data member QPointer<QQuickDialogButtonBox>
    QQuickFontDialogImplAttachedPrivate::buttonBox': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member QPointer<QQuickListView>
    QQuickFontDialogImplAttachedPrivate::familyListView': a data member of a
    type Python has no way to hand over yet.
  - Qt's 'writes the data member QPointer<QQuickListView>
    QQuickFontDialogImplAttachedPrivate::styleListView': a data member of a
    type Python has no way to hand over yet.
  - Qt's 'writes the data member QPointer<QQuickListView>
    QQuickFontDialogImplAttachedPrivate::sizeListView': a data member of a
    type Python has no way to hand over yet.
  - Qt's 'writes the data member QPointer<QQuickTextEdit>
    QQuickFontDialogImplAttachedPrivate::sampleEdit': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member QPointer<QQuickComboBox>
    QQuickFontDialogImplAttachedPrivate::writingSystemComboBox': a data
    member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member QPointer<QQuickCheckBox>
    QQuickFontDialogImplAttachedPrivate::underlineCheckBox': a data member of
    a type Python has no way to hand over yet.
  - Qt's 'writes the data member QPointer<QQuickCheckBox>
    QQuickFontDialogImplAttachedPrivate::strikeoutCheckBox': a data member of
    a type Python has no way to hand over yet.
  - Qt's 'writes the data member QPointer<QQuickTextField>
    QQuickFontDialogImplAttachedPrivate::familyEdit': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member QPointer<QQuickTextField>
    QQuickFontDialogImplAttachedPrivate::styleEdit': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member QPointer<QQuickTextField>
    QQuickFontDialogImplAttachedPrivate::sizeEdit': a data member of a type
    Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QQuickFontDialogImplAttachedPrivate is created at the first use,
    not by 'QQuickFontDialogImplAttachedPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickFontDialogImplAttachedPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickFontDialogImplAttachedPrivate'

  #  A C++ QQuickFontDialogImplAttachedPrivate Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickFontDialogImplAttachedPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickFontDialogImplAttachedPrivate, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  buttonBox = Field()
  familyListView = Field()
  styleListView = Field()
  sizeListView = Field()
  sampleEdit = Field()
  writingSystemComboBox = Field()
  underlineCheckBox = Field()
  strikeoutCheckBox = Field()
  familyEdit = Field()
  styleEdit = Field()
  sizeEdit = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @buttonBox.GET
  def _getButtonBox(self) -> Optional[QQuickDialogButtonBox]:
    """
    Reads Qt's data member 'QPointer<QQuickDialogButtonBox>
    QQuickFontDialogImplAttachedPrivate::buttonBox'.
    """
    #  reads the data member QPointer<QQuickDialogButtonBox>
    #      QQuickFontDialogImplAttachedPrivate::buttonBox
    address = self.uglySide.call(
        'ritual_get_35QQuickFontDialogImplAttachedPrivate9buttonBox',
    )
    from ..QtQuickTemplates2 import QQuickDialogButtonBox
    return QQuickDialogButtonBox._cuteAt(address)

  @familyListView.GET
  def _getFamilyListView(self) -> Optional[QQuickListView]:
    """
    Reads Qt's data member 'QPointer<QQuickListView>
    QQuickFontDialogImplAttachedPrivate::familyListView'.
    """
    #  reads the data member QPointer<QQuickListView>
    #      QQuickFontDialogImplAttachedPrivate::familyListView
    address = self.uglySide.call(
        'ritual_get_35QQuickFontDialogImplAttachedPrivate14familyListView',
    )
    from ..QtQuick import QQuickListView
    return QQuickListView._cuteAt(address)

  @styleListView.GET
  def _getStyleListView(self) -> Optional[QQuickListView]:
    """
    Reads Qt's data member 'QPointer<QQuickListView>
    QQuickFontDialogImplAttachedPrivate::styleListView'.
    """
    #  reads the data member QPointer<QQuickListView>
    #      QQuickFontDialogImplAttachedPrivate::styleListView
    address = self.uglySide.call(
        'ritual_get_35QQuickFontDialogImplAttachedPrivate13styleListView',
    )
    from ..QtQuick import QQuickListView
    return QQuickListView._cuteAt(address)

  @sizeListView.GET
  def _getSizeListView(self) -> Optional[QQuickListView]:
    """
    Reads Qt's data member 'QPointer<QQuickListView>
    QQuickFontDialogImplAttachedPrivate::sizeListView'.
    """
    #  reads the data member QPointer<QQuickListView>
    #      QQuickFontDialogImplAttachedPrivate::sizeListView
    address = self.uglySide.call(
        'ritual_get_35QQuickFontDialogImplAttachedPrivate12sizeListView',
    )
    from ..QtQuick import QQuickListView
    return QQuickListView._cuteAt(address)

  @sampleEdit.GET
  def _getSampleEdit(self) -> Optional[QQuickTextEdit]:
    """
    Reads Qt's data member 'QPointer<QQuickTextEdit>
    QQuickFontDialogImplAttachedPrivate::sampleEdit'.
    """
    #  reads the data member QPointer<QQuickTextEdit>
    #      QQuickFontDialogImplAttachedPrivate::sampleEdit
    address = self.uglySide.call(
        'ritual_get_35QQuickFontDialogImplAttachedPrivate10sampleEdit',
    )
    from ..QtQuick import QQuickTextEdit
    return QQuickTextEdit._cuteAt(address)

  @writingSystemComboBox.GET
  def _getWritingSystemComboBox(self) -> Optional[QQuickComboBox]:
    """
    Reads Qt's data member 'QPointer<QQuickComboBox>
    QQuickFontDialogImplAttachedPrivate::writingSystemComboBox'.
    """
    #  reads the data member QPointer<QQuickComboBox>
    #      QQuickFontDialogImplAttachedPrivate::writingSystemComboBox
    address = self.uglySide.call(
        'ritual_get_35QQuickFontDialogImplAttachedPrivate21writingSystemCom'
        'boBox',
    )
    from ..QtQuickTemplates2 import QQuickComboBox
    return QQuickComboBox._cuteAt(address)

  @underlineCheckBox.GET
  def _getUnderlineCheckBox(self) -> Optional[QQuickCheckBox]:
    """
    Reads Qt's data member 'QPointer<QQuickCheckBox>
    QQuickFontDialogImplAttachedPrivate::underlineCheckBox'.
    """
    #  reads the data member QPointer<QQuickCheckBox>
    #      QQuickFontDialogImplAttachedPrivate::underlineCheckBox
    address = self.uglySide.call(
        'ritual_get_35QQuickFontDialogImplAttachedPrivate17underlineCheckBo'
        'x',
    )
    from ..QtQuickTemplates2 import QQuickCheckBox
    return QQuickCheckBox._cuteAt(address)

  @strikeoutCheckBox.GET
  def _getStrikeoutCheckBox(self) -> Optional[QQuickCheckBox]:
    """
    Reads Qt's data member 'QPointer<QQuickCheckBox>
    QQuickFontDialogImplAttachedPrivate::strikeoutCheckBox'.
    """
    #  reads the data member QPointer<QQuickCheckBox>
    #      QQuickFontDialogImplAttachedPrivate::strikeoutCheckBox
    address = self.uglySide.call(
        'ritual_get_35QQuickFontDialogImplAttachedPrivate17strikeoutCheckBo'
        'x',
    )
    from ..QtQuickTemplates2 import QQuickCheckBox
    return QQuickCheckBox._cuteAt(address)

  @familyEdit.GET
  def _getFamilyEdit(self) -> Optional[QQuickTextField]:
    """
    Reads Qt's data member 'QPointer<QQuickTextField>
    QQuickFontDialogImplAttachedPrivate::familyEdit'.
    """
    #  reads the data member QPointer<QQuickTextField>
    #      QQuickFontDialogImplAttachedPrivate::familyEdit
    address = self.uglySide.call(
        'ritual_get_35QQuickFontDialogImplAttachedPrivate10familyEdit',
    )
    from ..QtQuickTemplates2 import QQuickTextField
    return QQuickTextField._cuteAt(address)

  @styleEdit.GET
  def _getStyleEdit(self) -> Optional[QQuickTextField]:
    """
    Reads Qt's data member 'QPointer<QQuickTextField>
    QQuickFontDialogImplAttachedPrivate::styleEdit'.
    """
    #  reads the data member QPointer<QQuickTextField>
    #      QQuickFontDialogImplAttachedPrivate::styleEdit
    address = self.uglySide.call(
        'ritual_get_35QQuickFontDialogImplAttachedPrivate9styleEdit',
    )
    from ..QtQuickTemplates2 import QQuickTextField
    return QQuickTextField._cuteAt(address)

  @sizeEdit.GET
  def _getSizeEdit(self) -> Optional[QQuickTextField]:
    """
    Reads Qt's data member 'QPointer<QQuickTextField>
    QQuickFontDialogImplAttachedPrivate::sizeEdit'.
    """
    #  reads the data member QPointer<QQuickTextField>
    #      QQuickFontDialogImplAttachedPrivate::sizeEdit
    address = self.uglySide.call(
        'ritual_get_35QQuickFontDialogImplAttachedPrivate8sizeEdit',
    )
    from ..QtQuickTemplates2 import QQuickTextField
    return QQuickTextField._cuteAt(address)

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

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QQuickFontDialogImplAttachedPrivate::
    QQuickFontDialogImplAttachedPrivate()', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickfontdialogimplattachedprivate.html
    """
    #  QQuickFontDialogImplAttachedPrivate::
    #      QQuickFontDialogImplAttachedPrivate()
    self._noteCreation(
        QQuickFontDialogImplAttachedPrivate, lambda: Rituals.callFrom(
            'QtQuickDialogs2QuickImpl',
            'ritual_ZN35QQuickFontDialogImplAttachedPrivateC1Ev',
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

  @overload(QFont)
  def currentFontChanged(self, font: QFont) -> None:
    """
    Calls Qt's 'void
    QQuickFontDialogImplAttachedPrivate::currentFontChanged(const QFont
    &font)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickfontdialogimplattachedprivate.html

    Parameters
    ----------

    font : QFont
      Passed on as a value: Qt reads the C++ QFont, which stays Python's own.
    """
    #  void QQuickFontDialogImplAttachedPrivate::currentFontChanged(const
    #      QFont &font)
    self.uglySide.call(
        'ritual_ZN35QQuickFontDialogImplAttachedPrivate18currentFontChanged'
        'ERK5QFont',
        self._valueOf(font),
    )

  def q_func(self) -> Optional[QQuickFontDialogImplAttached]:
    """
    Calls Qt's 'QQuickFontDialogImplAttached
    *QQuickFontDialogImplAttachedPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickfontdialogimplattachedprivate.html#q_func

    Returns
    -------

    Optional[QQuickFontDialogImplAttached]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickFontDialogImplAttached
    #      *QQuickFontDialogImplAttachedPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN35QQuickFontDialogImplAttachedPrivate6q_funcEv',
    )
    from . import QQuickFontDialogImplAttached
    return QQuickFontDialogImplAttached._cuteAt(address)
