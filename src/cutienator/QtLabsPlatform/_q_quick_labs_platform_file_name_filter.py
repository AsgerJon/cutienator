"""
QQuickLabsPlatformFileNameFilter binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtLabsPlatform/6.12.0/QtLabsPlatform/private/qquicklabsplatformfiledialog_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickLabsPlatformFileNameFilter to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..QtCore import QStringList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject
  from ..QtGui import QFileDialogOptions
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QFileDialogOptions = WAIT['QFileDialogOptions']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickLabsPlatformFileNameFilter(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuickLabsPlatformFileNameFilter: a plain Python
  object standing in front of one C++ QQuickLabsPlatformFileNameFilter.

  What exists
  -----------

  Every function of Qt's QQuickLabsPlatformFileNameFilter that has a ritual
  and that Python can call so far, 10 names in all: 'metaObject', 'index',
  'name', 'extensions', 'options', 'setOptions', 'nameChanged',
  'extensionsChanged', 'nameFilters', 'nameFilter'. None can be made from
  Python: one comes out of a function of another class that gives one back.
  The data members of Qt's QQuickLabsPlatformFileNameFilter that Python can
  read are attributes, 4 in all: 'm_index', 'm_name', 'm_extensions',
  'm_options'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuickLabsPlatformFileNameFilter::qt_metacast(const char
    *a0)': one of Qt's own inner workings.
  - Qt's 'int QQuickLabsPlatformFileNameFilter::qt_metacall(QMetaObject::Call
    a0, int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'void QQuickLabsPlatformFileNameFilter::qt_qmlMarker_anonymous()':
    one of Qt's own inner workings.
  - Qt's 'writes the data member QSharedPointer<QFileDialogOptions>
    QQuickLabsPlatformFileNameFilter::m_options': a data member of a type
    Python has no way to hand over yet.

  What has no ritual
  ------------------

  7 of the 20 functions Qt declares: 3 leans on
  'QQuickLabsPlatformFileNameFilter; 2 not a gap; 1 the compiler refuses its
  ritual as it would be written here; 1 leans on 'vtable for
  QQuickLabsPlatformFileNameFilter', which Qt's source does not mark for use
  from outside Qt and has no code for that could be taken.

  What to expect
  --------------

  - The C++ QQuickLabsPlatformFileNameFilter is created at the first use, not
    by 'QQuickLabsPlatformFileNameFilter(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickLabsPlatformFileNameFilter.
  - Qt tells when it has removed the C++ QQuickLabsPlatformFileNameFilter.
    Every call on the cute object, and every use of it as an argument, then
    raises 'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QQuickLabsPlatformFileNameFilter that has no cute
    function yet, '__init__', 'indexChanged', 'setIndex', 'update', holds a
    function that raises 'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QQuickLabsPlatformFileNameFilter, each a
  #  class in here as in C++, and the names Qt has for the combinations of
  #  its flags enums.

  class QmlIsAnonymous(CuteNum, scoped=True):
    """
    The enum 'QQuickLabsPlatformFileNameFilter::QmlIsAnonymous' of Qt, with
    the 1 names Qt gives in it. C++ keeps these names inside the enum, so the
    class that holds the enum does not have them.
    """

    yes = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickLabsPlatformFileNameFilter'
  #  The signals Qt declares in QQuickLabsPlatformFileNameFilter, by name;
  #  'MetaCute' makes each a 'Signal'.
  __qt_signals__ = ('indexChanged', 'nameChanged', 'extensionsChanged')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickLabsPlatformFileNameFilter, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_index = Field()
  m_name = Field()
  m_extensions = Field()
  m_options = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_index.GET
  def _getM_index(self) -> int:
    """
    Reads Qt's data member 'int QQuickLabsPlatformFileNameFilter::m_index'.
    """
    #  reads the data member int QQuickLabsPlatformFileNameFilter::m_index
    return self.uglySide.call(
        'ritual_get_32QQuickLabsPlatformFileNameFilter7m_index',
    )

  @m_name.GET
  def _getM_name(self) -> str:
    """
    Reads Qt's data member 'QString
    QQuickLabsPlatformFileNameFilter::m_name'.
    """
    #  reads the data member QString QQuickLabsPlatformFileNameFilter::m_name
    return self.uglySide.call(
        'ritual_get_32QQuickLabsPlatformFileNameFilter6m_name',
    )

  @m_extensions.GET
  def _getM_extensions(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList
    QQuickLabsPlatformFileNameFilter::m_extensions' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuickLabsPlatformFileNameFilter. It keeps this object alive while it is
    held.
    """
    #  reads the data member QStringList
    #      QQuickLabsPlatformFileNameFilter::m_extensions
    address = self.uglySide.call(
        'ritual_get_32QQuickLabsPlatformFileNameFilter12m_extensions',
    )
    return QStringList._cuteInside(address, self)

  @m_options.GET
  def _getM_options(self) -> Optional[QFileDialogOptions]:
    """
    Reads Qt's data member 'QSharedPointer<QFileDialogOptions>
    QQuickLabsPlatformFileNameFilter::m_options'.
    """
    #  reads the data member QSharedPointer<QFileDialogOptions>
    #      QQuickLabsPlatformFileNameFilter::m_options
    address = self.uglySide.call(
        'ritual_get_32QQuickLabsPlatformFileNameFilter9m_options',
    )
    from ..QtGui import QFileDialogOptions
    return QFileDialogOptions._cuteShared(
        address,
        'QtLabsPlatform',
        'QQuickLabsPlatformFileNameFilter__qsp_QFileDialogOptions')

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject
    *QQuickLabsPlatformFileNameFilter::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformfilenamefilter.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuickLabsPlatformFileNameFilter::metaObject()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK32QQuickLabsPlatformFileNameFilter10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def index(self) -> int:
    """
    Calls Qt's 'int QQuickLabsPlatformFileNameFilter::index() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformfilenamefilter.html#index
    """
    #  int QQuickLabsPlatformFileNameFilter::index() const
    return self.uglySide.call(
        'ritual_ZNK32QQuickLabsPlatformFileNameFilter5indexEv',
    )

  def name(self) -> str:
    """
    Calls Qt's 'QString QQuickLabsPlatformFileNameFilter::name() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformfilenamefilter.html#name

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQuickLabsPlatformFileNameFilter::name() const
    return self.uglySide.call(
        'ritual_ZNK32QQuickLabsPlatformFileNameFilter4nameEv',
    )

  def extensions(self) -> QStringList:
    """
    Calls Qt's 'QStringList QQuickLabsPlatformFileNameFilter::extensions()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformfilenamefilter.html#extensions

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QQuickLabsPlatformFileNameFilter::extensions() const
    address = self.uglySide.call(
        'ritual_ZNK32QQuickLabsPlatformFileNameFilter10extensionsEv',
    )
    return QStringList._cuteOwning(address)

  def options(self) -> Optional[QFileDialogOptions]:
    """
    Calls Qt's 'QSharedPointer<QFileDialogOptions>
    QQuickLabsPlatformFileNameFilter::options() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformfilenamefilter.html#options

    Returns
    -------

    Optional[QFileDialogOptions]
      The cute object the QSharedPointer<QFileDialogOptions> Qt gave back
      points at, which holds a copy of it, so the object lives as long as
      Python holds it; None when it points at none.
    """
    #  QSharedPointer<QFileDialogOptions>
    #      QQuickLabsPlatformFileNameFilter::options() const
    address = self.uglySide.call(
        'ritual_ZNK32QQuickLabsPlatformFileNameFilter7optionsEv',
    )
    from ..QtGui import QFileDialogOptions
    return QFileDialogOptions._cuteShared(
        address,
        'QtLabsPlatform',
        'QQuickLabsPlatformFileNameFilter__qsp_QFileDialogOptions')

  def nameFilters(self) -> QStringList:
    """
    Calls Qt's 'QStringList QQuickLabsPlatformFileNameFilter::nameFilters()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformfilenamefilter.html#nameFilters

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QQuickLabsPlatformFileNameFilter::nameFilters() const
    address = self.uglySide.call(
        'ritual_ZNK32QQuickLabsPlatformFileNameFilter11nameFiltersEv',
    )
    return QStringList._cuteOwning(address)

  @overload(int)
  def nameFilter(self, index: int) -> str:
    """
    Calls Qt's 'QString QQuickLabsPlatformFileNameFilter::nameFilter(int
    index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformfilenamefilter.html#nameFilter

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQuickLabsPlatformFileNameFilter::nameFilter(int index) const
    return self.uglySide.call(
        'ritual_ZNK32QQuickLabsPlatformFileNameFilter10nameFilterEi', index,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_index.SET
  def _setM_index(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickLabsPlatformFileNameFilter::m_index'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_index', value, int)
    #  writes the data member int QQuickLabsPlatformFileNameFilter::m_index
    self.uglySide.call(
        'ritual_set_32QQuickLabsPlatformFileNameFilter7m_index', value,
    )

  @m_name.SET
  def _setM_name(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QQuickLabsPlatformFileNameFilter::m_name'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_name', value, str)
    #  writes the data member QString
    #      QQuickLabsPlatformFileNameFilter::m_name
    self.uglySide.call(
        'ritual_set_32QQuickLabsPlatformFileNameFilter6m_name', value,
    )

  @m_extensions.SET
  def _setM_extensions(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList
    QQuickLabsPlatformFileNameFilter::m_extensions'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('m_extensions', value, QStringList)
    #  writes the data member QStringList
    #      QQuickLabsPlatformFileNameFilter::m_extensions
    self.uglySide.call(
        'ritual_set_32QQuickLabsPlatformFileNameFilter12m_extensions',
        self._valueOf(value),
    )

  @overload(QFileDialogOptions)
  @overload(NoneType)
  def setOptions(self, options: Optional[QFileDialogOptions]) -> None:
    """
    Calls Qt's 'void QQuickLabsPlatformFileNameFilter::setOptions(const
    QSharedPointer<QFileDialogOptions> &options)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformfilenamefilter.html#setOptions

    Parameters
    ----------

    options : Optional[QFileDialogOptions]
      Passed on as a QSharedPointer<QFileDialogOptions> Qt shares the object
      by: the one the object holds, or, for an object Python owned alone, a
      first one, which takes the object over. None is passed on as no object.
    """
    #  void QQuickLabsPlatformFileNameFilter::setOptions(const
    #      QSharedPointer<QFileDialogOptions> &options)
    self.uglySide.call(
        'ritual_ZN32QQuickLabsPlatformFileNameFilter10setOptionsERK14QShare'
        'dPointerI18QFileDialogOptionsE',
        self._sharedOf(options, 'QtLabsPlatform',
        'QQuickLabsPlatformFileNameFilter__qsp_QFileDialogOptions'),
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
    Qt's 'QQuickLabsPlatformFileNameFilter::QQuickLabsPlatformFileNameFilter(
    QObject *parent)': leans on 'vtable for
    QQuickLabsPlatformFileNameFilter', which Qt's source does not mark for
    use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickLabsPlatformFileNameFilter.__init__' has no cute function "
        "yet. Qt's "
        "'QQuickLabsPlatformFileNameFilter::QQuickLabsPlatformFileNameFilter"
        "(QObject *parent)': leans on 'vtable for "
        "QQuickLabsPlatformFileNameFilter', which Qt's source does not mark "
        "for use from outside Qt and has no code for that could be taken.")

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

  @overload(str)
  def nameChanged(self, name: str) -> None:
    """
    Calls Qt's 'void QQuickLabsPlatformFileNameFilter::nameChanged(const
    QString &name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformfilenamefilter.html#nameChanged

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQuickLabsPlatformFileNameFilter::nameChanged(const QString
    #      &name)
    self.uglySide.call(
        'ritual_ZN32QQuickLabsPlatformFileNameFilter11nameChangedERK7QStrin'
        'g',
        name,
    )

  @overload(QStringList)
  def extensionsChanged(self, extensions: QStringList) -> None:
    """
    Calls Qt's 'void
    QQuickLabsPlatformFileNameFilter::extensionsChanged(const QStringList
    &extensions)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformfilenamefilter.html

    Parameters
    ----------

    extensions : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QQuickLabsPlatformFileNameFilter::extensionsChanged(const
    #      QStringList &extensions)
    self.uglySide.call(
        'ritual_ZN32QQuickLabsPlatformFileNameFilter17extensionsChangedERK5'
        'QListI7QStringE',
        self._valueOf(extensions),
    )

  @staticmethod
  def indexChanged(*__, **_) -> Never:
    """
    Qt's 'void QQuickLabsPlatformFileNameFilter::indexChanged(int index)':
    the compiler refuses its ritual as it would be written here: redefinition
    of 'index' with a different type: 'const int' vs 'int'.
    """
    raise NotImplementedError(
        "'QQuickLabsPlatformFileNameFilter.indexChanged' has no cute "
        "function yet. Qt's 'void "
        "QQuickLabsPlatformFileNameFilter::indexChanged(int index)': the "
        "compiler refuses its ritual as it would be written here: "
        "redefinition of 'index' with a different type: 'const int' vs "
        "'int'.")

  @staticmethod
  def setIndex(*__, **_) -> Never:
    """
    Qt's 'void QQuickLabsPlatformFileNameFilter::setIndex(int index)': leans
    on 'QQuickLabsPlatformFileNameFilter::indexChanged(int)', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QQuickLabsPlatformFileNameFilter.setIndex' has no cute function "
        "yet. Qt's 'void QQuickLabsPlatformFileNameFilter::setIndex(int "
        "index)': leans on "
        "'QQuickLabsPlatformFileNameFilter::indexChanged(int)', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def update(*__, **_) -> Never:
    """
    Qt's 'void QQuickLabsPlatformFileNameFilter::update(const QString
    &filter)': leans on
    'QQuickLabsPlatformFileNameFilter::nameChanged(QString const&)', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QQuickLabsPlatformFileNameFilter.update' has no cute function "
        "yet. Qt's 'void QQuickLabsPlatformFileNameFilter::update(const "
        "QString &filter)': leans on "
        "'QQuickLabsPlatformFileNameFilter::nameChanged(QString const&)', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")
