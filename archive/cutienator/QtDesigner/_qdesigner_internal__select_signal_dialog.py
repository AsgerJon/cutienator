"""
qdesigner_internal::SelectSignalDialog binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/selectsignaldialog_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means qdesigner_internal::SelectSignalDialog to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QObject, QStringList
from ..QtWidgets import QDialog

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject, QModelIndex
  from . import QDesignerFormEditorInterface
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDesignerFormEditorInterface = WAIT['QDesignerFormEditorInterface']
  QModelIndex = WAIT['QModelIndex']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class SelectSignalDialog(QDialog):
  """
  The cute side of Qt's qdesigner_internal::SelectSignalDialog: a plain
  Python object standing in front of one C++
  qdesigner_internal::SelectSignalDialog.

  It is built on the cute 'QDialog', as Qt's
  qdesigner_internal::SelectSignalDialog is built on Qt's QDialog, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's qdesigner_internal::SelectSignalDialog that has a
  ritual and that Python can call so far, 5 names in all: 'metaObject',
  'currentChanged', 'activated', 'methodFromIndex', 'populateModel'. None can
  be made from Python: one comes out of a function of another class that
  gives one back. The data members of Qt's
  qdesigner_internal::SelectSignalDialog that Python can read are attributes,
  3 in all: 'm_ui', 'm_okButton', 'm_model'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *qdesigner_internal::SelectSignalDialog::qt_metacast(const
    char *a0)': one of Qt's own inner workings.
  - Qt's 'int
    qdesigner_internal::SelectSignalDialog::qt_metacall(QMetaObject::Call a0,
    int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'qdesigner_internal::SelectSignalDialog::~SelectSignalDialog()': the
    destructor: Python never removes a C++
    qdesigner_internal::SelectSignalDialog.
  - Qt's 'writes the data member ::Ui::SelectSignalDialog *
    qdesigner_internal::SelectSignalDialog::m_ui': a data member of a type
    Python has no way to hand over yet.

  What has no ritual
  ------------------

  6 of the 14 functions Qt declares: 3 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 2 not a gap;
  1 leans on 'qdesigner_internal.

  What to expect
  --------------

  - The C++ qdesigner_internal::SelectSignalDialog is created at the first
    use, not by 'qdesigner_internal::SelectSignalDialog(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ qdesigner_internal::SelectSignalDialog.
  - Qt tells when it has removed the C++
    qdesigner_internal::SelectSignalDialog. Every call on the cute object,
    and every use of it as an argument, then raises 'RuntimeError', and
    nothing reaches C++.
  - Each name of Qt's qdesigner_internal::SelectSignalDialog that has no cute
    function yet, '__init__', 'populate', 'selectedMethod', holds a function
    that raises 'NotImplementedError', and its docstring says why.
  """

  #  The classes Qt writes inside qdesigner_internal::SelectSignalDialog,
  #  each a class in here as in C++.

  class Method(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's qdesigner_internal::SelectSignalDialog::Method: a
    plain Python object standing in front of one C++
    qdesigner_internal::SelectSignalDialog::Method.

    C++ hands a qdesigner_internal::SelectSignalDialog::Method around as a
    copy, so every C++ qdesigner_internal::SelectSignalDialog::Method behind
    a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's qdesigner_internal::SelectSignalDialog::Method
    that has a ritual and that Python can call so far, 1 name in all:
    'isValid'. It can be made from Python, in 3 ways; see '__init__'. The
    data members of Qt's qdesigner_internal::SelectSignalDialog::Method that
    Python can read are attributes, 3 in all: 'className', 'signature',
    'parameterNames'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'qdesigner_internal::SelectSignalDialog::Method::~Method()': the
      destructor: Python removes its C++
      qdesigner_internal::SelectSignalDialog::Method by it, and has no other
      use for it.

    What to expect
    --------------

    - The C++ qdesigner_internal::SelectSignalDialog::Method is created at
      the first use, not by
      'qdesigner_internal::SelectSignalDialog::Method(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a qdesigner_internal::SelectSignalDialog::Method back
      gives a copy the ritual made for Python, in a new cute
      qdesigner_internal::SelectSignalDialog::Method.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'qdesigner_internal::SelectSignalDialog::Method'

    #  Qt's '~qdesigner_internal::SelectSignalDialog::Method()'. Naming it
    #  makes this a value class: Python owns every C++
    #  qdesigner_internal::SelectSignalDialog::Method behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN18qdesigner_internal18SelectSignalDialog6MethodD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  qdesigner_internal::SelectSignalDialog::Method, each read and written
    #  by rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    className = Field()
    signature = Field()
    parameterNames = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @className.GET
    def _getClassName(self) -> str:
      """
      Reads Qt's data member 'QString
      qdesigner_internal::SelectSignalDialog::Method::className'.
      """
      #  reads the data member QString
      #      qdesigner_internal::SelectSignalDialog::Method::className
      return self.uglySide.call(
          'ritual_get_18qdesigner_internal18SelectSignalDialog6Method9class'
          'Name',
      )

    @signature.GET
    def _getSignature(self) -> str:
      """
      Reads Qt's data member 'QString
      qdesigner_internal::SelectSignalDialog::Method::signature'.
      """
      #  reads the data member QString
      #      qdesigner_internal::SelectSignalDialog::Method::signature
      return self.uglySide.call(
          'ritual_get_18qdesigner_internal18SelectSignalDialog6Method9signa'
          'ture',
      )

    @parameterNames.GET
    def _getParameterNames(self) -> QStringList:
      """
      Reads Qt's data member 'QStringList
      qdesigner_internal::SelectSignalDialog::Method::parameterNames' in
      place: what it gives stands for the member itself, and a change made
      through it changes this qdesigner_internal::SelectSignalDialog::Method.
      It keeps this object alive while it is held.
      """
      #  reads the data member QStringList
      #      qdesigner_internal::SelectSignalDialog::Method::parameterNames
      address = self.uglySide.call(
          'ritual_get_18qdesigner_internal18SelectSignalDialog6Method14para'
          'meterNames',
      )
      return QStringList._cuteInside(address, self)

    def isValid(self) -> bool:
      """
      Calls Qt's 'bool
      qdesigner_internal::SelectSignalDialog::Method::isValid() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qdesigner_internal-selectsignaldialog-method.html
      """
      #  bool qdesigner_internal::SelectSignalDialog::Method::isValid() const
      return self.uglySide.call(
          'ritual_ZNK18qdesigner_internal18SelectSignalDialog6Method7isVali'
          'dEv',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @className.SET
    def _setClassName(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      qdesigner_internal::SelectSignalDialog::Method::className'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('className', value, str)
      #  writes the data member QString
      #      qdesigner_internal::SelectSignalDialog::Method::className
      self.uglySide.call(
          'ritual_set_18qdesigner_internal18SelectSignalDialog6Method9class'
          'Name',
          value,
      )

    @signature.SET
    def _setSignature(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      qdesigner_internal::SelectSignalDialog::Method::signature'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('signature', value, str)
      #  writes the data member QString
      #      qdesigner_internal::SelectSignalDialog::Method::signature
      self.uglySide.call(
          'ritual_set_18qdesigner_internal18SelectSignalDialog6Method9signa'
          'ture',
          value,
      )

    @parameterNames.SET
    def _setParameterNames(self, value: QStringList) -> None:
      """
      Writes Qt's data member 'QStringList
      qdesigner_internal::SelectSignalDialog::Method::parameterNames'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if isinstance(value, (list, tuple)):
        value = QStringList(value)
      if not isinstance(value, QStringList):
        raise TypeException('parameterNames', value, QStringList)
      #  writes the data member QStringList
      #      qdesigner_internal::SelectSignalDialog::Method::parameterNames
      self.uglySide.call(
          'ritual_set_18qdesigner_internal18SelectSignalDialog6Method14para'
          'meterNames',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Method:
      """
      Gives a new qdesigner_internal::SelectSignalDialog::Method made by Qt's
      copy constructor: a C++ qdesigner_internal::SelectSignalDialog::Method
      of its own, which Python owns, holding what this one holds.
      """
      return SelectSignalDialog.Method(self)

    def __deepcopy__(self, memo: dict) -> Method:
      """As '__copy__': C++ copies a qdesigner_internal::SelectSignalDialog::Method whole."""
      return SelectSignalDialog.Method(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'qdesigner_internal::SelectSignalDialog::Method::Method()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qdesigner_internal-selectsignaldialog-method.html
      """
      #  qdesigner_internal::SelectSignalDialog::Method::Method()
      self._noteCreation(SelectSignalDialog.Method, lambda: Rituals.callFrom(
          'QtDesigner',
          'ritual_ZN18qdesigner_internal18SelectSignalDialog6MethodC1Ev',
      ))

    @overload(str, str)
    @overload(str, str, QStringList)
    def __init__(
        self,
        c: str,
        s: str,
        p: Optional[QStringList] = None,
    ) -> None:
      """
      Notes what was given, for Qt's
      'qdesigner_internal::SelectSignalDialog::Method::Method(const QString
      &c, const QString &s, const QStringList &p)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qdesigner_internal-selectsignaldialog-method.html

      Parameters
      ----------

      c : str
        Passed on as it is: a QString is made of it for the call.

      s : str
        Passed on as it is: a QString is made of it for the call.

      p : Optional[QStringList]
        Passed on as a list of Qt: Qt reads the C++ list, which stays
        Python's own. A list or tuple of Python is made into one first, and
        refused when an element does not fit. May be left out, as in Qt: a
        new 'QStringList()' is then passed on.
      """
      #  qdesigner_internal::SelectSignalDialog::Method::Method(const QString
      #      &c, const QString &s, const QStringList &p)
      if p is None:
        p = QStringList()
      self._noteCreation(SelectSignalDialog.Method, lambda: Rituals.callFrom(
          'QtDesigner',
          'ritual_ZN18qdesigner_internal18SelectSignalDialog6MethodC1ERK7QS'
          'tringS4_RK5QListIS2_E',
          c, s, self._valueOf(p),
      ))

    @overload(THIS)
    def __init__(self, other: SelectSignalDialog.Method) -> None:
      """
      Notes what was given, for Qt's
      'qdesigner_internal::SelectSignalDialog::Method::Method(const
      qdesigner_internal::SelectSignalDialog::Method &other)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qdesigner_internal-selectsignaldialog-method.html

      Parameters
      ----------

      other : SelectSignalDialog.Method
        Passed on as a value: Qt reads the C++
        qdesigner_internal::SelectSignalDialog::Method, which stays Python's
        own.
      """
      #  qdesigner_internal::SelectSignalDialog::Method::Method(const
      #      qdesigner_internal::SelectSignalDialog::Method &other)
      self._noteCreation(SelectSignalDialog.Method, lambda: Rituals.callFrom(
          'QtDesigner',
          'ritual_ZN18qdesigner_internal18SelectSignalDialog6MethodC1ERKS1_',
          self._valueOf(other),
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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'qdesigner_internal::SelectSignalDialog'

  #  A C++ qdesigner_internal::SelectSignalDialog Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_qdesigner_internal_SelectSignalDialog'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's qdesigner_internal::SelectSignalDialog, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_ui = Field()
  m_okButton = Field()
  m_model = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_ui.GET
  def _getM_ui(self) -> Optional[int]:
    """
    Reads Qt's data member '::Ui::SelectSignalDialog *
    qdesigner_internal::SelectSignalDialog::m_ui'.
    """
    #  reads the data member ::Ui::SelectSignalDialog *
    #      qdesigner_internal::SelectSignalDialog::m_ui
    return self.uglySide.call(
        'ritual_get_18qdesigner_internal18SelectSignalDialog4m_ui',
    )

  @m_okButton.GET
  def _getM_okButton(self) -> Optional[QPushButton]:
    """
    Reads Qt's data member 'QPushButton *
    qdesigner_internal::SelectSignalDialog::m_okButton'.
    """
    #  reads the data member QPushButton *
    #      qdesigner_internal::SelectSignalDialog::m_okButton
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal18SelectSignalDialog10m_okButton',
    )
    from ..QtWidgets import QPushButton
    return QPushButton._cuteAt(address)

  @m_model.GET
  def _getM_model(self) -> Optional[QStandardItemModel]:
    """
    Reads Qt's data member 'QStandardItemModel *
    qdesigner_internal::SelectSignalDialog::m_model'.
    """
    #  reads the data member QStandardItemModel *
    #      qdesigner_internal::SelectSignalDialog::m_model
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal18SelectSignalDialog7m_model',
    )
    from ..QtGui import QStandardItemModel
    return QStandardItemModel._cuteAt(address)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject
    *qdesigner_internal::SelectSignalDialog::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-selectsignaldialog.html

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject
    #      *qdesigner_internal::SelectSignalDialog::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK18qdesigner_internal18SelectSignalDialog10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  @overload(QModelIndex)
  def methodFromIndex(self, index: QModelIndex) -> Method:
    """
    Calls Qt's 'Method
    qdesigner_internal::SelectSignalDialog::methodFromIndex(const QModelIndex
    &a0) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-selectsignaldialog.html

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    Returns
    -------

    Method
      A new cute qdesigner_internal::SelectSignalDialog::Method around the
      copy Qt gave back. Python owns it.
    """
    #  Method qdesigner_internal::SelectSignalDialog::methodFromIndex(const
    #      QModelIndex &a0) const
    address = self.uglySide.call(
        'ritual_ZNK18qdesigner_internal18SelectSignalDialog15methodFromInde'
        'xERK11QModelIndex',
        self._valueOf(index),
    )
    return qdesigner_internal.SelectSignalDialog.Method._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_okButton.SET
  def _setM_okButton(self, value: QPushButton) -> None:
    """
    Writes Qt's data member 'QPushButton *
    qdesigner_internal::SelectSignalDialog::m_okButton'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtWidgets import QPushButton
    if not isinstance(value, (QPushButton, NoneType)):
      raise TypeException('m_okButton', value, QPushButton, NoneType)
    #  writes the data member QPushButton *
    #      qdesigner_internal::SelectSignalDialog::m_okButton
    self.uglySide.call(
        'ritual_set_18qdesigner_internal18SelectSignalDialog10m_okButton',
        self._addressOf(value),
    )

  @m_model.SET
  def _setM_model(self, value: QStandardItemModel) -> None:
    """
    Writes Qt's data member 'QStandardItemModel *
    qdesigner_internal::SelectSignalDialog::m_model'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QStandardItemModel
    if not isinstance(value, (QStandardItemModel, NoneType)):
      raise TypeException('m_model', value, QStandardItemModel, NoneType)
    #  writes the data member QStandardItemModel *
    #      qdesigner_internal::SelectSignalDialog::m_model
    self.uglySide.call(
        'ritual_set_18qdesigner_internal18SelectSignalDialog7m_model',
        self._addressOf(value),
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
    Qt's 'qdesigner_internal::SelectSignalDialog::SelectSignalDialog(QWidget
    *parent)': Qt's library has no name for it, and its code in Qt's source
    does not compile apart from its file: allocation of incomplete type
    '::Ui::SelectSignalDialog'.
    """
    raise NotImplementedError(
        "'qdesigner_internal.SelectSignalDialog.__init__' has no cute "
        "function yet. Qt's "
        "'qdesigner_internal::SelectSignalDialog::SelectSignalDialog(QWidget"
        " *parent)': Qt's library has no name for it, and its code in Qt's "
        "source does not compile apart from its file: allocation of "
        "incomplete type '::Ui::SelectSignalDialog'.")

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

  @overload(QModelIndex, QModelIndex)
  def currentChanged(self, current: QModelIndex, a1: QModelIndex) -> None:
    """
    Calls Qt's 'void
    qdesigner_internal::SelectSignalDialog::currentChanged(const QModelIndex
    &a0, const QModelIndex &a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-selectsignaldialog.html

    Parameters
    ----------

    current : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    a1 : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  void qdesigner_internal::SelectSignalDialog::currentChanged(const
    #      QModelIndex &a0, const QModelIndex &a1)
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal18SelectSignalDialog14currentChangedE'
        'RK11QModelIndexS3_',
        self._valueOf(current), self._valueOf(a1),
    )

  @overload(QModelIndex)
  def activated(self, index: QModelIndex) -> None:
    """
    Calls Qt's 'void qdesigner_internal::SelectSignalDialog::activated(const
    QModelIndex &a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-selectsignaldialog.html

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  void qdesigner_internal::SelectSignalDialog::activated(const
    #      QModelIndex &a0)
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal18SelectSignalDialog9activatedERK11QM'
        'odelIndex',
        self._valueOf(index),
    )

  @overload(QDesignerFormEditorInterface, QObject)
  @overload(QDesignerFormEditorInterface, NoneType)
  @overload(NoneType, QObject)
  @overload(NoneType, NoneType)
  def populateModel(
      self,
      core: Optional[QDesignerFormEditorInterface],
      object: Optional[QObject],
  ) -> None:
    """
    Calls Qt's 'void qdesigner_internal::SelectSignalDialog::populateModel(
    QDesignerFormEditorInterface *core, QObject *object)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-selectsignaldialog.html

    Parameters
    ----------

    core : Optional[QDesignerFormEditorInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void qdesigner_internal::SelectSignalDialog::populateModel(
    #      QDesignerFormEditorInterface *core, QObject *object)
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal18SelectSignalDialog13populateModelEP'
        '28QDesignerFormEditorInterfaceP7QObject',
        self._addressOf(core), self._addressOf(object, 'QObject'),
    )

  @staticmethod
  def populate(*__, **_) -> Never:
    """
    Qt's 'void qdesigner_internal::SelectSignalDialog::populate(
    QDesignerFormEditorInterface *core, QObject *object, const QString
    &defaultSignal)': Qt's library has no name for it, and its code in Qt's
    source does not compile apart from its file: member access into
    incomplete type '::Ui::SelectSignalDialog'.
    """
    raise NotImplementedError(
        "'qdesigner_internal.SelectSignalDialog.populate' has no cute "
        "function yet. Qt's 'void "
        "qdesigner_internal::SelectSignalDialog::populate(QDesignerFormEdito"
        "rInterface *core, QObject *object, const QString &defaultSignal)': "
        "Qt's library has no name for it, and its code in Qt's source does "
        "not compile apart from its file: member access into incomplete "
        "type '::Ui::SelectSignalDialog'.")

  @staticmethod
  def selectedMethod(*__, **_) -> Never:
    """
    Qt's 'Method qdesigner_internal::SelectSignalDialog::selectedMethod()
    const': Qt's library has no name for it, and its code in Qt's source does
    not compile apart from its file: member access into incomplete type
    '::Ui::SelectSignalDialog'.
    """
    raise NotImplementedError(
        "'qdesigner_internal.SelectSignalDialog.selectedMethod' has no cute "
        "function yet. Qt's 'Method "
        "qdesigner_internal::SelectSignalDialog::selectedMethod() const': "
        "Qt's library has no name for it, and its code in Qt's source does "
        "not compile apart from its file: member access into incomplete "
        "type '::Ui::SelectSignalDialog'.")
