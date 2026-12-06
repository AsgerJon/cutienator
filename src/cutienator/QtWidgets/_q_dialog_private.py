"""
QDialogPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qdialog_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QDialogPrivate to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import Qt
from ..QtGui import QPlatformDialogHelper
from . import QDialog, QWidgetPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QVariant
  from ..QtGui import QWindow
  from . import QPushButton
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPushButton = WAIT['QPushButton']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QDialogPrivate(QWidgetPrivate):
  """
  The cute side of Qt's QDialogPrivate: a plain Python object standing in
  front of one C++ QDialogPrivate.

  It is built on the cute 'QWidgetPrivate', as Qt's QDialogPrivate is built
  on Qt's QWidgetPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QDialogPrivate that has a ritual and that Python can
  call so far, 17 names in all: 'q_func', 'setVisible',
  'transientParentWindow', 'setNativeDialogVisible', 'styleHint',
  'setDefault', 'setMainDefault', 'hideDefault', 'resetModalitySetByOpen',
  'platformHelper', 'canBeNativeDialog', 'close', 'recreate', 'dialogCode',
  'initHelper', 'helperPrepareShow', 'helperDone'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's QDialogPrivate
  that Python can read are attributes, 17 in all: 'mainDef', 'orientation',
  'extension', 'doShowExtension', 'size', 'min', 'max', 'resizer',
  'sizeGripEnabled', 'lastRMBPress', 'rescode', 'resetModalityTo',
  'wasModalitySet', 'eventLoop', 'nativeDialogInUse', 'm_platformHelper',
  'm_platformHelperCreated'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QDialog *QDialogPrivate::q_func() const': takes in Python
    what 'QDialog *QDialogPrivate::q_func()' takes.
  - Qt's 'QDialogPrivate::~QDialogPrivate()': the destructor: Python never
    removes a C++ QDialogPrivate.
  - Qt's 'writes the data member QPointer<QPushButton>
    QDialogPrivate::mainDef': a data member of a type Python has no way to
    hand over yet.
  - Qt's 'writes the data member QPointer<QEventLoop>
    QDialogPrivate::eventLoop': a data member of a type Python has no way to
    hand over yet.

  What to expect
  --------------

  - The C++ QDialogPrivate is created at the first use, not by
    'QDialogPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QDialogPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDialogPrivate'

  #  A C++ QDialogPrivate Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QDialogPrivate'

  #  The functions Qt calls itself that QDialogPrivate is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'canBeNativeDialog': (
          ('_ZNK14QDialogPrivate17canBeNativeDialogEv',
           ('bool', 'number', ''),
           ()),
      ),
      'dialogCode': (
          ('_ZNK14QDialogPrivate10dialogCodeEv',
           ('int', 'number', ''),
           ()),
      ),
      'initHelper': (
          ('_ZN14QDialogPrivate10initHelperEP21QPlatformDialogHelper',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QPlatformDialogHelper'),
           )),
      ),
      'helperPrepareShow': (
          ('_ZN14QDialogPrivate17helperPrepareShowEP21QPlatformDialogHelper',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QPlatformDialogHelper'),
           )),
      ),
      'helperDone': (
          ('_ZN14QDialogPrivate10helperDoneEN7QDialog10DialogCodeEP21QPlatf'
           'ormDialogHelper',
           ('nothing', 'nothing', ''),
           (
               ('int', 'enum', 'QtWidgets:QDialog.DialogCode'),
               ('address', 'address', 'QtGui:QPlatformDialogHelper'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QDialogPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  mainDef = Field()
  orientation = Field()
  extension = Field()
  doShowExtension = Field()
  size = Field()
  min = Field()
  max = Field()
  resizer = Field()
  sizeGripEnabled = Field()
  lastRMBPress = Field()
  rescode = Field()
  resetModalityTo = Field()
  wasModalitySet = Field()
  eventLoop = Field()
  nativeDialogInUse = Field()
  m_platformHelper = Field()
  m_platformHelperCreated = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @mainDef.GET
  def _getMainDef(self) -> Optional[QPushButton]:
    """
    Reads Qt's data member 'QPointer<QPushButton> QDialogPrivate::mainDef'.
    """
    #  reads the data member QPointer<QPushButton> QDialogPrivate::mainDef
    address = self.uglySide.call('ritual_get_14QDialogPrivate7mainDef')
    from . import QPushButton
    return QPushButton._cuteAt(address)

  @orientation.GET
  def _getOrientation(self) -> Qt.Orientation:
    """
    Reads Qt's data member 'Qt::Orientation QDialogPrivate::orientation'.
    """
    #  reads the data member Qt::Orientation QDialogPrivate::orientation
    return Qt.Orientation(self.uglySide.call(
        'ritual_get_14QDialogPrivate11orientation',
    ))

  @extension.GET
  def _getExtension(self) -> Optional[QWidget]:
    """
    Reads Qt's data member 'QWidget * QDialogPrivate::extension'.
    """
    #  reads the data member QWidget * QDialogPrivate::extension
    address = self.uglySide.call('ritual_get_14QDialogPrivate9extension')
    from . import QWidget
    return QWidget._cuteAt(address)

  @doShowExtension.GET
  def _getDoShowExtension(self) -> bool:
    """
    Reads Qt's data member 'bool QDialogPrivate::doShowExtension'.
    """
    #  reads the data member bool QDialogPrivate::doShowExtension
    return self.uglySide.call('ritual_get_14QDialogPrivate15doShowExtension')

  @size.GET
  def _getSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize QDialogPrivate::size' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QDialogPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QSize QDialogPrivate::size
    address = self.uglySide.call('ritual_get_14QDialogPrivate4size')
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @min.GET
  def _getMin(self) -> QSize:
    """
    Reads Qt's data member 'QSize QDialogPrivate::min' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QDialogPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QSize QDialogPrivate::min
    address = self.uglySide.call('ritual_get_14QDialogPrivate3min')
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @max.GET
  def _getMax(self) -> QSize:
    """
    Reads Qt's data member 'QSize QDialogPrivate::max' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QDialogPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QSize QDialogPrivate::max
    address = self.uglySide.call('ritual_get_14QDialogPrivate3max')
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @resizer.GET
  def _getResizer(self) -> Optional[QSizeGrip]:
    """
    Reads Qt's data member 'QSizeGrip * QDialogPrivate::resizer'.
    """
    #  reads the data member QSizeGrip * QDialogPrivate::resizer
    address = self.uglySide.call('ritual_get_14QDialogPrivate7resizer')
    from . import QSizeGrip
    return QSizeGrip._cuteAt(address)

  @sizeGripEnabled.GET
  def _getSizeGripEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool QDialogPrivate::sizeGripEnabled'.
    """
    #  reads the data member bool QDialogPrivate::sizeGripEnabled
    return self.uglySide.call('ritual_get_14QDialogPrivate15sizeGripEnabled')

  @lastRMBPress.GET
  def _getLastRMBPress(self) -> QPoint:
    """
    Reads Qt's data member 'QPoint QDialogPrivate::lastRMBPress' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QDialogPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QPoint QDialogPrivate::lastRMBPress
    address = self.uglySide.call('ritual_get_14QDialogPrivate12lastRMBPress')
    from ..QtCore import QPoint
    return QPoint._cuteInside(address, self)

  @rescode.GET
  def _getRescode(self) -> int:
    """
    Reads Qt's data member 'int QDialogPrivate::rescode'.
    """
    #  reads the data member int QDialogPrivate::rescode
    return self.uglySide.call('ritual_get_14QDialogPrivate7rescode')

  @resetModalityTo.GET
  def _getResetModalityTo(self) -> int:
    """
    Reads Qt's data member 'int QDialogPrivate::resetModalityTo'.
    """
    #  reads the data member int QDialogPrivate::resetModalityTo
    return self.uglySide.call('ritual_get_14QDialogPrivate15resetModalityTo')

  @wasModalitySet.GET
  def _getWasModalitySet(self) -> bool:
    """
    Reads Qt's data member 'bool QDialogPrivate::wasModalitySet'.
    """
    #  reads the data member bool QDialogPrivate::wasModalitySet
    return self.uglySide.call('ritual_get_14QDialogPrivate14wasModalitySet')

  @eventLoop.GET
  def _getEventLoop(self) -> Optional[QEventLoop]:
    """
    Reads Qt's data member 'QPointer<QEventLoop> QDialogPrivate::eventLoop'.
    """
    #  reads the data member QPointer<QEventLoop> QDialogPrivate::eventLoop
    address = self.uglySide.call('ritual_get_14QDialogPrivate9eventLoop')
    from ..QtCore import QEventLoop
    return QEventLoop._cuteAt(address)

  @nativeDialogInUse.GET
  def _getNativeDialogInUse(self) -> bool:
    """
    Reads Qt's data member 'bool QDialogPrivate::nativeDialogInUse'.
    """
    #  reads the data member bool QDialogPrivate::nativeDialogInUse
    return self.uglySide.call(
        'ritual_get_14QDialogPrivate17nativeDialogInUse',
    )

  @m_platformHelper.GET
  def _getM_platformHelper(self) -> Optional[QPlatformDialogHelper]:
    """
    Reads Qt's data member 'QPlatformDialogHelper *
    QDialogPrivate::m_platformHelper'.
    """
    #  reads the data member QPlatformDialogHelper *
    #      QDialogPrivate::m_platformHelper
    address = self.uglySide.call(
        'ritual_get_14QDialogPrivate16m_platformHelper',
    )
    return QPlatformDialogHelper._cuteAt(address)

  @m_platformHelperCreated.GET
  def _getM_platformHelperCreated(self) -> bool:
    """
    Reads Qt's data member 'bool QDialogPrivate::m_platformHelperCreated'.
    """
    #  reads the data member bool QDialogPrivate::m_platformHelperCreated
    return self.uglySide.call(
        'ritual_get_14QDialogPrivate23m_platformHelperCreated',
    )

  def transientParentWindow(self) -> Optional[QWindow]:
    """
    Calls Qt's 'QWindow *QDialogPrivate::transientParentWindow() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdialogprivate.html#transientParentWindow

    Returns
    -------

    Optional[QWindow]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWindow *QDialogPrivate::transientParentWindow() const
    address = self.uglySide.call(
        'ritual_ZNK14QDialogPrivate21transientParentWindowEv',
    )
    from ..QtGui import QWindow
    return QWindow._cuteAt(address)

  @overload(QPlatformDialogHelper.StyleHint)
  def styleHint(self, hint: QPlatformDialogHelper.StyleHint) -> QVariant:
    """
    Calls Qt's 'QVariant
    QDialogPrivate::styleHint(QPlatformDialogHelper::StyleHint hint) const'.

    Qt's own words: https://doc.qt.io/qt-6/qdialogprivate.html#styleHint

    Parameters
    ----------

    hint : QPlatformDialogHelper.StyleHint
      Passed on as its number.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QDialogPrivate::styleHint(QPlatformDialogHelper::StyleHint
    #      hint) const
    address = self.uglySide.call(
        'ritual_ZNK14QDialogPrivate9styleHintEN21QPlatformDialogHelper9Styl'
        'eHintE',
        hint.value,
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  def platformHelper(self) -> Optional[QPlatformDialogHelper]:
    """
    Calls Qt's 'QPlatformDialogHelper *QDialogPrivate::platformHelper()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qdialogprivate.html#platformHelper

    Returns
    -------

    Optional[QPlatformDialogHelper]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPlatformDialogHelper *QDialogPrivate::platformHelper() const
    address = self.uglySide.call(
        'ritual_ZNK14QDialogPrivate14platformHelperEv',
    )
    return QPlatformDialogHelper._cuteAt(address)

  def canBeNativeDialog(self) -> bool:
    """
    Calls Qt's 'bool QDialogPrivate::canBeNativeDialog() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdialogprivate.html#canBeNativeDialog
    """
    #  bool QDialogPrivate::canBeNativeDialog() const
    ritual = 'ritual_ZNK14QDialogPrivate17canBeNativeDialogEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK14QDialogPrivate17canBeNativeDialogEv'
    return self.uglySide.call(ritual)

  def dialogCode(self) -> int:
    """
    Calls Qt's 'int QDialogPrivate::dialogCode() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdialogprivate.html#dialogCode
    """
    #  int QDialogPrivate::dialogCode() const
    ritual = 'ritual_ZNK14QDialogPrivate10dialogCodeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK14QDialogPrivate10dialogCodeEv'
    return self.uglySide.call(ritual)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @orientation.SET
  def _setOrientation(self, value: Qt.Orientation) -> None:
    """
    Writes Qt's data member 'Qt::Orientation QDialogPrivate::orientation'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.Orientation):
      raise TypeException('orientation', value, Qt.Orientation)
    #  writes the data member Qt::Orientation QDialogPrivate::orientation
    self.uglySide.call(
        'ritual_set_14QDialogPrivate11orientation', value.value,
    )

  @extension.SET
  def _setExtension(self, value: QWidget) -> None:
    """
    Writes Qt's data member 'QWidget * QDialogPrivate::extension'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QWidget
    if not isinstance(value, (QWidget, NoneType)):
      raise TypeException('extension', value, QWidget, NoneType)
    #  writes the data member QWidget * QDialogPrivate::extension
    self.uglySide.call(
        'ritual_set_14QDialogPrivate9extension', self._addressOf(value),
    )

  @doShowExtension.SET
  def _setDoShowExtension(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QDialogPrivate::doShowExtension'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('doShowExtension', value, bool)
    #  writes the data member bool QDialogPrivate::doShowExtension
    self.uglySide.call('ritual_set_14QDialogPrivate15doShowExtension', value)

  @size.SET
  def _setSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QDialogPrivate::size'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('size', value, QSize)
    #  writes the data member QSize QDialogPrivate::size
    self.uglySide.call(
        'ritual_set_14QDialogPrivate4size', self._valueOf(value),
    )

  @min.SET
  def _setMin(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QDialogPrivate::min'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('min', value, QSize)
    #  writes the data member QSize QDialogPrivate::min
    self.uglySide.call(
        'ritual_set_14QDialogPrivate3min', self._valueOf(value),
    )

  @max.SET
  def _setMax(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QDialogPrivate::max'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('max', value, QSize)
    #  writes the data member QSize QDialogPrivate::max
    self.uglySide.call(
        'ritual_set_14QDialogPrivate3max', self._valueOf(value),
    )

  @resizer.SET
  def _setResizer(self, value: QSizeGrip) -> None:
    """
    Writes Qt's data member 'QSizeGrip * QDialogPrivate::resizer'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QSizeGrip
    if not isinstance(value, (QSizeGrip, NoneType)):
      raise TypeException('resizer', value, QSizeGrip, NoneType)
    #  writes the data member QSizeGrip * QDialogPrivate::resizer
    self.uglySide.call(
        'ritual_set_14QDialogPrivate7resizer', self._addressOf(value),
    )

  @sizeGripEnabled.SET
  def _setSizeGripEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QDialogPrivate::sizeGripEnabled'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('sizeGripEnabled', value, bool)
    #  writes the data member bool QDialogPrivate::sizeGripEnabled
    self.uglySide.call('ritual_set_14QDialogPrivate15sizeGripEnabled', value)

  @lastRMBPress.SET
  def _setLastRMBPress(self, value: QPoint) -> None:
    """
    Writes Qt's data member 'QPoint QDialogPrivate::lastRMBPress'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPoint
    if not isinstance(value, QPoint):
      raise TypeException('lastRMBPress', value, QPoint)
    #  writes the data member QPoint QDialogPrivate::lastRMBPress
    self.uglySide.call(
        'ritual_set_14QDialogPrivate12lastRMBPress', self._valueOf(value),
    )

  @rescode.SET
  def _setRescode(self, value: int) -> None:
    """
    Writes Qt's data member 'int QDialogPrivate::rescode'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('rescode', value, int)
    #  writes the data member int QDialogPrivate::rescode
    self.uglySide.call('ritual_set_14QDialogPrivate7rescode', value)

  @resetModalityTo.SET
  def _setResetModalityTo(self, value: int) -> None:
    """
    Writes Qt's data member 'int QDialogPrivate::resetModalityTo'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('resetModalityTo', value, int)
    #  writes the data member int QDialogPrivate::resetModalityTo
    self.uglySide.call('ritual_set_14QDialogPrivate15resetModalityTo', value)

  @wasModalitySet.SET
  def _setWasModalitySet(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QDialogPrivate::wasModalitySet'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('wasModalitySet', value, bool)
    #  writes the data member bool QDialogPrivate::wasModalitySet
    self.uglySide.call('ritual_set_14QDialogPrivate14wasModalitySet', value)

  @nativeDialogInUse.SET
  def _setNativeDialogInUse(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QDialogPrivate::nativeDialogInUse'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('nativeDialogInUse', value, bool)
    #  writes the data member bool QDialogPrivate::nativeDialogInUse
    self.uglySide.call(
        'ritual_set_14QDialogPrivate17nativeDialogInUse', value,
    )

  @m_platformHelper.SET
  def _setM_platformHelper(self, value: QPlatformDialogHelper) -> None:
    """
    Writes Qt's data member 'QPlatformDialogHelper *
    QDialogPrivate::m_platformHelper'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QPlatformDialogHelper, NoneType)):
      raise TypeException(
          'm_platformHelper', value, QPlatformDialogHelper, NoneType)
    #  writes the data member QPlatformDialogHelper *
    #      QDialogPrivate::m_platformHelper
    self.uglySide.call(
        'ritual_set_14QDialogPrivate16m_platformHelper',
        self._addressOf(value),
    )

  @m_platformHelperCreated.SET
  def _setM_platformHelperCreated(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QDialogPrivate::m_platformHelperCreated'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_platformHelperCreated', value, bool)
    #  writes the data member bool QDialogPrivate::m_platformHelperCreated
    self.uglySide.call(
        'ritual_set_14QDialogPrivate23m_platformHelperCreated', value,
    )

  @overload(bool)
  def setVisible(self, visible: bool) -> None:
    """
    Calls Qt's 'void QDialogPrivate::setVisible(bool visible)'.

    Qt's own words: https://doc.qt.io/qt-6/qdialogprivate.html#setVisible

    Parameters
    ----------

    visible : bool
      Passed on as it is.
    """
    #  void QDialogPrivate::setVisible(bool visible)
    ritual = 'ritual_ZN14QDialogPrivate10setVisibleEb'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN14QDialogPrivate10setVisibleEb'
    self.uglySide.call(ritual, visible)

  @overload(bool)
  def setNativeDialogVisible(self, visible: bool) -> bool:
    """
    Calls Qt's 'bool QDialogPrivate::setNativeDialogVisible(bool visible)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdialogprivate.html#setNativeDialogVisible

    Parameters
    ----------

    visible : bool
      Passed on as it is.
    """
    #  bool QDialogPrivate::setNativeDialogVisible(bool visible)
    return self.uglySide.call(
        'ritual_ZN14QDialogPrivate22setNativeDialogVisibleEb', visible,
    )

  @overload(QPushButton)
  @overload(NoneType)
  def setDefault(self, pushButton: Optional[QPushButton]) -> None:
    """
    Calls Qt's 'void QDialogPrivate::setDefault(QPushButton *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qdialogprivate.html#setDefault

    Parameters
    ----------

    pushButton : Optional[QPushButton]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QDialogPrivate::setDefault(QPushButton *a0)
    self.uglySide.call(
        'ritual_ZN14QDialogPrivate10setDefaultEP11QPushButton',
        self._addressOf(pushButton),
    )

  @overload(QPushButton)
  @overload(NoneType)
  def setMainDefault(self, pushButton: Optional[QPushButton]) -> None:
    """
    Calls Qt's 'void QDialogPrivate::setMainDefault(QPushButton *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qdialogprivate.html#setMainDefault

    Parameters
    ----------

    pushButton : Optional[QPushButton]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QDialogPrivate::setMainDefault(QPushButton *a0)
    self.uglySide.call(
        'ritual_ZN14QDialogPrivate14setMainDefaultEP11QPushButton',
        self._addressOf(pushButton),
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
    Notes what was given, for Qt's 'QDialogPrivate::QDialogPrivate()', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qdialogprivate.html#QDialogPrivate
    """
    #  QDialogPrivate::QDialogPrivate()
    self._noteCreation(QDialogPrivate, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN14QDialogPrivateC1Ev',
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

  def q_func(self) -> Optional[QDialog]:
    """
    Calls Qt's 'QDialog *QDialogPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qdialogprivate.html#q_func

    Returns
    -------

    Optional[QDialog]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QDialog *QDialogPrivate::q_func()
    address = self.uglySide.call('ritual_ZN14QDialogPrivate6q_funcEv')
    return QDialog._cuteAt(address)

  def hideDefault(self) -> None:
    """
    Calls Qt's 'void QDialogPrivate::hideDefault()'.

    Qt's own words: https://doc.qt.io/qt-6/qdialogprivate.html#hideDefault
    """
    #  void QDialogPrivate::hideDefault()
    self.uglySide.call('ritual_ZN14QDialogPrivate11hideDefaultEv')

  def resetModalitySetByOpen(self) -> None:
    """
    Calls Qt's 'void QDialogPrivate::resetModalitySetByOpen()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdialogprivate.html#resetModalitySetByOpen
    """
    #  void QDialogPrivate::resetModalitySetByOpen()
    self.uglySide.call('ritual_ZN14QDialogPrivate22resetModalitySetByOpenEv')

  @overload(int)
  def close(self, resultCode: int) -> None:
    """
    Calls Qt's 'void QDialogPrivate::close(int resultCode)'.

    Qt's own words: https://doc.qt.io/qt-6/qdialogprivate.html#close

    Parameters
    ----------

    resultCode : int
      Passed on as it is.
    """
    #  void QDialogPrivate::close(int resultCode)
    self.uglySide.call('ritual_ZN14QDialogPrivate5closeEi', resultCode)

  def recreate(self) -> None:
    """
    Calls Qt's 'void QDialogPrivate::recreate()'.

    Qt's own words: https://doc.qt.io/qt-6/qdialogprivate.html#recreate
    """
    #  void QDialogPrivate::recreate()
    ritual = 'ritual_ZN14QDialogPrivate8recreateEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN14QDialogPrivate8recreateEv'
    self.uglySide.call(ritual)

  @overload(QPlatformDialogHelper)
  @overload(NoneType)
  def initHelper(self, a0: Optional[QPlatformDialogHelper]) -> None:
    """
    Calls Qt's 'void QDialogPrivate::initHelper(QPlatformDialogHelper *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qdialogprivate.html#initHelper

    Parameters
    ----------

    a0 : Optional[QPlatformDialogHelper]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QDialogPrivate::initHelper(QPlatformDialogHelper *a0)
    ritual = 'ritual_ZN14QDialogPrivate10initHelperEP21QPlatformDialogHelper'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN14QDialogPrivate10initHelperEP21QPlatformDialogHelp'
          'er')
    self.uglySide.call(ritual, self._addressOf(a0))

  @overload(QPlatformDialogHelper)
  @overload(NoneType)
  def helperPrepareShow(
      self,
      helper: Optional[QPlatformDialogHelper],
  ) -> None:
    """
    Calls Qt's 'void QDialogPrivate::helperPrepareShow(QPlatformDialogHelper
    *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdialogprivate.html#helperPrepareShow

    Parameters
    ----------

    helper : Optional[QPlatformDialogHelper]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QDialogPrivate::helperPrepareShow(QPlatformDialogHelper *a0)
    ritual = (
        'ritual_ZN14QDialogPrivate17helperPrepareShowEP21QPlatformDialogHel'
        'per')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN14QDialogPrivate17helperPrepareShowEP21QPlatformDia'
          'logHelper')
    self.uglySide.call(ritual, self._addressOf(helper))

  @overload(QDialog.DialogCode, QPlatformDialogHelper)
  @overload(QDialog.DialogCode, NoneType)
  def helperDone(
      self,
      code: QDialog.DialogCode,
      a1: Optional[QPlatformDialogHelper],
  ) -> None:
    """
    Calls Qt's 'void QDialogPrivate::helperDone(QDialog::DialogCode a0,
    QPlatformDialogHelper *a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qdialogprivate.html#helperDone

    Parameters
    ----------

    code : QDialog.DialogCode
      Passed on as its number.

    a1 : Optional[QPlatformDialogHelper]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QDialogPrivate::helperDone(QDialog::DialogCode a0,
    #      QPlatformDialogHelper *a1)
    ritual = (
        'ritual_ZN14QDialogPrivate10helperDoneEN7QDialog10DialogCodeEP21QPl'
        'atformDialogHelper')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN14QDialogPrivate10helperDoneEN7QDialog10DialogCodeE'
          'P21QPlatformDialogHelper')
    self.uglySide.call(ritual, code.value, self._addressOf(a1))
