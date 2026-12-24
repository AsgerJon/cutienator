"""
Qt's function 'qmlRegisterType', which belongs to no class.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-16, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from worktoy.dispatch import overload
from worktoy.mcls import BaseObject

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QUrl
from ._python_types import PythonTypes


class _Function(BaseObject, metaclass=MetaCute):
  """What stands behind the function of this file: each form of it takes the
  arguments it names."""

  @staticmethod
  @overload(QUrl, str, int, int, str)
  def qmlRegisterType(
      url: QUrl,
      uri: str,
      versionMajor: int,
      versionMinor: int,
      qmlName: str,
  ) -> int:
    """
    Calls Qt's 'int qmlRegisterType(const QUrl &url, const char *uri, int
    versionMajor, int versionMinor, const char *qmlName)': has a file of QML
    be a type of a module.

    The module is there for every engine from then on: 'import Own.Things
    1.0' in QML.

    Qt's own words:
    https://doc.qt.io/qt-6/qqml-h.html#qmlRegisterType

    Parameters
    ----------

    url : QUrl
      Where the file is, whole: 'QUrl.fromLocalFile(path)'. Passed on as a
      value: Qt reads the C++ QUrl, which stays Python's own.

    uri : str
      The name of the module, as 'Own.Things'. Passed on as the bytes of the
      text.

    versionMajor : int
      The first number of its version. Passed on as it is.

    versionMinor : int
      The second number of its version. Passed on as it is.

    qmlName : str
      The name in QML, with a capital letter first. Passed on as the bytes of
      the text.

    Returns
    -------

    int
      The number of the type.

    Raises
    ------

    ValueError
      The address of the file is not whole, the name begins with no capital
      letter, so that no QML text could use it, or Qt refuses the two.
    """
    #  int qmlRegisterType(const QUrl &url, const char *uri, int
    #      versionMajor, int versionMinor, const char *qmlName)
    if url.isRelative():
      raise ValueError(
          "'qmlRegisterType' takes a whole address, as "
          "'QUrl.fromLocalFile(path)' gives it.")
    PythonTypes.checkName(versionMajor, versionMinor, qmlName)
    number = Rituals.callFrom(
        'QtQml', 'ritual_cute_qml_register_type',
        CuteMixin._valueOf(url), CuteMixin._bytesOf(uri), versionMajor,
        versionMinor, CuteMixin._bytesOf(qmlName))
    if number < 0:
      raise ValueError('Qt takes no type %r of %r.' % (qmlName, uri))
    return number

  @staticmethod
  @overload(type, str, int, int, str)
  def qmlRegisterType(
      type_: type,
      uri: str,
      versionMajor: int,
      versionMinor: int,
      qmlName: str,
  ) -> int:
    """
    Does what Qt's 'int qmlRegisterType<T>(const char *uri, int versionMajor,
    int versionMinor, const char *qmlName)' does for a class of C++: has a
    class of the program be a type of a module, which QML makes objects of.

        class Page(QObject):
          titleChanged = Signal()

          def __init__(self, parent: QObject = None) -> None:
            super().__init__(parent)
            self._title = ''

          @Property(str, notify=titleChanged)
          def title(self) -> str:
            return self._title

          @title.setter
          def title(self, title: str) -> None:
            self._title = title
            self.titleChanged.emit()

        qmlRegisterType(Page, 'Own', 1, 0, 'Page')

    and in QML:

        import Own 1.0
        Page { title: "x"; onTitleChanged: console.log(title) }

    What to expect
    --------------

    - QML makes an object by calling the class with nothing, 'Page()', and
      gives it its parent itself, after '__init__'.
    - The object is QML's, which removes it. Python has its cute object for
      as long as the C++ object lives, whether a name of the program holds it
      or not.
    - What '__init__' raises is raised where Python was, as at
      'QQmlComponent.create()'. QML has an object all the same: where the
      '__init__' of Qt's class had not run yet, one that answers for nothing
      of the program's.
    - The class is built on QObject or QTimer; on QAbstractItemModel or a
      model of Qt, as QStandardItemModel, QFileSystemModel or QSqlTableModel;
      on QQuickItem or an item built on it, QQuickWindow or QQuickView; on an
      animation, a validator, a socket or a server of Qt; on QThread,
      QProcess, QSettings, QAction, QUndoStack, QMediaPlayer, QCamera, a node
      of Qt 3D, QWidget, QLineEdit, QLabel or QPushButton, and a few more;
      or on another class of the program that is. Any other class of Qt has
      no ritual for it yet (NotImplementedError); see the ledger's P288.
    - The enumerating classes written in its body are known by their members,
      as 'Page.Kind.Two' and 'Page.Two'; see 'CuteNum'.
    - One built on QQmlParserStatus as well, 'class Page(QObject,
      QQmlParserStatus)', has QML call its 'classBegin' before it sets
      anything and its 'componentComplete' after everything; one on
      QQmlPropertyValueSource has its 'setTarget' called for 'Dice on
      width {}'. As in C++, only an object QML makes has them called.
    - One with a function 'qmlAttachedProperties' has attached properties,
      which QML sets on any object, as 'Page.level: 5', in an object of the
      class its return hint names:

        class PageAttached(QObject):
          ...                       # with a Property 'level'

        class Page(QObject):

          @staticmethod
          def qmlAttachedProperties(object: QObject) -> PageAttached:
            return PageAttached(object)

      QML asks for one object for each, once, and uses it for as long as
      that one lives: it has to have 'object' as its parent, is no widget and
      no window, which a layout gives another, and its 'deleteLater' raises
      RuntimeError. The program reads it by
      'qmlAttachedPropertiesObject(Page, item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqml-h.html#qmlRegisterType

    Parameters
    ----------

    type_ : type
      The class.

    uri : str
      The name of the module, as 'Own.Things'. Passed on as the bytes of the
      text.

    versionMajor : int
      The first number of its version. Passed on as it is.

    versionMinor : int
      The second number of its version. Passed on as it is.

    qmlName : str
      The name in QML, with a capital letter first. Passed on as the bytes of
      the text.

    Returns
    -------

    int
      The number of the type.

    Raises
    ------

    TypeException
      'type_' is not built on QObject.

    TypeError
      'type_' is Qt's own class, or the return hint of its
      'qmlAttachedProperties' names no class built on QObject.

    NotImplementedError
      The class is built on another class of Qt. Or the class of its attached
      objects is built on QQmlParserStatus or QQmlPropertyValueSource beside
      its class of Qt.

    MissingImplementation
      An abstract method of the class is not written.

    ValueError
      The name begins with no capital letter, so that no QML text could use
      it, a number of the version is not from 0 to 254, or Qt refuses them.
    """
    return PythonTypes.register(
        type_, uri, versionMajor, versionMinor, qmlName)


qmlRegisterType = _Function.qmlRegisterType
