"""
QDesignerFormWindowInterface binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/abstractformwindow.h, Qt 6.12.0. Changes made here are lost,
#  save 'simplifySelection', '__virtual_functions__' (with
#  'simplifySelection'), '__virtual_left_out__' (without it), written by
#  hand on 2026-12-12 and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteFlags, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QList, QObject, QStringList
from ..QtWidgets import QWidget

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Tuple

  from ..QtCore import QDir, QIODevice, QMetaObject, QPoint, QString
  from ..QtGui import QUndoStack
  from . import QDesignerFormEditorInterface
  from . import QDesignerFormWindowCursorInterface
  from . import QDesignerFormWindowToolInterface
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDesignerFormWindowToolInterface = WAIT['QDesignerFormWindowToolInterface']
  QIODevice = WAIT['QIODevice']
  QPoint = WAIT['QPoint']
  QString = WAIT['QString']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QDesignerFormWindowInterface(QWidget):
  """
  The cute side of Qt's QDesignerFormWindowInterface: a plain Python object
  standing in front of one C++ QDesignerFormWindowInterface.

  It is built on the cute 'QWidget', as Qt's QDesignerFormWindowInterface is
  built on Qt's QWidget, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QDesignerFormWindowInterface that has a ritual and
  that Python can call so far, 73 names in all: 'metaObject', 'tr',
  'fileName', 'absoluteDir', 'contents', 'checkContents', 'setContents',
  'features', 'hasFeature', 'author', 'setAuthor', 'comment', 'setComment',
  'layoutDefault', 'setLayoutDefault', 'layoutFunction', 'setLayoutFunction',
  'pixmapFunction', 'setPixmapFunction', 'exportMacro', 'setExportMacro',
  'includeHints', 'setIncludeHints', 'resourceFileSaveMode',
  'setResourceFileSaveMode', 'activeResourceFilePaths', 'core', 'cursor',
  'toolCount', 'currentTool', 'setCurrentTool', 'tool', 'registerTool',
  'grid', 'mainContainer', 'setMainContainer', 'formContainer', 'isManaged',
  'isDirty', 'findFormWindow', 'commandHistory', 'beginCommand',
  'endCommand', 'simplifySelection', 'emitSelectionChanged', 'resourceFiles',
  'addResourceFile', 'removeResourceFile', 'ensureUniqueObjectName',
  'manageWidget', 'unmanageWidget', 'setFeatures', 'setDirty',
  'clearSelection', 'selectWidget', 'setGrid', 'setFileName', 'editWidgets',
  'activateResourceFilePaths', 'mainContainerChanged', 'toolChanged',
  'fileNameChanged', 'featureChanged', 'selectionChanged', 'geometryChanged',
  'resourceFilesChanged', 'widgetManaged', 'widgetUnmanaged',
  'aboutToUnmanageWidget', 'activated', 'changed', 'widgetRemoved',
  'objectRemoved'. It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QDesignerFormWindowInterface::qt_metacast(const char *a0)':
    one of Qt's own inner workings.
  - Qt's 'int QDesignerFormWindowInterface::qt_metacall(QMetaObject::Call a0,
    int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QDesignerFormWindowInterface::~QDesignerFormWindowInterface()': the
    destructor: Python never removes a C++ QDesignerFormWindowInterface.

  What has no ritual
  ------------------

  4 of the 83 functions Qt declares: 4 not a gap.

  What to expect
  --------------

  - The C++ QDesignerFormWindowInterface is created at the first use, not by
    'QDesignerFormWindowInterface(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QDesignerFormWindowInterface.
  - Qt tells when it has removed the C++ QDesignerFormWindowInterface. Every
    call on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - A class of a program built on QDesignerFormWindowInterface writes a
    function of '__virtual_functions__' in the shape of the cute function of
    its name. Where Qt hands text as C has it, it is handed a 'str'; where Qt
    hands memory, an address as a whole number, bytes as 'bytes', or memory
    to fill as a memoryview for the call alone; a number Qt takes back
    through its address it gives back after its result. See
    'CuteMixin._turnHanded'.
  - 'simplifySelection' is written by hand on 2026-12-12: Qt hands the
    widgets to change in place, as 'QList<QWidget *> *', and such a class
    writes 'simplifySelection(self, widgets)', handed Qt's list as a
    'QList[QWidget]' for the call alone, and giving back the list Qt is to
    hold: that one, another 'QList[QWidget]', or a list or tuple of
    QWidget. The Cute++ class copies it into Qt's list.
  - Such a class cannot write 'resourceSet' or 'setResourceSet' anew, and
    is refused when it does, as '__virtual_left_out__' says: both name
    'QtResourceSet', a class of Qt Designer's private header
    'qtresourcemodel_p.h', which Qt keeps out of its public API, and
    cutienator covers that alone, since 2026-12-08. The Cute++ class takes
    a Python function for each, handing the QtResourceSet as its address.
    Two roads would cover them, neither taken: the address as a whole
    number, as a Vulkan handle is one, 'memory' in
    '__virtual_functions__' (a Python function could only keep it and give
    it back); or a cute QtResourceSet on Qt's private header, which Qt's
    public API alone rules out. Until then, on an object Python made,
    Qt's 'resourceSet()' gives no object, and 'setResourceSet' does
    nothing.
  """

  #  The enums Qt writes inside QDesignerFormWindowInterface, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class FeatureFlag(CuteFlags):
    """
    The flags enum 'QDesignerFormWindowInterface::FeatureFlag' of Qt, with
    the 4 names Qt gives in it. Qt names the type of its combinations
    'QDesignerFormWindowInterface::Feature'.
    """

    EditFeature = 0x1
    GridFeature = 0x2
    TabOrderFeature = 0x4
    DefaultFeature = 0x3

  Feature = FeatureFlag

  class ResourceFileSaveMode(CuteNum):
    """
    The enum 'QDesignerFormWindowInterface::ResourceFileSaveMode' of Qt, with
    the 3 names Qt gives in it.
    """

    SaveAllResourceFiles = Kee[int](0)
    SaveOnlyUsedResourceFiles = Kee[int](1)
    DontSaveResourceFiles = Kee[int](2)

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
    Calls Qt's 'QString QDesignerFormWindowInterface::tr(const char *s, const
    char *c, int n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#tr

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
    #  QString QDesignerFormWindowInterface::tr(const char *s, const char *c,
    #      int n)
    return Rituals.callFrom(
        'QtDesigner', 'ritual_ZN28QDesignerFormWindowInterface2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  @overload(QWidget)
  @overload(NoneType)
  def findFormWindow(
      w: Optional[QWidget],
  ) -> Optional[QDesignerFormWindowInterface]:
    """
    Calls Qt's 'QDesignerFormWindowInterface
    *QDesignerFormWindowInterface::findFormWindow(QWidget *w)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#findFormWindow

    Parameters
    ----------

    w : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QDesignerFormWindowInterface]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QDesignerFormWindowInterface
    #      *QDesignerFormWindowInterface::findFormWindow(QWidget *w)
    address = Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN28QDesignerFormWindowInterface14findFormWindowEP7QWidget',
        CuteMixin._addressOf(w),
    )
    return QDesignerFormWindowInterface._cuteAt(address)

  @staticmethod
  @overload(QObject)
  def findFormWindow(
      obj: Optional[QObject],
  ) -> Optional[QDesignerFormWindowInterface]:
    """
    Calls Qt's 'QDesignerFormWindowInterface
    *QDesignerFormWindowInterface::findFormWindow(QObject *obj)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#findFormWindow

    Parameters
    ----------

    obj : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QDesignerFormWindowInterface]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QDesignerFormWindowInterface
    #      *QDesignerFormWindowInterface::findFormWindow(QObject *obj)
    address = Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN28QDesignerFormWindowInterface14findFormWindowEP7QObject',
        CuteMixin._addressOf(obj),
    )
    return QDesignerFormWindowInterface._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDesignerFormWindowInterface'
  #  The signals Qt declares in QDesignerFormWindowInterface, by name;
  #  'MetaCute' makes each a 'Signal'.
  __qt_signals__ = (
      'mainContainerChanged', 'toolChanged', 'fileNameChanged',
      'featureChanged', 'selectionChanged', 'geometryChanged',
      'resourceFilesChanged', 'widgetManaged', 'widgetUnmanaged',
      'aboutToUnmanageWidget', 'activated', 'changed', 'widgetRemoved',
      'objectRemoved',
  )

  #  A C++ QDesignerFormWindowInterface Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QDesignerFormWindowInterface'

  #  The functions Qt calls itself that QDesignerFormWindowInterface is the
  #  first to declare and that cannot be handed to Python yet, each as Qt
  #  declares it. A class of a program that writes one of them anew is
  #  refused, since Qt would never call what it wrote; see
  #  'CuteMixin._refuseLeftOut'.
  __virtual_left_out__ = {
      'resourceSet': (
          'QtResourceSet *QDesignerFormWindowInterface::resourceSet() const',
      ),
      'setResourceSet': (
          'void QDesignerFormWindowInterface::setResourceSet(QtResourceSet '
          '*)',
      ),
  }

  #  The functions Qt calls itself that QDesignerFormWindowInterface is the
  #  first to declare. A class of a program built on it can write one anew,
  #  and Qt then calls that. For each name: the key C++ knows the function
  #  by, what it gives, and what it takes.
  __virtual_functions__ = {
      'fileName': (
          ('_ZNK28QDesignerFormWindowInterface8fileNameEv',
           ('address', 'text', ''),
           ()),
      ),
      'absoluteDir': (
          ('_ZNK28QDesignerFormWindowInterface11absoluteDirEv',
           ('address', 'value', 'QtCore:QDir'),
           ()),
      ),
      'contents': (
          ('_ZNK28QDesignerFormWindowInterface8contentsEv',
           ('address', 'text', ''),
           ()),
      ),
      'checkContents': (
          ('_ZNK28QDesignerFormWindowInterface13checkContentsEv',
           ('address', 'list', 'QList|text'),
           ()),
      ),
      'setContents': (
          ('_ZN28QDesignerFormWindowInterface11setContentsEP9QIODeviceP7QSt'
           'ring',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtCore:QIODevice'),
               ('address', 'address', 'QtCore:QString'),
           )),
          ('_ZN28QDesignerFormWindowInterface11setContentsERK7QString',
           ('bool', 'number', ''),
           (
               ('address', 'text', ''),
           )),
      ),
      'features': (
          ('_ZNK28QDesignerFormWindowInterface8featuresEv',
           ('int', 'flags',
            'QtDesigner:QDesignerFormWindowInterface.FeatureFlag'),
           ()),
      ),
      'hasFeature': (
          ('_ZNK28QDesignerFormWindowInterface10hasFeatureE6QFlagsINS_11Fea'
           'tureFlagEE',
           ('bool', 'number', ''),
           (
               ('int', 'flags',
                'QtDesigner:QDesignerFormWindowInterface.FeatureFlag'),
           )),
      ),
      'author': (
          ('_ZNK28QDesignerFormWindowInterface6authorEv',
           ('address', 'text', ''),
           ()),
      ),
      'setAuthor': (
          ('_ZN28QDesignerFormWindowInterface9setAuthorERK7QString',
           ('nothing', 'nothing', ''),
           (
               ('address', 'text', ''),
           )),
      ),
      'comment': (
          ('_ZNK28QDesignerFormWindowInterface7commentEv',
           ('address', 'text', ''),
           ()),
      ),
      'setComment': (
          ('_ZN28QDesignerFormWindowInterface10setCommentERK7QString',
           ('nothing', 'nothing', ''),
           (
               ('address', 'text', ''),
           )),
      ),
      'layoutDefault': (
          ('_ZN28QDesignerFormWindowInterface13layoutDefaultEPiS0_',
           ('nothing', 'nothing', ''),
           (
               ('address', 'number given back', 'int'),
               ('address', 'number given back', 'int'),
           )),
      ),
      'setLayoutDefault': (
          ('_ZN28QDesignerFormWindowInterface16setLayoutDefaultEii',
           ('nothing', 'nothing', ''),
           (
               ('int', 'number', ''),
               ('int', 'number', ''),
           )),
      ),
      'layoutFunction': (
          ('_ZN28QDesignerFormWindowInterface14layoutFunctionEP7QStringS1_',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCore:QString'),
               ('address', 'address', 'QtCore:QString'),
           )),
      ),
      'setLayoutFunction': (
          ('_ZN28QDesignerFormWindowInterface17setLayoutFunctionERK7QString'
           'S2_',
           ('nothing', 'nothing', ''),
           (
               ('address', 'text', ''),
               ('address', 'text', ''),
           )),
      ),
      'pixmapFunction': (
          ('_ZNK28QDesignerFormWindowInterface14pixmapFunctionEv',
           ('address', 'text', ''),
           ()),
      ),
      'setPixmapFunction': (
          ('_ZN28QDesignerFormWindowInterface17setPixmapFunctionERK7QString',
           ('nothing', 'nothing', ''),
           (
               ('address', 'text', ''),
           )),
      ),
      'exportMacro': (
          ('_ZNK28QDesignerFormWindowInterface11exportMacroEv',
           ('address', 'text', ''),
           ()),
      ),
      'setExportMacro': (
          ('_ZN28QDesignerFormWindowInterface14setExportMacroERK7QString',
           ('nothing', 'nothing', ''),
           (
               ('address', 'text', ''),
           )),
      ),
      'includeHints': (
          ('_ZNK28QDesignerFormWindowInterface12includeHintsEv',
           ('address', 'list', 'QList|text'),
           ()),
      ),
      'setIncludeHints': (
          ('_ZN28QDesignerFormWindowInterface15setIncludeHintsERK5QListI7QS'
           'tringE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'list', 'QList|text'),
           )),
      ),
      'resourceFileSaveMode': (
          ('_ZNK28QDesignerFormWindowInterface20resourceFileSaveModeEv',
           ('int', 'enum',
            'QtDesigner:QDesignerFormWindowInterface.ResourceFileSaveMode'),
           ()),
      ),
      'setResourceFileSaveMode': (
          ('_ZN28QDesignerFormWindowInterface23setResourceFileSaveModeENS_2'
           '0ResourceFileSaveModeE',
           ('nothing', 'nothing', ''),
           (
               ('int', 'enum',
                'QtDesigner:QDesignerFormWindowInterface.ResourceFileSaveMode'),
           )),
      ),
      'core': (
          ('_ZNK28QDesignerFormWindowInterface4coreEv',
           ('address', 'address', 'QtDesigner:QDesignerFormEditorInterface'),
           ()),
      ),
      'toolCount': (
          ('_ZNK28QDesignerFormWindowInterface9toolCountEv',
           ('int', 'number', ''),
           ()),
      ),
      'currentTool': (
          ('_ZNK28QDesignerFormWindowInterface11currentToolEv',
           ('int', 'number', ''),
           ()),
      ),
      'setCurrentTool': (
          ('_ZN28QDesignerFormWindowInterface14setCurrentToolEi',
           ('nothing', 'nothing', ''),
           (
               ('int', 'number', ''),
           )),
      ),
      'tool': (
          ('_ZNK28QDesignerFormWindowInterface4toolEi',
           ('address', 'address',
            'QtDesigner:QDesignerFormWindowToolInterface'),
           (
               ('int', 'number', ''),
           )),
      ),
      'registerTool': (
          ('_ZN28QDesignerFormWindowInterface12registerToolEP32QDesignerFor'
           'mWindowToolInterface',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address',
                'QtDesigner:QDesignerFormWindowToolInterface'),
           )),
      ),
      'grid': (
          ('_ZNK28QDesignerFormWindowInterface4gridEv',
           ('address', 'value', 'QtCore:QPoint'),
           ()),
      ),
      'mainContainer': (
          ('_ZNK28QDesignerFormWindowInterface13mainContainerEv',
           ('address', 'address', 'QtWidgets:QWidget'),
           ()),
      ),
      'setMainContainer': (
          ('_ZN28QDesignerFormWindowInterface16setMainContainerEP7QWidget',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtWidgets:QWidget'),
           )),
      ),
      'formContainer': (
          ('_ZNK28QDesignerFormWindowInterface13formContainerEv',
           ('address', 'address', 'QtWidgets:QWidget'),
           ()),
      ),
      'isManaged': (
          ('_ZNK28QDesignerFormWindowInterface9isManagedEP7QWidget',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtWidgets:QWidget'),
           )),
      ),
      'isDirty': (
          ('_ZNK28QDesignerFormWindowInterface7isDirtyEv',
           ('bool', 'number', ''),
           ()),
      ),
      'commandHistory': (
          ('_ZNK28QDesignerFormWindowInterface14commandHistoryEv',
           ('address', 'address', 'QtGui:QUndoStack'),
           ()),
      ),
      'beginCommand': (
          ('_ZN28QDesignerFormWindowInterface12beginCommandERK7QString',
           ('nothing', 'nothing', ''),
           (
               ('address', 'text', ''),
           )),
      ),
      'endCommand': (
          ('_ZN28QDesignerFormWindowInterface10endCommandEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'simplifySelection': (
          ('_ZNK28QDesignerFormWindowInterface17simplifySelectionEP5QListIP'
           '7QWidgetE',
           ('address', 'list', 'QList|QtWidgets:QWidget'),
           (
               ('address', 'list', 'QList|QtWidgets:QWidget'),
           )),
      ),
      'emitSelectionChanged': (
          ('_ZN28QDesignerFormWindowInterface20emitSelectionChangedEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'resourceFiles': (
          ('_ZNK28QDesignerFormWindowInterface13resourceFilesEv',
           ('address', 'list', 'QList|text'),
           ()),
      ),
      'addResourceFile': (
          ('_ZN28QDesignerFormWindowInterface15addResourceFileERK7QString',
           ('nothing', 'nothing', ''),
           (
               ('address', 'text', ''),
           )),
      ),
      'removeResourceFile': (
          ('_ZN28QDesignerFormWindowInterface18removeResourceFileERK7QStrin'
           'g',
           ('nothing', 'nothing', ''),
           (
               ('address', 'text', ''),
           )),
      ),
      'ensureUniqueObjectName': (
          ('_ZN28QDesignerFormWindowInterface22ensureUniqueObjectNameEP7QOb'
           'ject',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCore:QObject'),
           )),
      ),
      'manageWidget': (
          ('_ZN28QDesignerFormWindowInterface12manageWidgetEP7QWidget',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtWidgets:QWidget'),
           )),
      ),
      'unmanageWidget': (
          ('_ZN28QDesignerFormWindowInterface14unmanageWidgetEP7QWidget',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtWidgets:QWidget'),
           )),
      ),
      'setFeatures': (
          ('_ZN28QDesignerFormWindowInterface11setFeaturesE6QFlagsINS_11Fea'
           'tureFlagEE',
           ('nothing', 'nothing', ''),
           (
               ('int', 'flags',
                'QtDesigner:QDesignerFormWindowInterface.FeatureFlag'),
           )),
      ),
      'setDirty': (
          ('_ZN28QDesignerFormWindowInterface8setDirtyEb',
           ('nothing', 'nothing', ''),
           (
               ('bool', 'number', ''),
           )),
      ),
      'clearSelection': (
          ('_ZN28QDesignerFormWindowInterface14clearSelectionEb',
           ('nothing', 'nothing', ''),
           (
               ('bool', 'number', ''),
           )),
      ),
      'selectWidget': (
          ('_ZN28QDesignerFormWindowInterface12selectWidgetEP7QWidgetb',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtWidgets:QWidget'),
               ('bool', 'number', ''),
           )),
      ),
      'setGrid': (
          ('_ZN28QDesignerFormWindowInterface7setGridERK6QPoint',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtCore:QPoint'),
           )),
      ),
      'setFileName': (
          ('_ZN28QDesignerFormWindowInterface11setFileNameERK7QString',
           ('nothing', 'nothing', ''),
           (
               ('address', 'text', ''),
           )),
      ),
      'editWidgets': (
          ('_ZN28QDesignerFormWindowInterface11editWidgetsEv',
           ('nothing', 'nothing', ''),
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

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QDesignerFormWindowInterface::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QDesignerFormWindowInterface::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK28QDesignerFormWindowInterface10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  @abstract
  def fileName(self) -> str:
    """
    Qt's 'QString QDesignerFormWindowInterface::fileName() const', an
    abstract method: a class built on QDesignerFormWindowInterface writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#fileName

    Returns
    -------

    str
      The text Qt gave back.
    """

  @abstract
  def absoluteDir(self) -> QDir:
    """
    Qt's 'QDir QDesignerFormWindowInterface::absoluteDir() const', an
    abstract method: a class built on QDesignerFormWindowInterface writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#absoluteDir

    Returns
    -------

    QDir
      A new cute QDir around the copy Qt gave back. Python owns it.
    """

  @abstract
  def contents(self) -> str:
    """
    Qt's 'QString QDesignerFormWindowInterface::contents() const', an
    abstract method: a class built on QDesignerFormWindowInterface writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#contents

    Returns
    -------

    str
      The text Qt gave back.
    """

  @abstract
  def checkContents(self) -> QStringList:
    """
    Qt's 'QStringList QDesignerFormWindowInterface::checkContents() const',
    an abstract method: a class built on QDesignerFormWindowInterface writes
    it, and Qt calls what it wrote. worktoy's '@abstract' makes no object of
    a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#checkContents

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """

  @abstract
  def features(self) -> Feature:
    """
    Qt's 'Feature QDesignerFormWindowInterface::features() const', an
    abstract method: a class built on QDesignerFormWindowInterface writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#features

    Returns
    -------

    Feature
      The value standing for the combination Qt gave back.
    """

  @overload(Feature)
  @abstract
  def hasFeature(self, f: Feature) -> bool:
    """
    Qt's 'bool QDesignerFormWindowInterface::hasFeature(Feature f) const', an
    abstract method: a class built on QDesignerFormWindowInterface writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#hasFeature

    Parameters
    ----------

    f : Feature
      Passed on as its number.
    """

  @abstract
  def author(self) -> str:
    """
    Qt's 'QString QDesignerFormWindowInterface::author() const', an abstract
    method: a class built on QDesignerFormWindowInterface writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#author

    Returns
    -------

    str
      The text Qt gave back.
    """

  @abstract
  def comment(self) -> str:
    """
    Qt's 'QString QDesignerFormWindowInterface::comment() const', an abstract
    method: a class built on QDesignerFormWindowInterface writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#comment

    Returns
    -------

    str
      The text Qt gave back.
    """

  @abstract
  def pixmapFunction(self) -> str:
    """
    Qt's 'QString QDesignerFormWindowInterface::pixmapFunction() const', an
    abstract method: a class built on QDesignerFormWindowInterface writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#pixmapFunction

    Returns
    -------

    str
      The text Qt gave back.
    """

  @abstract
  def exportMacro(self) -> str:
    """
    Qt's 'QString QDesignerFormWindowInterface::exportMacro() const', an
    abstract method: a class built on QDesignerFormWindowInterface writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#exportMacro

    Returns
    -------

    str
      The text Qt gave back.
    """

  @abstract
  def includeHints(self) -> QStringList:
    """
    Qt's 'QStringList QDesignerFormWindowInterface::includeHints() const', an
    abstract method: a class built on QDesignerFormWindowInterface writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#includeHints

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """

  @abstract
  def resourceFileSaveMode(self) -> ResourceFileSaveMode:
    """
    Qt's 'ResourceFileSaveMode
    QDesignerFormWindowInterface::resourceFileSaveMode() const', an abstract
    method: a class built on QDesignerFormWindowInterface writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html

    Returns
    -------

    ResourceFileSaveMode
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'ResourceFileSaveMode(number)' gives.
    """

  def activeResourceFilePaths(self) -> QStringList:
    """
    Calls Qt's 'QStringList
    QDesignerFormWindowInterface::activeResourceFilePaths() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QDesignerFormWindowInterface::activeResourceFilePaths()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK28QDesignerFormWindowInterface23activeResourceFilePathsE'
        'v',
    )
    return QStringList._cuteOwning(address)

  def core(self) -> Optional[QDesignerFormEditorInterface]:
    """
    Calls Qt's 'QDesignerFormEditorInterface
    *QDesignerFormWindowInterface::core() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#core

    Returns
    -------

    Optional[QDesignerFormEditorInterface]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QDesignerFormEditorInterface *QDesignerFormWindowInterface::core()
    #      const
    ritual = 'ritual_ZNK28QDesignerFormWindowInterface4coreEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK28QDesignerFormWindowInterface4coreEv'
    address = self.uglySide.call(ritual)
    from . import QDesignerFormEditorInterface
    return QDesignerFormEditorInterface._cuteAt(address)

  def cursor(self) -> Optional[QDesignerFormWindowCursorInterface]:
    """
    Calls Qt's 'QDesignerFormWindowCursorInterface
    *QDesignerFormWindowInterface::cursor() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#cursor

    Returns
    -------

    Optional[QDesignerFormWindowCursorInterface]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QDesignerFormWindowCursorInterface
    #      *QDesignerFormWindowInterface::cursor() const
    address = self.uglySide.call(
        'ritual_ZNK28QDesignerFormWindowInterface6cursorEv',
    )
    from . import QDesignerFormWindowCursorInterface
    return QDesignerFormWindowCursorInterface._cuteAt(address)

  @abstract
  def toolCount(self) -> int:
    """
    Qt's 'int QDesignerFormWindowInterface::toolCount() const', an abstract
    method: a class built on QDesignerFormWindowInterface writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#toolCount
    """

  @abstract
  def currentTool(self) -> int:
    """
    Qt's 'int QDesignerFormWindowInterface::currentTool() const', an abstract
    method: a class built on QDesignerFormWindowInterface writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#currentTool
    """

  @overload(int)
  @abstract
  def tool(self, index: int) -> Optional[QDesignerFormWindowToolInterface]:
    """
    Qt's 'QDesignerFormWindowToolInterface
    *QDesignerFormWindowInterface::tool(int index) const', an abstract
    method: a class built on QDesignerFormWindowInterface writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#tool

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[QDesignerFormWindowToolInterface]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """

  @abstract
  def grid(self) -> QPoint:
    """
    Qt's 'QPoint QDesignerFormWindowInterface::grid() const', an abstract
    method: a class built on QDesignerFormWindowInterface writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#grid

    Returns
    -------

    QPoint
      A new cute QPoint around the copy Qt gave back. Python owns it.
    """

  @abstract
  def mainContainer(self) -> Optional[QWidget]:
    """
    Qt's 'QWidget *QDesignerFormWindowInterface::mainContainer() const', an
    abstract method: a class built on QDesignerFormWindowInterface writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#mainContainer

    Returns
    -------

    Optional[QWidget]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """

  @abstract
  def formContainer(self) -> Optional[QWidget]:
    """
    Qt's 'QWidget *QDesignerFormWindowInterface::formContainer() const', an
    abstract method: a class built on QDesignerFormWindowInterface writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#formContainer

    Returns
    -------

    Optional[QWidget]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """

  @overload(QWidget)
  @overload(NoneType)
  @abstract
  def isManaged(self, widget: Optional[QWidget]) -> bool:
    """
    Qt's 'bool QDesignerFormWindowInterface::isManaged(QWidget *widget)
    const', an abstract method: a class built on QDesignerFormWindowInterface
    writes it, and Qt calls what it wrote. worktoy's '@abstract' makes no
    object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#isManaged

    Parameters
    ----------

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @abstract
  def isDirty(self) -> bool:
    """
    Qt's 'bool QDesignerFormWindowInterface::isDirty() const', an abstract
    method: a class built on QDesignerFormWindowInterface writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#isDirty
    """

  @abstract
  def commandHistory(self) -> Optional[QUndoStack]:
    """
    Qt's 'QUndoStack *QDesignerFormWindowInterface::commandHistory() const',
    an abstract method: a class built on QDesignerFormWindowInterface writes
    it, and Qt calls what it wrote. worktoy's '@abstract' makes no object of
    a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#commandHistory

    Returns
    -------

    Optional[QUndoStack]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """

  @abstract
  def resourceFiles(self) -> QStringList:
    """
    Qt's 'QStringList QDesignerFormWindowInterface::resourceFiles() const',
    an abstract method: a class built on QDesignerFormWindowInterface writes
    it, and Qt calls what it wrote. worktoy's '@abstract' makes no object of
    a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#resourceFiles

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QIODevice, QString)
  @overload(QIODevice, NoneType)
  @overload(NoneType, QString)
  @overload(NoneType, NoneType)
  @abstract
  def setContents(
      self,
      dev: Optional[QIODevice],
      errorMessage: Optional[QString],
  ) -> bool:
    """
    Qt's 'bool QDesignerFormWindowInterface::setContents(QIODevice *dev,
    QString *errorMessage)', an abstract method: a class built on
    QDesignerFormWindowInterface writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#setContents

    Parameters
    ----------

    dev : Optional[QIODevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    errorMessage : Optional[QString]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(str)
  @abstract
  def setContents(self, contents: str) -> bool:
    """
    Qt's 'bool QDesignerFormWindowInterface::setContents(const QString
    &contents)', an abstract method: a class built on
    QDesignerFormWindowInterface writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#setContents

    Parameters
    ----------

    contents : str
      Passed on as it is: a QString is made of it for the call.
    """

  @overload(str)
  @abstract
  def setAuthor(self, author: str) -> None:
    """
    Qt's 'void QDesignerFormWindowInterface::setAuthor(const QString
    &author)', an abstract method: a class built on
    QDesignerFormWindowInterface writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#setAuthor

    Parameters
    ----------

    author : str
      Passed on as it is: a QString is made of it for the call.
    """

  @overload(str)
  @abstract
  def setComment(self, comment: str) -> None:
    """
    Qt's 'void QDesignerFormWindowInterface::setComment(const QString
    &comment)', an abstract method: a class built on
    QDesignerFormWindowInterface writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#setComment

    Parameters
    ----------

    comment : str
      Passed on as it is: a QString is made of it for the call.
    """

  @overload(int, int)
  @abstract
  def setLayoutDefault(self, margin: int, spacing: int) -> None:
    """
    Qt's 'void QDesignerFormWindowInterface::setLayoutDefault(int margin, int
    spacing)', an abstract method: a class built on
    QDesignerFormWindowInterface writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#setLayoutDefault

    Parameters
    ----------

    margin : int
      Passed on as it is.

    spacing : int
      Passed on as it is.
    """

  @overload(str, str)
  @abstract
  def setLayoutFunction(self, margin: str, spacing: str) -> None:
    """
    Qt's 'void QDesignerFormWindowInterface::setLayoutFunction(const QString
    &margin, const QString &spacing)', an abstract method: a class built on
    QDesignerFormWindowInterface writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html

    Parameters
    ----------

    margin : str
      Passed on as it is: a QString is made of it for the call.

    spacing : str
      Passed on as it is: a QString is made of it for the call.
    """

  @overload(str)
  @abstract
  def setPixmapFunction(self, pixmapFunction: str) -> None:
    """
    Qt's 'void QDesignerFormWindowInterface::setPixmapFunction(const QString
    &pixmapFunction)', an abstract method: a class built on
    QDesignerFormWindowInterface writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html

    Parameters
    ----------

    pixmapFunction : str
      Passed on as it is: a QString is made of it for the call.
    """

  @overload(str)
  @abstract
  def setExportMacro(self, exportMacro: str) -> None:
    """
    Qt's 'void QDesignerFormWindowInterface::setExportMacro(const QString
    &exportMacro)', an abstract method: a class built on
    QDesignerFormWindowInterface writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#setExportMacro

    Parameters
    ----------

    exportMacro : str
      Passed on as it is: a QString is made of it for the call.
    """

  @overload(QStringList)
  @abstract
  def setIncludeHints(self, includeHints: QStringList) -> None:
    """
    Qt's 'void QDesignerFormWindowInterface::setIncludeHints(const
    QStringList &includeHints)', an abstract method: a class built on
    QDesignerFormWindowInterface writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#setIncludeHints

    Parameters
    ----------

    includeHints : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """

  @overload(ResourceFileSaveMode)
  @abstract
  def setResourceFileSaveMode(self, behaviour: ResourceFileSaveMode) -> None:
    """
    Qt's 'void QDesignerFormWindowInterface::setResourceFileSaveMode(
    ResourceFileSaveMode behaviour)', an abstract method: a class built on
    QDesignerFormWindowInterface writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html

    Parameters
    ----------

    behaviour : ResourceFileSaveMode
      Passed on as its number.
    """

  @overload(int)
  @abstract
  def setCurrentTool(self, index: int) -> None:
    """
    Qt's 'void QDesignerFormWindowInterface::setCurrentTool(int index)', an
    abstract method: a class built on QDesignerFormWindowInterface writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#setCurrentTool

    Parameters
    ----------

    index : int
      Passed on as it is.
    """

  @overload(QWidget)
  @overload(NoneType)
  @abstract
  def setMainContainer(self, mainContainer: Optional[QWidget]) -> None:
    """
    Qt's 'void QDesignerFormWindowInterface::setMainContainer(QWidget
    *mainContainer)', an abstract method: a class built on
    QDesignerFormWindowInterface writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#setMainContainer

    Parameters
    ----------

    mainContainer : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(Feature)
  @abstract
  def setFeatures(self, f: Feature) -> None:
    """
    Qt's 'void QDesignerFormWindowInterface::setFeatures(Feature f)', an
    abstract method: a class built on QDesignerFormWindowInterface writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#setFeatures

    Parameters
    ----------

    f : Feature
      Passed on as its number.
    """

  @overload(bool)
  @abstract
  def setDirty(self, dirty: bool) -> None:
    """
    Qt's 'void QDesignerFormWindowInterface::setDirty(bool dirty)', an
    abstract method: a class built on QDesignerFormWindowInterface writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#setDirty

    Parameters
    ----------

    dirty : bool
      Passed on as it is.
    """

  @overload(QPoint)
  @abstract
  def setGrid(self, grid: QPoint) -> None:
    """
    Qt's 'void QDesignerFormWindowInterface::setGrid(const QPoint &grid)', an
    abstract method: a class built on QDesignerFormWindowInterface writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#setGrid

    Parameters
    ----------

    grid : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.
    """

  @overload(str)
  @abstract
  def setFileName(self, fileName: str) -> None:
    """
    Qt's 'void QDesignerFormWindowInterface::setFileName(const QString
    &fileName)', an abstract method: a class built on
    QDesignerFormWindowInterface writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#setFileName

    Parameters
    ----------

    fileName : str
      Passed on as it is: a QString is made of it for the call.
    """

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
  @overload(QWidget)
  @overload(NoneType)
  @overload(QWidget, Qt.WindowFlags)
  @overload(NoneType, Qt.WindowFlags)
  def __init__(
      self,
      parent: Optional[QWidget] = None,
      flags: Qt.WindowFlags = Qt.WindowFlags(),
  ) -> None:
    """
    Notes what was given, for Qt's
    'QDesignerFormWindowInterface::QDesignerFormWindowInterface(QWidget
    *parent, Qt::WindowFlags flags)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html

    Parameters
    ----------

    parent : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    flags : Qt.WindowFlags
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.WindowFlags().
    """
    #  QDesignerFormWindowInterface::QDesignerFormWindowInterface(QWidget
    #      *parent, Qt::WindowFlags flags)
    self._noteCreation(
        QDesignerFormWindowInterface, lambda: Rituals.callFrom(
            'QtDesigner',
            'ritual_ZN28QDesignerFormWindowInterfaceC1EP7QWidget6QFlagsIN2Q'
            't10WindowTypeEE',
            self._addressOf(parent), flags.value,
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

  @abstract
  def layoutDefault(self) -> Tuple[int, int]:
    """
    Qt's 'void QDesignerFormWindowInterface::layoutDefault(int *margin, int
    *spacing)', an abstract method: a class built on
    QDesignerFormWindowInterface writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#layoutDefault

    Returns
    -------

    Tuple[int, int]
      The numbers Qt takes back for 'margin' and 'spacing', written nowhere
      where Qt hands no place for one.
    """

  @overload(QString, QString)
  @overload(QString, NoneType)
  @overload(NoneType, QString)
  @overload(NoneType, NoneType)
  @abstract
  def layoutFunction(
      self,
      margin: Optional[QString],
      spacing: Optional[QString],
  ) -> None:
    """
    Qt's 'void QDesignerFormWindowInterface::layoutFunction(QString *margin,
    QString *spacing)', an abstract method: a class built on
    QDesignerFormWindowInterface writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#layoutFunction

    Parameters
    ----------

    margin : Optional[QString]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    spacing : Optional[QString]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(QDesignerFormWindowToolInterface)
  @overload(NoneType)
  @abstract
  def registerTool(
      self,
      tool: Optional[QDesignerFormWindowToolInterface],
  ) -> None:
    """
    Qt's 'void QDesignerFormWindowInterface::registerTool(
    QDesignerFormWindowToolInterface *tool)', an abstract method: a class
    built on QDesignerFormWindowInterface writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#registerTool

    Parameters
    ----------

    tool : Optional[QDesignerFormWindowToolInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(str)
  @abstract
  def beginCommand(self, description: str) -> None:
    """
    Qt's 'void QDesignerFormWindowInterface::beginCommand(const QString
    &description)', an abstract method: a class built on
    QDesignerFormWindowInterface writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#beginCommand

    Parameters
    ----------

    description : str
      Passed on as it is: a QString is made of it for the call.
    """

  @abstract
  def endCommand(self) -> None:
    """
    Qt's 'void QDesignerFormWindowInterface::endCommand()', an abstract
    method: a class built on QDesignerFormWindowInterface writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#endCommand
    """

  @overload(QList[QWidget])
  @abstract
  def simplifySelection(self, widgets: QList[QWidget]) -> QList[QWidget]:
    """
    Qt's 'void QDesignerFormWindowInterface::simplifySelection(QList<QWidget
    *> *widgets) const', an abstract method: a class built on
    QDesignerFormWindowInterface writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten. Written by hand on 2026-12-12, in the shape Qt's call
    hands over and takes back; see '__virtual_functions__'.

    Qt hands the widgets selected, to simplify in place: Qt Designer's
    own form window leaves out each one that lies inside another of them.
    In Python they come in, and the list Qt is to hold goes back, as a
    'QString &' Qt hands to change does.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html

    Parameters
    ----------

    widgets : QList[QWidget]
      Qt's list, for the call alone: Qt goes on using it, so it is neither
      kept nor given to another thread.

    Returns
    -------

    QList[QWidget]
      The list Qt is to hold: 'widgets' itself, another 'QList[QWidget]',
      or a list or tuple of QWidget, which the list is made of. Qt copies
      it into its own.
    """

  @abstract
  def emitSelectionChanged(self) -> None:
    """
    Qt's 'void QDesignerFormWindowInterface::emitSelectionChanged()', an
    abstract method: a class built on QDesignerFormWindowInterface writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html
    """

  @overload(str)
  @abstract
  def addResourceFile(self, path: str) -> None:
    """
    Qt's 'void QDesignerFormWindowInterface::addResourceFile(const QString
    &path)', an abstract method: a class built on
    QDesignerFormWindowInterface writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#addResourceFile

    Parameters
    ----------

    path : str
      Passed on as it is: a QString is made of it for the call.
    """

  @overload(str)
  @abstract
  def removeResourceFile(self, path: str) -> None:
    """
    Qt's 'void QDesignerFormWindowInterface::removeResourceFile(const QString
    &path)', an abstract method: a class built on
    QDesignerFormWindowInterface writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html

    Parameters
    ----------

    path : str
      Passed on as it is: a QString is made of it for the call.
    """

  @overload(QObject)
  @overload(NoneType)
  @abstract
  def ensureUniqueObjectName(self, object: Optional[QObject]) -> None:
    """
    Qt's 'void QDesignerFormWindowInterface::ensureUniqueObjectName(QObject
    *object)', an abstract method: a class built on
    QDesignerFormWindowInterface writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(QWidget)
  @overload(NoneType)
  @abstract
  def manageWidget(self, widget: Optional[QWidget]) -> None:
    """
    Qt's 'void QDesignerFormWindowInterface::manageWidget(QWidget *widget)',
    an abstract method: a class built on QDesignerFormWindowInterface writes
    it, and Qt calls what it wrote. worktoy's '@abstract' makes no object of
    a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#manageWidget

    Parameters
    ----------

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(QWidget)
  @overload(NoneType)
  @abstract
  def unmanageWidget(self, widget: Optional[QWidget]) -> None:
    """
    Qt's 'void QDesignerFormWindowInterface::unmanageWidget(QWidget
    *widget)', an abstract method: a class built on
    QDesignerFormWindowInterface writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#unmanageWidget

    Parameters
    ----------

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(bool)
  @abstract
  def clearSelection(self, changePropertyDisplay: bool) -> None:
    """
    Qt's 'void QDesignerFormWindowInterface::clearSelection(bool
    changePropertyDisplay)', an abstract method: a class built on
    QDesignerFormWindowInterface writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#clearSelection

    Parameters
    ----------

    changePropertyDisplay : bool
      Passed on as it is.
    """

  @overload(QWidget, bool)
  @overload(NoneType, bool)
  @abstract
  def selectWidget(self, w: Optional[QWidget], select: bool) -> None:
    """
    Qt's 'void QDesignerFormWindowInterface::selectWidget(QWidget *w, bool
    select)', an abstract method: a class built on
    QDesignerFormWindowInterface writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#selectWidget

    Parameters
    ----------

    w : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    select : bool
      Passed on as it is.
    """

  @abstract
  def editWidgets(self) -> None:
    """
    Qt's 'void QDesignerFormWindowInterface::editWidgets()', an abstract
    method: a class built on QDesignerFormWindowInterface writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#editWidgets
    """

  @overload(QStringList)
  @overload(QStringList, QString)
  @overload(QStringList, NoneType)
  def activateResourceFilePaths(
      self,
      paths: QStringList,
      errorMessages: Optional[QString] = None,
  ) -> int:
    """
    Calls Qt's 'void
    QDesignerFormWindowInterface::activateResourceFilePaths(const QStringList
    &paths, int *errorCount, QString *errorMessages)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html

    Parameters
    ----------

    paths : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    errorMessages : Optional[QString]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    Returns
    -------

    int
      What Qt left in 'errorCount', in that order.
    """
    #  void QDesignerFormWindowInterface::activateResourceFilePaths(const
    #      QStringList &paths, int *errorCount, QString *errorMessages)
    errorCount = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN28QDesignerFormWindowInterface25activateResourceFilePaths'
        'ERK5QListI7QStringEPiPS1_',
        self._valueOf(paths), ctypes.addressof(errorCount),
        self._addressOf(errorMessages),
    )
    return errorCount.value

  @overload(QWidget)
  @overload(NoneType)
  def mainContainerChanged(self, mainContainer: Optional[QWidget]) -> None:
    """
    Calls Qt's 'void
    QDesignerFormWindowInterface::mainContainerChanged(QWidget
    *mainContainer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html

    Parameters
    ----------

    mainContainer : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QDesignerFormWindowInterface::mainContainerChanged(QWidget
    #      *mainContainer)
    self.uglySide.call(
        'ritual_ZN28QDesignerFormWindowInterface20mainContainerChangedEP7QW'
        'idget',
        self._addressOf(mainContainer),
    )

  @overload(int)
  def toolChanged(self, toolIndex: int) -> None:
    """
    Calls Qt's 'void QDesignerFormWindowInterface::toolChanged(int
    toolIndex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#toolChanged

    Parameters
    ----------

    toolIndex : int
      Passed on as it is.
    """
    #  void QDesignerFormWindowInterface::toolChanged(int toolIndex)
    self.uglySide.call(
        'ritual_ZN28QDesignerFormWindowInterface11toolChangedEi', toolIndex,
    )

  @overload(str)
  def fileNameChanged(self, fileName: str) -> None:
    """
    Calls Qt's 'void QDesignerFormWindowInterface::fileNameChanged(const
    QString &fileName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#fileNameChanged

    Parameters
    ----------

    fileName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QDesignerFormWindowInterface::fileNameChanged(const QString
    #      &fileName)
    self.uglySide.call(
        'ritual_ZN28QDesignerFormWindowInterface15fileNameChangedERK7QStrin'
        'g',
        fileName,
    )

  @overload(Feature)
  def featureChanged(self, f: Feature) -> None:
    """
    Calls Qt's 'void QDesignerFormWindowInterface::featureChanged(Feature
    f)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#featureChanged

    Parameters
    ----------

    f : Feature
      Passed on as its number.
    """
    #  void QDesignerFormWindowInterface::featureChanged(Feature f)
    self.uglySide.call(
        'ritual_ZN28QDesignerFormWindowInterface14featureChangedE6QFlagsINS'
        '_11FeatureFlagEE',
        f.value,
    )

  def selectionChanged(self) -> None:
    """
    Calls Qt's 'void QDesignerFormWindowInterface::selectionChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#selectionChanged
    """
    #  void QDesignerFormWindowInterface::selectionChanged()
    self.uglySide.call(
        'ritual_ZN28QDesignerFormWindowInterface16selectionChangedEv',
    )

  def geometryChanged(self) -> None:
    """
    Calls Qt's 'void QDesignerFormWindowInterface::geometryChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#geometryChanged
    """
    #  void QDesignerFormWindowInterface::geometryChanged()
    self.uglySide.call(
        'ritual_ZN28QDesignerFormWindowInterface15geometryChangedEv',
    )

  def resourceFilesChanged(self) -> None:
    """
    Calls Qt's 'void QDesignerFormWindowInterface::resourceFilesChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html
    """
    #  void QDesignerFormWindowInterface::resourceFilesChanged()
    self.uglySide.call(
        'ritual_ZN28QDesignerFormWindowInterface20resourceFilesChangedEv',
    )

  @overload(QWidget)
  @overload(NoneType)
  def widgetManaged(self, widget: Optional[QWidget]) -> None:
    """
    Calls Qt's 'void QDesignerFormWindowInterface::widgetManaged(QWidget
    *widget)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#widgetManaged

    Parameters
    ----------

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QDesignerFormWindowInterface::widgetManaged(QWidget *widget)
    self.uglySide.call(
        'ritual_ZN28QDesignerFormWindowInterface13widgetManagedEP7QWidget',
        self._addressOf(widget),
    )

  @overload(QWidget)
  @overload(NoneType)
  def widgetUnmanaged(self, widget: Optional[QWidget]) -> None:
    """
    Calls Qt's 'void QDesignerFormWindowInterface::widgetUnmanaged(QWidget
    *widget)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#widgetUnmanaged

    Parameters
    ----------

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QDesignerFormWindowInterface::widgetUnmanaged(QWidget *widget)
    self.uglySide.call(
        'ritual_ZN28QDesignerFormWindowInterface15widgetUnmanagedEP7QWidget',
        self._addressOf(widget),
    )

  @overload(QWidget)
  @overload(NoneType)
  def aboutToUnmanageWidget(self, widget: Optional[QWidget]) -> None:
    """
    Calls Qt's 'void
    QDesignerFormWindowInterface::aboutToUnmanageWidget(QWidget *widget)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html

    Parameters
    ----------

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QDesignerFormWindowInterface::aboutToUnmanageWidget(QWidget
    #      *widget)
    self.uglySide.call(
        'ritual_ZN28QDesignerFormWindowInterface21aboutToUnmanageWidgetEP7Q'
        'Widget',
        self._addressOf(widget),
    )

  @overload(QWidget)
  @overload(NoneType)
  def activated(self, widget: Optional[QWidget]) -> None:
    """
    Calls Qt's 'void QDesignerFormWindowInterface::activated(QWidget
    *widget)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#activated

    Parameters
    ----------

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QDesignerFormWindowInterface::activated(QWidget *widget)
    self.uglySide.call(
        'ritual_ZN28QDesignerFormWindowInterface9activatedEP7QWidget',
        self._addressOf(widget),
    )

  def changed(self) -> None:
    """
    Calls Qt's 'void QDesignerFormWindowInterface::changed()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#changed
    """
    #  void QDesignerFormWindowInterface::changed()
    self.uglySide.call('ritual_ZN28QDesignerFormWindowInterface7changedEv')

  @overload(QWidget)
  @overload(NoneType)
  def widgetRemoved(self, w: Optional[QWidget]) -> None:
    """
    Calls Qt's 'void QDesignerFormWindowInterface::widgetRemoved(QWidget
    *w)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#widgetRemoved

    Parameters
    ----------

    w : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QDesignerFormWindowInterface::widgetRemoved(QWidget *w)
    self.uglySide.call(
        'ritual_ZN28QDesignerFormWindowInterface13widgetRemovedEP7QWidget',
        self._addressOf(w),
    )

  @overload(QObject)
  @overload(NoneType)
  def objectRemoved(self, o: Optional[QObject]) -> None:
    """
    Calls Qt's 'void QDesignerFormWindowInterface::objectRemoved(QObject
    *o)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#objectRemoved

    Parameters
    ----------

    o : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QDesignerFormWindowInterface::objectRemoved(QObject *o)
    self.uglySide.call(
        'ritual_ZN28QDesignerFormWindowInterface13objectRemovedEP7QObject',
        self._addressOf(o),
    )
