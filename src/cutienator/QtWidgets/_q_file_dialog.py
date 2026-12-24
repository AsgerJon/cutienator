"""
QFileDialog binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/qfiledialog.h, Qt 6.12.0. Changes made here are lost, save
#  'getOpenFileContent', written by hand on 2026-12-06, and
#  'getOpenFileName', 'getOpenFileUrl', 'getSaveFileName', 'getSaveFileUrl',
#  'getExistingDirectory', 'getExistingDirectoryUrl', 'getOpenFileNames',
#  'getOpenFileUrls', 'saveFileContent', written by hand on 2026-12-16, and
#  'open', written by hand on 2026-12-17, and 'iconProvider', written by hand
#  on 2026-12-24, and 'setIconProvider', written by hand on 2026-12-24, and
#  kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteFlags, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QDir, QList, QObject, QStringList
from . import QDialog, QWidget

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Callable, Never, Optional

  from ..QtCore import QAbstractProxyModel, QByteArray, QEvent, QMetaObject
  from ..QtCore import QString, QUrl
  from ..QtGui import QAbstractFileIconProvider
  from . import QAbstractItemDelegate
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAbstractFileIconProvider = WAIT['QAbstractFileIconProvider']
  QAbstractItemDelegate = WAIT['QAbstractItemDelegate']
  QAbstractProxyModel = WAIT['QAbstractProxyModel']
  QByteArray = WAIT['QByteArray']
  QEvent = WAIT['QEvent']
  QString = WAIT['QString']
  QUrl = WAIT['QUrl']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QFileDialog(QDialog):
  """
  The cute side of Qt's QFileDialog: a plain Python object standing in front
  of one C++ QFileDialog.

  It is built on the cute 'QDialog', as Qt's QFileDialog is built on Qt's
  QDialog, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QFileDialog that has a ritual and that Python can
  call so far, 73 names in all: 'metaObject', 'tr', 'setDirectory',
  'directory', 'setDirectoryUrl', 'directoryUrl', 'selectFile',
  'selectedFiles', 'selectUrl', 'selectedUrls', 'setNameFilter',
  'setNameFilters', 'nameFilters', 'selectNameFilter',
  'selectedMimeTypeFilter', 'selectedNameFilter', 'setMimeTypeFilters',
  'mimeTypeFilters', 'selectMimeTypeFilter', 'filter', 'setFilter',
  'setViewMode', 'viewMode', 'setFileMode', 'fileMode', 'setAcceptMode',
  'acceptMode', 'setSidebarUrls', 'sidebarUrls', 'saveState', 'restoreState',
  'setDefaultSuffix', 'defaultSuffix', 'setHistory', 'history',
  'setItemDelegate', 'itemDelegate', 'setIconProvider', 'iconProvider',
  'setLabelText', 'labelText', 'setSupportedSchemes', 'supportedSchemes',
  'setProxyModel', 'proxyModel', 'setOption', 'testOption', 'setOptions',
  'options', 'open', 'setVisible', 'fileSelected', 'filesSelected',
  'currentChanged', 'directoryEntered', 'urlSelected', 'urlsSelected',
  'currentUrlChanged', 'directoryUrlEntered', 'filterSelected',
  'getOpenFileName', 'getOpenFileUrl', 'getSaveFileName', 'getSaveFileUrl',
  'getExistingDirectory', 'getExistingDirectoryUrl', 'getOpenFileNames',
  'getOpenFileUrls', 'saveFileContent', 'done', 'accept', 'changeEvent',
  'getOpenFileContent'. It can be made from Python, in 3 ways; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QFileDialog::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int QFileDialog::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'QFileDialog::~QFileDialog()': the destructor: Python never removes
    a C++ QFileDialog.

  What has no ritual
  ------------------

  4 of the 86 functions Qt declares: 2 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QFileDialog is created at the first use, not by
    'QFileDialog(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken where Qt takes an object by its address, or text as C has
    it, and is passed on as nothing. Whether Qt can do with nothing there is
    as in C++; where it is known to end the program, as for an event, None is
    refused.
  - Python never removes the C++ QFileDialog.
  - Qt tells when it has removed the C++ QFileDialog. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++.
  - Qt's 'getOpenFileContent', taking a std::function, is written by hand:
    it takes any function of Python, called with the name and the content
    of the file chosen, as 'QFileDialog.getOpenFileContent("*.txt",
    ready)', and Python holds it as long as Qt keeps it.
  """

  #  The enums Qt writes inside QFileDialog, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class AcceptMode(CuteNum):
    """
    The enum 'QFileDialog::AcceptMode' of Qt, with the 2 names Qt gives in
    it.
    """

    AcceptOpen = Kee[int](0)
    AcceptSave = Kee[int](1)

  class DialogLabel(CuteNum):
    """
    The enum 'QFileDialog::DialogLabel' of Qt, with the 5 names Qt gives in
    it.
    """

    LookIn = Kee[int](0)
    FileName = Kee[int](1)
    FileType = Kee[int](2)
    Accept = Kee[int](3)
    Reject = Kee[int](4)

  class FileMode(CuteNum):
    """
    The enum 'QFileDialog::FileMode' of Qt, with the 4 names Qt gives in it.
    """

    AnyFile = Kee[int](0)
    ExistingFile = Kee[int](1)
    Directory = Kee[int](2)
    ExistingFiles = Kee[int](3)

  class Option(CuteFlags):
    """
    The flags enum 'QFileDialog::Option' of Qt, with the 7 names Qt gives in
    it. Qt names the type of its combinations 'QFileDialog::Options'.
    """

    ShowDirsOnly = 0x1
    DontResolveSymlinks = 0x2
    DontConfirmOverwrite = 0x4
    DontUseNativeDialog = 0x8
    ReadOnly = 0x10
    HideNameFilterDetails = 0x20
    DontUseCustomDirectoryIcons = 0x40

  Options = Option

  class ViewMode(CuteNum):
    """
    The enum 'QFileDialog::ViewMode' of Qt, with the 2 names Qt gives in it.
    """

    Detail = Kee[int](0)
    List = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString QFileDialog::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialog.html#tr

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QFileDialog::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtWidgets', 'ritual_ZN11QFileDialog2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  @overload()
  @overload(QWidget)
  @overload(NoneType)
  @overload(QWidget, str)
  @overload(NoneType, str)
  @overload(QWidget, str, str)
  @overload(NoneType, str, str)
  @overload(QWidget, str, str, str)
  @overload(NoneType, str, str, str)
  @overload(QWidget, str, str, str, QString)
  @overload(QWidget, str, str, str, NoneType)
  @overload(NoneType, str, str, str, QString)
  @overload(NoneType, str, str, str, NoneType)
  @overload(QWidget, str, str, str, QString, Options)
  @overload(QWidget, str, str, str, NoneType, Options)
  @overload(NoneType, str, str, str, QString, Options)
  @overload(NoneType, str, str, str, NoneType, Options)
  def getOpenFileName(
      parent: Optional[QWidget] = None,
      caption: Optional[str] = None,
      dir: Optional[str] = None,
      filter: Optional[str] = None,
      selectedFilter: Optional[QString] = None,
      options: Options = Options(),
  ) -> str:
    """
    Calls Qt's 'QString QFileDialog::getOpenFileName(QWidget *parent, const
    QString &caption, const QString &dir, const QString &filter, QString
    *selectedFilter, Options options)'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialog.html#getOpenFileName

    Parameters
    ----------

    parent : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    caption : Optional[str]
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then None, passed on as a null QString, as Qt's
      'QString()' is, which Qt may tell from an empty one.

    dir : Optional[str]
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then None, passed on as a null QString, as Qt's
      'QString()' is, which Qt may tell from an empty one.

    filter : Optional[str]
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then None, passed on as a null QString, as Qt's
      'QString()' is, which Qt may tell from an empty one.

    selectedFilter : Optional[QString]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    options : Options
      Passed on as its number. May be left out, as in Qt: it is then
      Options().

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QFileDialog::getOpenFileName(QWidget *parent, const QString
    #      &caption, const QString &dir, const QString &filter, QString
    #      *selectedFilter, Options options)
    return Rituals.callFrom(
        'QtWidgets',
        'ritual_ZN11QFileDialog15getOpenFileNameEP7QWidgetRK7QStringS4_S4_P'
        'S2_6QFlagsINS_6OptionEE',
        CuteMixin._lentAddressOf(parent), caption, dir, filter,
        CuteMixin._addressOf(selectedFilter), options.value,
    )

  @staticmethod
  @overload()
  @overload(QWidget)
  @overload(NoneType)
  @overload(QWidget, str)
  @overload(NoneType, str)
  @overload(QWidget, str, QUrl)
  @overload(NoneType, str, QUrl)
  @overload(QWidget, str, QUrl, str)
  @overload(NoneType, str, QUrl, str)
  @overload(QWidget, str, QUrl, str, QString)
  @overload(QWidget, str, QUrl, str, NoneType)
  @overload(NoneType, str, QUrl, str, QString)
  @overload(NoneType, str, QUrl, str, NoneType)
  @overload(QWidget, str, QUrl, str, QString, Options)
  @overload(QWidget, str, QUrl, str, NoneType, Options)
  @overload(NoneType, str, QUrl, str, QString, Options)
  @overload(NoneType, str, QUrl, str, NoneType, Options)
  @overload(QWidget, str, QUrl, str, QString, Options, QStringList)
  @overload(QWidget, str, QUrl, str, NoneType, Options, QStringList)
  @overload(NoneType, str, QUrl, str, QString, Options, QStringList)
  @overload(NoneType, str, QUrl, str, NoneType, Options, QStringList)
  def getOpenFileUrl(
      parent: Optional[QWidget] = None,
      caption: Optional[str] = None,
      dir: Optional[QUrl] = None,
      filter: Optional[str] = None,
      selectedFilter: Optional[QString] = None,
      options: Options = Options(),
      supportedSchemes: Optional[QStringList] = None,
  ) -> QUrl:
    """
    Calls Qt's 'QUrl QFileDialog::getOpenFileUrl(QWidget *parent, const
    QString &caption, const QUrl &dir, const QString &filter, QString
    *selectedFilter, Options options, const QStringList &supportedSchemes)'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialog.html#getOpenFileUrl

    Parameters
    ----------

    parent : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    caption : Optional[str]
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then None, passed on as a null QString, as Qt's
      'QString()' is, which Qt may tell from an empty one.

    dir : Optional[QUrl]
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
      May be left out, as in Qt: a new 'QUrl()' is then passed on.

    filter : Optional[str]
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then None, passed on as a null QString, as Qt's
      'QString()' is, which Qt may tell from an empty one.

    selectedFilter : Optional[QString]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    options : Options
      Passed on as its number. May be left out, as in Qt: it is then
      Options().

    supportedSchemes : Optional[QStringList]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit. May be left out, as in Qt: a new
      'QStringList()' is then passed on.

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QFileDialog::getOpenFileUrl(QWidget *parent, const QString
    #      &caption, const QUrl &dir, const QString &filter, QString
    #      *selectedFilter, Options options, const QStringList
    #      &supportedSchemes)
    if dir is None:
      from ..QtCore import QUrl
      dir = QUrl()
    if supportedSchemes is None:
      supportedSchemes = QStringList()
    address = Rituals.callFrom(
        'QtWidgets',
        'ritual_ZN11QFileDialog14getOpenFileUrlEP7QWidgetRK7QStringRK4QUrlS'
        '4_PS2_6QFlagsINS_6OptionEERK5QListIS2_E',
        CuteMixin._lentAddressOf(parent), caption, CuteMixin._valueOf(dir),
        filter, CuteMixin._addressOf(selectedFilter), options.value,
        CuteMixin._valueOf(supportedSchemes),
    )
    from ..QtCore import QUrl
    return QUrl._cuteOwning(address)

  @staticmethod
  @overload()
  @overload(QWidget)
  @overload(NoneType)
  @overload(QWidget, str)
  @overload(NoneType, str)
  @overload(QWidget, str, str)
  @overload(NoneType, str, str)
  @overload(QWidget, str, str, str)
  @overload(NoneType, str, str, str)
  @overload(QWidget, str, str, str, QString)
  @overload(QWidget, str, str, str, NoneType)
  @overload(NoneType, str, str, str, QString)
  @overload(NoneType, str, str, str, NoneType)
  @overload(QWidget, str, str, str, QString, Options)
  @overload(QWidget, str, str, str, NoneType, Options)
  @overload(NoneType, str, str, str, QString, Options)
  @overload(NoneType, str, str, str, NoneType, Options)
  def getSaveFileName(
      parent: Optional[QWidget] = None,
      caption: Optional[str] = None,
      dir: Optional[str] = None,
      filter: Optional[str] = None,
      selectedFilter: Optional[QString] = None,
      options: Options = Options(),
  ) -> str:
    """
    Calls Qt's 'QString QFileDialog::getSaveFileName(QWidget *parent, const
    QString &caption, const QString &dir, const QString &filter, QString
    *selectedFilter, Options options)'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialog.html#getSaveFileName

    Parameters
    ----------

    parent : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    caption : Optional[str]
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then None, passed on as a null QString, as Qt's
      'QString()' is, which Qt may tell from an empty one.

    dir : Optional[str]
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then None, passed on as a null QString, as Qt's
      'QString()' is, which Qt may tell from an empty one.

    filter : Optional[str]
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then None, passed on as a null QString, as Qt's
      'QString()' is, which Qt may tell from an empty one.

    selectedFilter : Optional[QString]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    options : Options
      Passed on as its number. May be left out, as in Qt: it is then
      Options().

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QFileDialog::getSaveFileName(QWidget *parent, const QString
    #      &caption, const QString &dir, const QString &filter, QString
    #      *selectedFilter, Options options)
    return Rituals.callFrom(
        'QtWidgets',
        'ritual_ZN11QFileDialog15getSaveFileNameEP7QWidgetRK7QStringS4_S4_P'
        'S2_6QFlagsINS_6OptionEE',
        CuteMixin._lentAddressOf(parent), caption, dir, filter,
        CuteMixin._addressOf(selectedFilter), options.value,
    )

  @staticmethod
  @overload()
  @overload(QWidget)
  @overload(NoneType)
  @overload(QWidget, str)
  @overload(NoneType, str)
  @overload(QWidget, str, QUrl)
  @overload(NoneType, str, QUrl)
  @overload(QWidget, str, QUrl, str)
  @overload(NoneType, str, QUrl, str)
  @overload(QWidget, str, QUrl, str, QString)
  @overload(QWidget, str, QUrl, str, NoneType)
  @overload(NoneType, str, QUrl, str, QString)
  @overload(NoneType, str, QUrl, str, NoneType)
  @overload(QWidget, str, QUrl, str, QString, Options)
  @overload(QWidget, str, QUrl, str, NoneType, Options)
  @overload(NoneType, str, QUrl, str, QString, Options)
  @overload(NoneType, str, QUrl, str, NoneType, Options)
  @overload(QWidget, str, QUrl, str, QString, Options, QStringList)
  @overload(QWidget, str, QUrl, str, NoneType, Options, QStringList)
  @overload(NoneType, str, QUrl, str, QString, Options, QStringList)
  @overload(NoneType, str, QUrl, str, NoneType, Options, QStringList)
  def getSaveFileUrl(
      parent: Optional[QWidget] = None,
      caption: Optional[str] = None,
      dir: Optional[QUrl] = None,
      filter: Optional[str] = None,
      selectedFilter: Optional[QString] = None,
      options: Options = Options(),
      supportedSchemes: Optional[QStringList] = None,
  ) -> QUrl:
    """
    Calls Qt's 'QUrl QFileDialog::getSaveFileUrl(QWidget *parent, const
    QString &caption, const QUrl &dir, const QString &filter, QString
    *selectedFilter, Options options, const QStringList &supportedSchemes)'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialog.html#getSaveFileUrl

    Parameters
    ----------

    parent : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    caption : Optional[str]
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then None, passed on as a null QString, as Qt's
      'QString()' is, which Qt may tell from an empty one.

    dir : Optional[QUrl]
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
      May be left out, as in Qt: a new 'QUrl()' is then passed on.

    filter : Optional[str]
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then None, passed on as a null QString, as Qt's
      'QString()' is, which Qt may tell from an empty one.

    selectedFilter : Optional[QString]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    options : Options
      Passed on as its number. May be left out, as in Qt: it is then
      Options().

    supportedSchemes : Optional[QStringList]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit. May be left out, as in Qt: a new
      'QStringList()' is then passed on.

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QFileDialog::getSaveFileUrl(QWidget *parent, const QString
    #      &caption, const QUrl &dir, const QString &filter, QString
    #      *selectedFilter, Options options, const QStringList
    #      &supportedSchemes)
    if dir is None:
      from ..QtCore import QUrl
      dir = QUrl()
    if supportedSchemes is None:
      supportedSchemes = QStringList()
    address = Rituals.callFrom(
        'QtWidgets',
        'ritual_ZN11QFileDialog14getSaveFileUrlEP7QWidgetRK7QStringRK4QUrlS'
        '4_PS2_6QFlagsINS_6OptionEERK5QListIS2_E',
        CuteMixin._lentAddressOf(parent), caption, CuteMixin._valueOf(dir),
        filter, CuteMixin._addressOf(selectedFilter), options.value,
        CuteMixin._valueOf(supportedSchemes),
    )
    from ..QtCore import QUrl
    return QUrl._cuteOwning(address)

  @staticmethod
  @overload()
  @overload(QWidget)
  @overload(NoneType)
  @overload(QWidget, str)
  @overload(NoneType, str)
  @overload(QWidget, str, str)
  @overload(NoneType, str, str)
  @overload(QWidget, str, str, Options)
  @overload(NoneType, str, str, Options)
  def getExistingDirectory(
      parent: Optional[QWidget] = None,
      caption: Optional[str] = None,
      dir: Optional[str] = None,
      options: Options = Options.ShowDirsOnly,
  ) -> str:
    """
    Calls Qt's 'QString QFileDialog::getExistingDirectory(QWidget *parent,
    const QString &caption, const QString &dir, Options options)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfiledialog.html#getExistingDirectory

    Parameters
    ----------

    parent : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    caption : Optional[str]
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then None, passed on as a null QString, as Qt's
      'QString()' is, which Qt may tell from an empty one.

    dir : Optional[str]
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then None, passed on as a null QString, as Qt's
      'QString()' is, which Qt may tell from an empty one.

    options : Options
      Passed on as its number. May be left out, as in Qt: it is then
      Options.ShowDirsOnly.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QFileDialog::getExistingDirectory(QWidget *parent, const
    #      QString &caption, const QString &dir, Options options)
    return Rituals.callFrom(
        'QtWidgets',
        'ritual_ZN11QFileDialog20getExistingDirectoryEP7QWidgetRK7QStringS4'
        '_6QFlagsINS_6OptionEE',
        CuteMixin._lentAddressOf(parent), caption, dir, options.value,
    )

  @staticmethod
  @overload()
  @overload(QWidget)
  @overload(NoneType)
  @overload(QWidget, str)
  @overload(NoneType, str)
  @overload(QWidget, str, QUrl)
  @overload(NoneType, str, QUrl)
  @overload(QWidget, str, QUrl, Options)
  @overload(NoneType, str, QUrl, Options)
  @overload(QWidget, str, QUrl, Options, QStringList)
  @overload(NoneType, str, QUrl, Options, QStringList)
  def getExistingDirectoryUrl(
      parent: Optional[QWidget] = None,
      caption: Optional[str] = None,
      dir: Optional[QUrl] = None,
      options: Options = Options.ShowDirsOnly,
      supportedSchemes: Optional[QStringList] = None,
  ) -> QUrl:
    """
    Calls Qt's 'QUrl QFileDialog::getExistingDirectoryUrl(QWidget *parent,
    const QString &caption, const QUrl &dir, Options options, const
    QStringList &supportedSchemes)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfiledialog.html#getExistingDirectoryUrl

    Parameters
    ----------

    parent : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    caption : Optional[str]
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then None, passed on as a null QString, as Qt's
      'QString()' is, which Qt may tell from an empty one.

    dir : Optional[QUrl]
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
      May be left out, as in Qt: a new 'QUrl()' is then passed on.

    options : Options
      Passed on as its number. May be left out, as in Qt: it is then
      Options.ShowDirsOnly.

    supportedSchemes : Optional[QStringList]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit. May be left out, as in Qt: a new
      'QStringList()' is then passed on.

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QFileDialog::getExistingDirectoryUrl(QWidget *parent, const
    #      QString &caption, const QUrl &dir, Options options, const
    #      QStringList &supportedSchemes)
    if dir is None:
      from ..QtCore import QUrl
      dir = QUrl()
    if supportedSchemes is None:
      supportedSchemes = QStringList()
    address = Rituals.callFrom(
        'QtWidgets',
        'ritual_ZN11QFileDialog23getExistingDirectoryUrlEP7QWidgetRK7QStrin'
        'gRK4QUrl6QFlagsINS_6OptionEERK5QListIS2_E',
        CuteMixin._lentAddressOf(parent), caption, CuteMixin._valueOf(dir),
        options.value, CuteMixin._valueOf(supportedSchemes),
    )
    from ..QtCore import QUrl
    return QUrl._cuteOwning(address)

  @staticmethod
  @overload()
  @overload(QWidget)
  @overload(NoneType)
  @overload(QWidget, str)
  @overload(NoneType, str)
  @overload(QWidget, str, str)
  @overload(NoneType, str, str)
  @overload(QWidget, str, str, str)
  @overload(NoneType, str, str, str)
  @overload(QWidget, str, str, str, QString)
  @overload(QWidget, str, str, str, NoneType)
  @overload(NoneType, str, str, str, QString)
  @overload(NoneType, str, str, str, NoneType)
  @overload(QWidget, str, str, str, QString, Options)
  @overload(QWidget, str, str, str, NoneType, Options)
  @overload(NoneType, str, str, str, QString, Options)
  @overload(NoneType, str, str, str, NoneType, Options)
  def getOpenFileNames(
      parent: Optional[QWidget] = None,
      caption: Optional[str] = None,
      dir: Optional[str] = None,
      filter: Optional[str] = None,
      selectedFilter: Optional[QString] = None,
      options: Options = Options(),
  ) -> QStringList:
    """
    Calls Qt's 'QStringList QFileDialog::getOpenFileNames(QWidget *parent,
    const QString &caption, const QString &dir, const QString &filter,
    QString *selectedFilter, Options options)'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialog.html#getOpenFileNames

    Parameters
    ----------

    parent : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    caption : Optional[str]
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then None, passed on as a null QString, as Qt's
      'QString()' is, which Qt may tell from an empty one.

    dir : Optional[str]
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then None, passed on as a null QString, as Qt's
      'QString()' is, which Qt may tell from an empty one.

    filter : Optional[str]
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then None, passed on as a null QString, as Qt's
      'QString()' is, which Qt may tell from an empty one.

    selectedFilter : Optional[QString]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    options : Options
      Passed on as its number. May be left out, as in Qt: it is then
      Options().

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QFileDialog::getOpenFileNames(QWidget *parent, const
    #      QString &caption, const QString &dir, const QString &filter,
    #      QString *selectedFilter, Options options)
    address = Rituals.callFrom(
        'QtWidgets',
        'ritual_ZN11QFileDialog16getOpenFileNamesEP7QWidgetRK7QStringS4_S4_'
        'PS2_6QFlagsINS_6OptionEE',
        CuteMixin._lentAddressOf(parent), caption, dir, filter,
        CuteMixin._addressOf(selectedFilter), options.value,
    )
    return QStringList._cuteOwning(address)

  @staticmethod
  @overload()
  @overload(QWidget)
  @overload(NoneType)
  @overload(QWidget, str)
  @overload(NoneType, str)
  @overload(QWidget, str, QUrl)
  @overload(NoneType, str, QUrl)
  @overload(QWidget, str, QUrl, str)
  @overload(NoneType, str, QUrl, str)
  @overload(QWidget, str, QUrl, str, QString)
  @overload(QWidget, str, QUrl, str, NoneType)
  @overload(NoneType, str, QUrl, str, QString)
  @overload(NoneType, str, QUrl, str, NoneType)
  @overload(QWidget, str, QUrl, str, QString, Options)
  @overload(QWidget, str, QUrl, str, NoneType, Options)
  @overload(NoneType, str, QUrl, str, QString, Options)
  @overload(NoneType, str, QUrl, str, NoneType, Options)
  @overload(QWidget, str, QUrl, str, QString, Options, QStringList)
  @overload(QWidget, str, QUrl, str, NoneType, Options, QStringList)
  @overload(NoneType, str, QUrl, str, QString, Options, QStringList)
  @overload(NoneType, str, QUrl, str, NoneType, Options, QStringList)
  def getOpenFileUrls(
      parent: Optional[QWidget] = None,
      caption: Optional[str] = None,
      dir: Optional[QUrl] = None,
      filter: Optional[str] = None,
      selectedFilter: Optional[QString] = None,
      options: Options = Options(),
      supportedSchemes: Optional[QStringList] = None,
  ) -> QList[QUrl]:
    """
    Calls Qt's 'QList<QUrl> QFileDialog::getOpenFileUrls(QWidget *parent,
    const QString &caption, const QUrl &dir, const QString &filter, QString
    *selectedFilter, Options options, const QStringList &supportedSchemes)'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialog.html#getOpenFileUrls

    Parameters
    ----------

    parent : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    caption : Optional[str]
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then None, passed on as a null QString, as Qt's
      'QString()' is, which Qt may tell from an empty one.

    dir : Optional[QUrl]
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
      May be left out, as in Qt: a new 'QUrl()' is then passed on.

    filter : Optional[str]
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then None, passed on as a null QString, as Qt's
      'QString()' is, which Qt may tell from an empty one.

    selectedFilter : Optional[QString]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    options : Options
      Passed on as its number. May be left out, as in Qt: it is then
      Options().

    supportedSchemes : Optional[QStringList]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit. May be left out, as in Qt: a new
      'QStringList()' is then passed on.

    Returns
    -------

    QList[QUrl]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QUrl> QFileDialog::getOpenFileUrls(QWidget *parent, const
    #      QString &caption, const QUrl &dir, const QString &filter, QString
    #      *selectedFilter, Options options, const QStringList
    #      &supportedSchemes)
    if dir is None:
      from ..QtCore import QUrl
      dir = QUrl()
    if supportedSchemes is None:
      supportedSchemes = QStringList()
    address = Rituals.callFrom(
        'QtWidgets',
        'ritual_ZN11QFileDialog15getOpenFileUrlsEP7QWidgetRK7QStringRK4QUrl'
        'S4_PS2_6QFlagsINS_6OptionEERK5QListIS2_E',
        CuteMixin._lentAddressOf(parent), caption, CuteMixin._valueOf(dir),
        filter, CuteMixin._addressOf(selectedFilter), options.value,
        CuteMixin._valueOf(supportedSchemes),
    )
    from ..QtCore import QUrl
    return QList[QUrl]._cuteOwning(address)

  @staticmethod
  @overload(QByteArray, str)
  @overload(QByteArray, str, QWidget)
  @overload(QByteArray, str, NoneType)
  def saveFileContent(
      fileContent: QByteArray,
      fileNameHint: str,
      parent: Optional[QWidget] = None,
  ) -> None:
    """
    Calls Qt's 'void QFileDialog::saveFileContent(const QByteArray
    &fileContent, const QString &fileNameHint, QWidget *parent)'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialog.html#saveFileContent

    Parameters
    ----------

    fileContent : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    fileNameHint : str
      Passed on as it is: a QString is made of it for the call.

    parent : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  void QFileDialog::saveFileContent(const QByteArray &fileContent, const
    #      QString &fileNameHint, QWidget *parent)
    Rituals.callFrom(
        'QtWidgets',
        'ritual_ZN11QFileDialog15saveFileContentERK10QByteArrayRK7QStringP7'
        'QWidget',
        CuteMixin._valueOf(fileContent), fileNameHint,
        CuteMixin._lentAddressOf(parent),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QFileDialog'
  #  The signals Qt declares in QFileDialog, by name; 'MetaCute' makes each a
  #  'Signal'.
  __qt_signals__ = (
      'fileSelected', 'filesSelected', 'currentChanged', 'directoryEntered',
      'urlSelected', 'urlsSelected', 'currentUrlChanged',
      'directoryUrlEntered', 'filterSelected',
  )

  #  What C++ makes a QFileDialog of, unasked, where a QFileDialog is taken:
  #  the one argument of each constructor Qt does not declare 'explicit'. A
  #  call given one of these where a QFileDialog is taken makes one of it;
  #  see 'CuteSpace'.
  __implicit_from__ = ('QFileDialogArgs',)

  #  A C++ QFileDialog Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QFileDialog'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QFileDialog::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialog.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QFileDialog::metaObject() const
    address = self.uglySide.call('ritual_ZNK11QFileDialog10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def directory(self) -> QDir:
    """
    Calls Qt's 'QDir QFileDialog::directory() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialog.html#directory

    Returns
    -------

    QDir
      A new cute QDir around the copy Qt gave back. Python owns it.
    """
    #  QDir QFileDialog::directory() const
    address = self.uglySide.call('ritual_ZNK11QFileDialog9directoryEv')
    return QDir._cuteOwning(address)

  def directoryUrl(self) -> QUrl:
    """
    Calls Qt's 'QUrl QFileDialog::directoryUrl() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialog.html#directoryUrl

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QFileDialog::directoryUrl() const
    address = self.uglySide.call('ritual_ZNK11QFileDialog12directoryUrlEv')
    from ..QtCore import QUrl
    return QUrl._cuteOwning(address)

  def selectedFiles(self) -> QStringList:
    """
    Calls Qt's 'QStringList QFileDialog::selectedFiles() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialog.html#selectedFiles

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QFileDialog::selectedFiles() const
    address = self.uglySide.call('ritual_ZNK11QFileDialog13selectedFilesEv')
    return QStringList._cuteOwning(address)

  def selectedUrls(self) -> QList[QUrl]:
    """
    Calls Qt's 'QList<QUrl> QFileDialog::selectedUrls() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialog.html#selectedUrls

    Returns
    -------

    QList[QUrl]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QUrl> QFileDialog::selectedUrls() const
    address = self.uglySide.call('ritual_ZNK11QFileDialog12selectedUrlsEv')
    from ..QtCore import QUrl
    return QList[QUrl]._cuteOwning(address)

  def nameFilters(self) -> QStringList:
    """
    Calls Qt's 'QStringList QFileDialog::nameFilters() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialog.html#nameFilters

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QFileDialog::nameFilters() const
    address = self.uglySide.call('ritual_ZNK11QFileDialog11nameFiltersEv')
    return QStringList._cuteOwning(address)

  def selectedMimeTypeFilter(self) -> str:
    """
    Calls Qt's 'QString QFileDialog::selectedMimeTypeFilter() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfiledialog.html#selectedMimeTypeFilter

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QFileDialog::selectedMimeTypeFilter() const
    return self.uglySide.call(
        'ritual_ZNK11QFileDialog22selectedMimeTypeFilterEv',
    )

  def selectedNameFilter(self) -> str:
    """
    Calls Qt's 'QString QFileDialog::selectedNameFilter() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfiledialog.html#selectedNameFilter

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QFileDialog::selectedNameFilter() const
    return self.uglySide.call(
        'ritual_ZNK11QFileDialog18selectedNameFilterEv',
    )

  def mimeTypeFilters(self) -> QStringList:
    """
    Calls Qt's 'QStringList QFileDialog::mimeTypeFilters() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialog.html#mimeTypeFilters

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QFileDialog::mimeTypeFilters() const
    address = self.uglySide.call(
        'ritual_ZNK11QFileDialog15mimeTypeFiltersEv',
    )
    return QStringList._cuteOwning(address)

  def filter(self) -> QDir.Filters:
    """
    Calls Qt's 'QDir::Filters QFileDialog::filter() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialog.html#filter

    Returns
    -------

    QDir.Filters
      The value standing for the combination Qt gave back.
    """
    #  QDir::Filters QFileDialog::filter() const
    return QDir.Filters(self.uglySide.call(
        'ritual_ZNK11QFileDialog6filterEv',
    ))

  def viewMode(self) -> ViewMode:
    """
    Calls Qt's 'ViewMode QFileDialog::viewMode() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialog.html#viewMode

    Returns
    -------

    ViewMode
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'ViewMode(number)' gives.
    """
    #  ViewMode QFileDialog::viewMode() const
    return QFileDialog.ViewMode(self.uglySide.call(
        'ritual_ZNK11QFileDialog8viewModeEv',
    ))

  def fileMode(self) -> FileMode:
    """
    Calls Qt's 'FileMode QFileDialog::fileMode() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialog.html#fileMode

    Returns
    -------

    FileMode
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'FileMode(number)' gives.
    """
    #  FileMode QFileDialog::fileMode() const
    return QFileDialog.FileMode(self.uglySide.call(
        'ritual_ZNK11QFileDialog8fileModeEv',
    ))

  def acceptMode(self) -> AcceptMode:
    """
    Calls Qt's 'AcceptMode QFileDialog::acceptMode() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialog.html#acceptMode

    Returns
    -------

    AcceptMode
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'AcceptMode(number)'
      gives.
    """
    #  AcceptMode QFileDialog::acceptMode() const
    return QFileDialog.AcceptMode(self.uglySide.call(
        'ritual_ZNK11QFileDialog10acceptModeEv',
    ))

  def sidebarUrls(self) -> QList[QUrl]:
    """
    Calls Qt's 'QList<QUrl> QFileDialog::sidebarUrls() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialog.html#sidebarUrls

    Returns
    -------

    QList[QUrl]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QUrl> QFileDialog::sidebarUrls() const
    address = self.uglySide.call('ritual_ZNK11QFileDialog11sidebarUrlsEv')
    from ..QtCore import QUrl
    return QList[QUrl]._cuteOwning(address)

  def saveState(self) -> QByteArray:
    """
    Calls Qt's 'QByteArray QFileDialog::saveState() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialog.html#saveState

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QFileDialog::saveState() const
    address = self.uglySide.call('ritual_ZNK11QFileDialog9saveStateEv')
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  def defaultSuffix(self) -> str:
    """
    Calls Qt's 'QString QFileDialog::defaultSuffix() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialog.html#defaultSuffix

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QFileDialog::defaultSuffix() const
    return self.uglySide.call('ritual_ZNK11QFileDialog13defaultSuffixEv')

  def history(self) -> QStringList:
    """
    Calls Qt's 'QStringList QFileDialog::history() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialog.html#history

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QFileDialog::history() const
    address = self.uglySide.call('ritual_ZNK11QFileDialog7historyEv')
    return QStringList._cuteOwning(address)

  def itemDelegate(self) -> Optional[QAbstractItemDelegate]:
    """
    Calls Qt's 'QAbstractItemDelegate *QFileDialog::itemDelegate() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialog.html#itemDelegate

    Returns
    -------

    Optional[QAbstractItemDelegate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstractItemDelegate *QFileDialog::itemDelegate() const
    address = self.uglySide.call('ritual_ZNK11QFileDialog12itemDelegateEv')
    from . import QAbstractItemDelegate
    return QAbstractItemDelegate._cuteAt(address)

  def iconProvider(self) -> Optional[QAbstractFileIconProvider]:
    """
    Calls Qt's 'QAbstractFileIconProvider *QFileDialog::iconProvider()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialog.html#iconProvider

    Returns
    -------

    Optional[QAbstractFileIconProvider]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstractFileIconProvider *QFileDialog::iconProvider() const
    from ..QtGui import QAbstractFileIconProvider
    return self._cuteOfOwn(
        QAbstractFileIconProvider, 'ritual_ZNK11QFileDialog12iconProviderEv')

  @overload(DialogLabel)
  def labelText(self, label: DialogLabel) -> str:
    """
    Calls Qt's 'QString QFileDialog::labelText(DialogLabel label) const'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialog.html#labelText

    Parameters
    ----------

    label : DialogLabel
      Passed on as its number.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QFileDialog::labelText(DialogLabel label) const
    return self.uglySide.call(
        'ritual_ZNK11QFileDialog9labelTextENS_11DialogLabelE', label.value,
    )

  def supportedSchemes(self) -> QStringList:
    """
    Calls Qt's 'QStringList QFileDialog::supportedSchemes() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialog.html#supportedSchemes

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QFileDialog::supportedSchemes() const
    address = self.uglySide.call(
        'ritual_ZNK11QFileDialog16supportedSchemesEv',
    )
    return QStringList._cuteOwning(address)

  def proxyModel(self) -> Optional[QAbstractProxyModel]:
    """
    Calls Qt's 'QAbstractProxyModel *QFileDialog::proxyModel() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialog.html#proxyModel

    Returns
    -------

    Optional[QAbstractProxyModel]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstractProxyModel *QFileDialog::proxyModel() const
    address = self.uglySide.call('ritual_ZNK11QFileDialog10proxyModelEv')
    from ..QtCore import QAbstractProxyModel
    return QAbstractProxyModel._cuteAt(address)

  @overload(Option)
  def testOption(self, option: Option) -> bool:
    """
    Calls Qt's 'bool QFileDialog::testOption(Option option) const'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialog.html#testOption

    Parameters
    ----------

    option : Option
      Passed on as its number.
    """
    #  bool QFileDialog::testOption(Option option) const
    return self.uglySide.call(
        'ritual_ZNK11QFileDialog10testOptionENS_6OptionE', option.value,
    )

  def options(self) -> Options:
    """
    Calls Qt's 'Options QFileDialog::options() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialog.html#options

    Returns
    -------

    Options
      The value standing for the combination Qt gave back.
    """
    #  Options QFileDialog::options() const
    return QFileDialog.Options(self.uglySide.call(
        'ritual_ZNK11QFileDialog7optionsEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str)
  def setDirectory(self, directory: str) -> None:
    """
    Calls Qt's 'void QFileDialog::setDirectory(const QString &directory)'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialog.html#setDirectory

    Parameters
    ----------

    directory : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QFileDialog::setDirectory(const QString &directory)
    self.uglySide.call(
        'ritual_ZN11QFileDialog12setDirectoryERK7QString', directory,
    )

  @overload(QDir)
  def setDirectory(self, directory: QDir) -> None:
    """
    Calls Qt's 'void QFileDialog::setDirectory(const QDir &directory)'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialog.html#setDirectory

    Parameters
    ----------

    directory : QDir
      Passed on as a value: Qt reads the C++ QDir, which stays Python's own.
    """
    #  void QFileDialog::setDirectory(const QDir &directory)
    self.uglySide.call(
        'ritual_ZN11QFileDialog12setDirectoryERK4QDir',
        self._valueOf(directory),
    )

  @overload(QUrl)
  def setDirectoryUrl(self, directory: QUrl) -> None:
    """
    Calls Qt's 'void QFileDialog::setDirectoryUrl(const QUrl &directory)'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialog.html#setDirectoryUrl

    Parameters
    ----------

    directory : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  void QFileDialog::setDirectoryUrl(const QUrl &directory)
    self.uglySide.call(
        'ritual_ZN11QFileDialog15setDirectoryUrlERK4QUrl',
        self._valueOf(directory),
    )

  @overload(str)
  def setNameFilter(self, filter: str) -> None:
    """
    Calls Qt's 'void QFileDialog::setNameFilter(const QString &filter)'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialog.html#setNameFilter

    Parameters
    ----------

    filter : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QFileDialog::setNameFilter(const QString &filter)
    self.uglySide.call(
        'ritual_ZN11QFileDialog13setNameFilterERK7QString', filter,
    )

  @overload(QStringList)
  def setNameFilters(self, filters: QStringList) -> None:
    """
    Calls Qt's 'void QFileDialog::setNameFilters(const QStringList
    &filters)'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialog.html#setNameFilters

    Parameters
    ----------

    filters : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QFileDialog::setNameFilters(const QStringList &filters)
    self.uglySide.call(
        'ritual_ZN11QFileDialog14setNameFiltersERK5QListI7QStringE',
        self._valueOf(filters),
    )

  @overload(QStringList)
  def setMimeTypeFilters(self, filters: QStringList) -> None:
    """
    Calls Qt's 'void QFileDialog::setMimeTypeFilters(const QStringList
    &filters)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfiledialog.html#setMimeTypeFilters

    Parameters
    ----------

    filters : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QFileDialog::setMimeTypeFilters(const QStringList &filters)
    self.uglySide.call(
        'ritual_ZN11QFileDialog18setMimeTypeFiltersERK5QListI7QStringE',
        self._valueOf(filters),
    )

  @overload(QDir.Filters)
  def setFilter(self, filters: QDir.Filters) -> None:
    """
    Calls Qt's 'void QFileDialog::setFilter(QDir::Filters filters)'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialog.html#setFilter

    Parameters
    ----------

    filters : QDir.Filters
      Passed on as its number.
    """
    #  void QFileDialog::setFilter(QDir::Filters filters)
    self.uglySide.call(
        'ritual_ZN11QFileDialog9setFilterE6QFlagsIN4QDir6FilterEE',
        filters.value,
    )

  @overload(ViewMode)
  def setViewMode(self, mode: ViewMode) -> None:
    """
    Calls Qt's 'void QFileDialog::setViewMode(ViewMode mode)'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialog.html#setViewMode

    Parameters
    ----------

    mode : ViewMode
      Passed on as its number.
    """
    #  void QFileDialog::setViewMode(ViewMode mode)
    self.uglySide.call(
        'ritual_ZN11QFileDialog11setViewModeENS_8ViewModeE', mode.value,
    )

  @overload(FileMode)
  def setFileMode(self, mode: FileMode) -> None:
    """
    Calls Qt's 'void QFileDialog::setFileMode(FileMode mode)'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialog.html#setFileMode

    Parameters
    ----------

    mode : FileMode
      Passed on as its number.
    """
    #  void QFileDialog::setFileMode(FileMode mode)
    self.uglySide.call(
        'ritual_ZN11QFileDialog11setFileModeENS_8FileModeE', mode.value,
    )

  @overload(AcceptMode)
  def setAcceptMode(self, mode: AcceptMode) -> None:
    """
    Calls Qt's 'void QFileDialog::setAcceptMode(AcceptMode mode)'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialog.html#setAcceptMode

    Parameters
    ----------

    mode : AcceptMode
      Passed on as its number.
    """
    #  void QFileDialog::setAcceptMode(AcceptMode mode)
    self.uglySide.call(
        'ritual_ZN11QFileDialog13setAcceptModeENS_10AcceptModeE', mode.value,
    )

  @overload(QList[QUrl])
  def setSidebarUrls(self, urls: QList[QUrl]) -> None:
    """
    Calls Qt's 'void QFileDialog::setSidebarUrls(const QList<QUrl> &urls)'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialog.html#setSidebarUrls

    Parameters
    ----------

    urls : QList[QUrl]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QFileDialog::setSidebarUrls(const QList<QUrl> &urls)
    self.uglySide.call(
        'ritual_ZN11QFileDialog14setSidebarUrlsERK5QListI4QUrlE',
        self._valueOf(urls),
    )

  @overload(str)
  def setDefaultSuffix(self, suffix: str) -> None:
    """
    Calls Qt's 'void QFileDialog::setDefaultSuffix(const QString &suffix)'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialog.html#setDefaultSuffix

    Parameters
    ----------

    suffix : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QFileDialog::setDefaultSuffix(const QString &suffix)
    self.uglySide.call(
        'ritual_ZN11QFileDialog16setDefaultSuffixERK7QString', suffix,
    )

  @overload(QStringList)
  def setHistory(self, paths: QStringList) -> None:
    """
    Calls Qt's 'void QFileDialog::setHistory(const QStringList &paths)'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialog.html#setHistory

    Parameters
    ----------

    paths : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QFileDialog::setHistory(const QStringList &paths)
    self.uglySide.call(
        'ritual_ZN11QFileDialog10setHistoryERK5QListI7QStringE',
        self._valueOf(paths),
    )

  @overload(QAbstractItemDelegate)
  @overload(NoneType)
  def setItemDelegate(
      self,
      delegate: Optional[QAbstractItemDelegate],
  ) -> None:
    """
    Calls Qt's 'void QFileDialog::setItemDelegate(QAbstractItemDelegate
    *delegate)'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialog.html#setItemDelegate

    Parameters
    ----------

    delegate : Optional[QAbstractItemDelegate]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QFileDialog::setItemDelegate(QAbstractItemDelegate *delegate)
    self.uglySide.call(
        'ritual_ZN11QFileDialog15setItemDelegateEP21QAbstractItemDelegate',
        self._addressOf(delegate),
    )

  @overload(QAbstractFileIconProvider)
  @overload(NoneType)
  def setIconProvider(
      self,
      provider: Optional[QAbstractFileIconProvider],
  ) -> None:
    """
    Calls Qt's 'void QFileDialog::setIconProvider(QAbstractFileIconProvider
    *provider)'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialog.html#setIconProvider

    Parameters
    ----------

    provider : Optional[QAbstractFileIconProvider]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Raises
    ------

    ValueError
      It is the one Qt made for another QFileDialog, and goes with that (the
      ledger's P272).
    """
    if provider is not None and not provider.uglySide.isOurs() and (
        provider is not QFileDialog.iconProvider(self)):
      infoSpec = """This %s is one that Qt made for another %s, and goes with
      that: make one, as 'QFileIconProvider()'."""
      info = infoSpec % (type(provider).__name__, type(self).__name__)
      raise ValueError(' '.join(info.split()))
    #  void QFileDialog::setIconProvider(QAbstractFileIconProvider *provider)
    self.uglySide.call(
        'ritual_ZN11QFileDialog15setIconProviderEP25QAbstractFileIconProvid'
        'er',
        self._addressOf(provider),
    )

  @overload(DialogLabel, str)
  def setLabelText(self, label: DialogLabel, text: str) -> None:
    """
    Calls Qt's 'void QFileDialog::setLabelText(DialogLabel label, const
    QString &text)'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialog.html#setLabelText

    Parameters
    ----------

    label : DialogLabel
      Passed on as its number.

    text : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QFileDialog::setLabelText(DialogLabel label, const QString &text)
    self.uglySide.call(
        'ritual_ZN11QFileDialog12setLabelTextENS_11DialogLabelERK7QString',
        label.value, text,
    )

  @overload(QStringList)
  def setSupportedSchemes(self, schemes: QStringList) -> None:
    """
    Calls Qt's 'void QFileDialog::setSupportedSchemes(const QStringList
    &schemes)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfiledialog.html#setSupportedSchemes

    Parameters
    ----------

    schemes : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QFileDialog::setSupportedSchemes(const QStringList &schemes)
    self.uglySide.call(
        'ritual_ZN11QFileDialog19setSupportedSchemesERK5QListI7QStringE',
        self._valueOf(schemes),
    )

  @overload(QAbstractProxyModel)
  @overload(NoneType)
  def setProxyModel(self, model: Optional[QAbstractProxyModel]) -> None:
    """
    Calls Qt's 'void QFileDialog::setProxyModel(QAbstractProxyModel *model)'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialog.html#setProxyModel

    Parameters
    ----------

    model : Optional[QAbstractProxyModel]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QFileDialog::setProxyModel(QAbstractProxyModel *model)
    self.uglySide.call(
        'ritual_ZN11QFileDialog13setProxyModelEP19QAbstractProxyModel',
        self._addressOf(model),
    )

  @overload(Option)
  @overload(Option, bool)
  def setOption(self, option: Option, on: bool = True) -> None:
    """
    Calls Qt's 'void QFileDialog::setOption(Option option, bool on)'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialog.html#setOption

    Parameters
    ----------

    option : Option
      Passed on as its number.

    on : bool
      Passed on as it is. May be left out, as in Qt: it is then True.
    """
    #  void QFileDialog::setOption(Option option, bool on)
    self.uglySide.call(
        'ritual_ZN11QFileDialog9setOptionENS_6OptionEb', option.value, on,
    )

  @overload(Options)
  def setOptions(self, options: Options) -> None:
    """
    Calls Qt's 'void QFileDialog::setOptions(Options options)'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialog.html#setOptions

    Parameters
    ----------

    options : Options
      Passed on as its number.
    """
    #  void QFileDialog::setOptions(Options options)
    self.uglySide.call(
        'ritual_ZN11QFileDialog10setOptionsE6QFlagsINS_6OptionEE',
        options.value,
    )

  @overload(bool)
  def setVisible(self, visible: bool) -> None:
    """
    Calls Qt's 'void QFileDialog::setVisible(bool visible)'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialog.html#setVisible

    Parameters
    ----------

    visible : bool
      Passed on as it is.
    """
    #  void QFileDialog::setVisible(bool visible)
    ritual = 'ritual_ZN11QFileDialog10setVisibleEb'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN11QFileDialog10setVisibleEb'
    self.uglySide.call(ritual, visible)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QWidget, Qt.WindowFlags)
  @overload(NoneType, Qt.WindowFlags)
  def __init__(self, parent: Optional[QWidget], f: Qt.WindowFlags) -> None:
    """
    Calls Qt's 'QFileDialog::QFileDialog(QWidget *parent, Qt::WindowFlags f)'
    at once: Qt watches the object from then on.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialog.html#QFileDialog

    Parameters
    ----------

    parent : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    f : Qt.WindowFlags
      Passed on as its number.
    """
    #  QFileDialog::QFileDialog(QWidget *parent, Qt::WindowFlags f)
    self._noteCreation(QFileDialog, lambda: Rituals.callFrom(
        'QtWidgets',
        'ritual_ZN11QFileDialogC1EP7QWidget6QFlagsIN2Qt10WindowTypeEE',
        self._addressOf(parent), f.value,
    ))

  @overload()
  @overload(QWidget)
  @overload(NoneType)
  @overload(QWidget, str)
  @overload(NoneType, str)
  @overload(QWidget, str, str)
  @overload(NoneType, str, str)
  @overload(QWidget, str, str, str)
  @overload(NoneType, str, str, str)
  def __init__(
      self,
      parent: Optional[QWidget] = None,
      caption: Optional[str] = None,
      directory: Optional[str] = None,
      filter: Optional[str] = None,
  ) -> None:
    """
    Calls Qt's 'QFileDialog::QFileDialog(QWidget *parent, const QString
    &caption, const QString &directory, const QString &filter)' at once: Qt
    watches the object from then on.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialog.html#QFileDialog

    Parameters
    ----------

    parent : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    caption : Optional[str]
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then None, passed on as a null QString, as Qt's
      'QString()' is, which Qt may tell from an empty one.

    directory : Optional[str]
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then None, passed on as a null QString, as Qt's
      'QString()' is, which Qt may tell from an empty one.

    filter : Optional[str]
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then None, passed on as a null QString, as Qt's
      'QString()' is, which Qt may tell from an empty one.
    """
    #  QFileDialog::QFileDialog(QWidget *parent, const QString &caption,
    #      const QString &directory, const QString &filter)
    self._noteCreation(QFileDialog, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN11QFileDialogC1EP7QWidgetRK7QStringS4_S4_',
        self._addressOf(parent), caption, directory, filter,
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

  @overload(str)
  def selectFile(self, filename: str) -> None:
    """
    Calls Qt's 'void QFileDialog::selectFile(const QString &filename)'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialog.html#selectFile

    Parameters
    ----------

    filename : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QFileDialog::selectFile(const QString &filename)
    self.uglySide.call(
        'ritual_ZN11QFileDialog10selectFileERK7QString', filename,
    )

  @overload(QUrl)
  def selectUrl(self, url: QUrl) -> None:
    """
    Calls Qt's 'void QFileDialog::selectUrl(const QUrl &url)'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialog.html#selectUrl

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  void QFileDialog::selectUrl(const QUrl &url)
    self.uglySide.call(
        'ritual_ZN11QFileDialog9selectUrlERK4QUrl', self._valueOf(url),
    )

  @overload(str)
  def selectNameFilter(self, filter: str) -> None:
    """
    Calls Qt's 'void QFileDialog::selectNameFilter(const QString &filter)'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialog.html#selectNameFilter

    Parameters
    ----------

    filter : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QFileDialog::selectNameFilter(const QString &filter)
    self.uglySide.call(
        'ritual_ZN11QFileDialog16selectNameFilterERK7QString', filter,
    )

  @overload(str)
  def selectMimeTypeFilter(self, filter: str) -> None:
    """
    Calls Qt's 'void QFileDialog::selectMimeTypeFilter(const QString
    &filter)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfiledialog.html#selectMimeTypeFilter

    Parameters
    ----------

    filter : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QFileDialog::selectMimeTypeFilter(const QString &filter)
    self.uglySide.call(
        'ritual_ZN11QFileDialog20selectMimeTypeFilterERK7QString', filter,
    )

  @overload(QByteArray)
  def restoreState(self, state: QByteArray) -> bool:
    """
    Calls Qt's 'bool QFileDialog::restoreState(const QByteArray &state)'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialog.html#restoreState

    Parameters
    ----------

    state : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  bool QFileDialog::restoreState(const QByteArray &state)
    return self.uglySide.call(
        'ritual_ZN11QFileDialog12restoreStateERK10QByteArray',
        self._valueOf(state),
    )

  @overload(QObject, str)
  @overload(QObject, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  def open(self, receiver: Optional[QObject], member: Optional[str]) -> None:
    """
    Calls Qt's 'void QFileDialog::open(QObject *receiver, const char
    *member)'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialog.html#open

    Parameters
    ----------

    receiver : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    member : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.
    """
    #  void QFileDialog::open(QObject *receiver, const char *member)
    self.uglySide.call(
        'ritual_ZN11QFileDialog4openEP7QObjectPKc',
        self._addressOf(receiver), self._bytesOf(member),
    )

  @overload()
  def open(self) -> None:
    """
    Calls Qt's 'void QDialog::open()', which QFileDialog takes on by 'using
    QDialog::open': shows the dialog in front of the window it belongs to,
    and returns at once. The signals 'accepted', 'rejected' and 'finished'
    tell the rest.
    """
    #  void QDialog::open()
    super().open()

  @overload(str)
  def fileSelected(self, file: str) -> None:
    """
    Calls Qt's 'void QFileDialog::fileSelected(const QString &file)'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialog.html#fileSelected

    Parameters
    ----------

    file : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QFileDialog::fileSelected(const QString &file)
    self.uglySide.call(
        'ritual_ZN11QFileDialog12fileSelectedERK7QString', file,
    )

  @overload(QStringList)
  def filesSelected(self, files: QStringList) -> None:
    """
    Calls Qt's 'void QFileDialog::filesSelected(const QStringList &files)'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialog.html#filesSelected

    Parameters
    ----------

    files : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QFileDialog::filesSelected(const QStringList &files)
    self.uglySide.call(
        'ritual_ZN11QFileDialog13filesSelectedERK5QListI7QStringE',
        self._valueOf(files),
    )

  @overload(str)
  def currentChanged(self, path: str) -> None:
    """
    Calls Qt's 'void QFileDialog::currentChanged(const QString &path)'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialog.html#currentChanged

    Parameters
    ----------

    path : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QFileDialog::currentChanged(const QString &path)
    self.uglySide.call(
        'ritual_ZN11QFileDialog14currentChangedERK7QString', path,
    )

  @overload(str)
  def directoryEntered(self, directory: str) -> None:
    """
    Calls Qt's 'void QFileDialog::directoryEntered(const QString
    &directory)'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialog.html#directoryEntered

    Parameters
    ----------

    directory : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QFileDialog::directoryEntered(const QString &directory)
    self.uglySide.call(
        'ritual_ZN11QFileDialog16directoryEnteredERK7QString', directory,
    )

  @overload(QUrl)
  def urlSelected(self, url: QUrl) -> None:
    """
    Calls Qt's 'void QFileDialog::urlSelected(const QUrl &url)'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialog.html#urlSelected

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  void QFileDialog::urlSelected(const QUrl &url)
    self.uglySide.call(
        'ritual_ZN11QFileDialog11urlSelectedERK4QUrl', self._valueOf(url),
    )

  @overload(QList[QUrl])
  def urlsSelected(self, urls: QList[QUrl]) -> None:
    """
    Calls Qt's 'void QFileDialog::urlsSelected(const QList<QUrl> &urls)'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialog.html#urlsSelected

    Parameters
    ----------

    urls : QList[QUrl]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QFileDialog::urlsSelected(const QList<QUrl> &urls)
    self.uglySide.call(
        'ritual_ZN11QFileDialog12urlsSelectedERK5QListI4QUrlE',
        self._valueOf(urls),
    )

  @overload(QUrl)
  def currentUrlChanged(self, url: QUrl) -> None:
    """
    Calls Qt's 'void QFileDialog::currentUrlChanged(const QUrl &url)'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialog.html#currentUrlChanged

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  void QFileDialog::currentUrlChanged(const QUrl &url)
    self.uglySide.call(
        'ritual_ZN11QFileDialog17currentUrlChangedERK4QUrl',
        self._valueOf(url),
    )

  @overload(QUrl)
  def directoryUrlEntered(self, directory: QUrl) -> None:
    """
    Calls Qt's 'void QFileDialog::directoryUrlEntered(const QUrl
    &directory)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfiledialog.html#directoryUrlEntered

    Parameters
    ----------

    directory : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  void QFileDialog::directoryUrlEntered(const QUrl &directory)
    self.uglySide.call(
        'ritual_ZN11QFileDialog19directoryUrlEnteredERK4QUrl',
        self._valueOf(directory),
    )

  @overload(str)
  def filterSelected(self, filter: str) -> None:
    """
    Calls Qt's 'void QFileDialog::filterSelected(const QString &filter)'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialog.html#filterSelected

    Parameters
    ----------

    filter : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QFileDialog::filterSelected(const QString &filter)
    self.uglySide.call(
        'ritual_ZN11QFileDialog14filterSelectedERK7QString', filter,
    )

  @overload(int)
  def done(self, result: int) -> None:
    """
    Calls Qt's 'void QFileDialog::done(int result)'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialog.html#done

    Parameters
    ----------

    result : int
      Passed on as it is.
    """
    #  void QFileDialog::done(int result)
    ritual = 'ritual_ZN11QFileDialog4doneEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN11QFileDialog4doneEi'
    self.uglySide.call(ritual, result)

  def accept(self) -> None:
    """
    Calls Qt's 'void QFileDialog::accept()'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialog.html#accept
    """
    #  void QFileDialog::accept()
    ritual = 'ritual_ZN11QFileDialog6acceptEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN11QFileDialog6acceptEv'
    self.uglySide.call(ritual)

  @overload(QEvent)
  def changeEvent(self, e: QEvent) -> None:
    """
    Calls Qt's 'void QFileDialog::changeEvent(QEvent *e)'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialog.html#changeEvent

    Parameters
    ----------

    e : QEvent
      Passed on as the address of its C++ object.
    """
    #  void QFileDialog::changeEvent(QEvent *e)
    ritual = 'ritual_ZN11QFileDialog11changeEventEP6QEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN11QFileDialog11changeEventEP6QEvent'
    self.uglySide.call(ritual, self._addressOf(e))

  @staticmethod
  @overload(str, object)
  @overload(str, object, QWidget)
  @overload(str, object, NoneType)
  def getOpenFileContent(
      nameFilter: str,
      fileContentsReady: Callable,
      parent: Optional[QWidget] = None,
  ) -> None:
    """
    Opens a dialog asking for a file to open, and hands a function of
    Python the name and the content of the file chosen, as Qt's 'void
    QFileDialog::getOpenFileContent(const QString &nameFilter, const
    std::function<void (const QString &, const QByteArray &)>
    &fileContentsReady, QWidget *parent)' does with a function of C++:
    'QFileDialog.getOpenFileContent("Images (*.png)", ready)'. Written by
    hand: a ritual written by hand runs Qt's function with a functor of
    C++ that calls the function of Python.

    Qt returns at once: the dialog is opened with 'open', and the
    function is called once a file is chosen, with the name, a str, and
    Python's own copy of the content, a QByteArray, empty where Qt could
    not read the file. Nothing is called where the dialog is closed
    without a file. What the function raises is kept by
    'Rituals.keepException' and raised where Python next comes back from
    Qt; while an exception is kept, the function is not called. Qt keeps
    the function with the dialog, which it removes as it closes, and
    Python holds it exactly as long.

    Qt's own words:
    https://doc.qt.io/qt-6/qfiledialog.html#getOpenFileContent

    Parameters
    ----------

    nameFilter : str
      Passed on as it is: a QString is made of it for the call.

    fileContentsReady : Callable
      Called with the name and the content of the file chosen.

    parent : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    Raises
    ------

    TypeException
      'fileContentsReady' cannot be called. Qt calls it without asking,
      so None is refused too, where C++ would end the program
      ('std::bad_function_call').

    TypeError
      'fileContentsReady' cannot be called with two arguments, which the
      C++ compiler refuses. Nothing reaches C++ then.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in for it.
    import ctypes
    import inspect
    import itertools
    from collections.abc import Callable
    from worktoy.waitaminute import TypeException
    if not callable(fileContentsReady):
      raise TypeException('fileContentsReady', fileContentsReady, Callable)
    try:
      signature = inspect.signature(fileContentsReady)
    except (TypeError, ValueError):
      #  A callable Python cannot read the parameters of is taken as it is.
      signature = None
    if signature is not None:
      try:
        signature.bind('', None)
      except TypeError as typeError:
        infoSpec = """Qt's 'QFileDialog::getOpenFileContent' takes a
        function it calls with the name and the content of a file, and %r
        cannot be called so: %s."""
        info = infoSpec % (fileContentsReady, typeError)
        raise TypeError(' '.join(info.split())) from typeError
    state = globals().get('__file_content_functions__', None)
    if state is None:
      #  Made once and kept by the module, as C++ holds only addresses:
      #  the function of each call by its key, the two functions of C
      #  every such functor calls, and the next key.
      waiting = dict()

      def call(key: int, fileName: int, content: int) -> None:
        """Hands a function of Python the file chosen, for Qt."""
        from ..QtCore import QByteArray
        try:
          if Rituals.hasKeptException():
            #  No copy either: removing one would raise the exception.
            return
          #  QByteArray::QByteArray(const QByteArray &other)
          given = QByteArray._cuteOwning(Rituals.callFrom(
              'QtCore', 'ritual_ZN10QByteArrayC1ERKS_', content))
          waiting[key](Rituals.takeText(fileName), given)
        except BaseException as exception:
          Rituals.keepException(exception)

      def drop(key: int) -> None:
        """Lets go of the function of a dialog Qt removes."""
        waiting.pop(key, None)

      callShape = ctypes.CFUNCTYPE(
          None, ctypes.c_void_p, ctypes.c_void_p, ctypes.c_void_p)
      dropShape = ctypes.CFUNCTYPE(None, ctypes.c_void_p)
      state = (
          waiting, callShape(call), dropShape(drop), itertools.count(1))
      #  Of two threads asking at once, the second takes what the first
      #  made.
      state = globals().setdefault('__file_content_functions__', state)
    #  Asked before the function is held: asking runs a ritual, which
    #  raises 'RuntimeError' for a parent Qt removed, or an exception
    #  kept, and Qt then takes nothing.
    parentAddress = CuteMixin._lentAddressOf(parent)
    waiting, call, drop, keys = state
    key = next(keys)
    waiting[key] = fileContentsReady
    try:
      #  void QFileDialog::getOpenFileContent(const QString &nameFilter,
      #      const std::function<void (const QString &, const QByteArray &)>
      #      &fileContentsReady, QWidget *parent)
      Rituals.callFrom(
          'QtWidgets', 'ritual_cute_file_dialog_get_open_file_content',
          nameFilter, ctypes.cast(call, ctypes.c_void_p).value,
          ctypes.cast(drop, ctypes.c_void_p).value, key, parentAddress)
    except NotImplementedError:
      #  No ritual here: Qt took nothing, and never lets go of it.
      waiting.pop(key, None)
      raise
