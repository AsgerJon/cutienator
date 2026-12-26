"""
QDesignerFormWindowInterface binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/abstractformwindow.h, Qt 6.12.0. Changes made here are lost,
#  save 'simplifySelection', '__virtual_functions__' (with
#  'simplifySelection'), '__virtual_left_out__' (without it), written by hand
#  on 2026-12-12, and 'setContents', written by hand on 2026-12-15, and
#  'findFormWindow', written by hand on 2026-12-16, and 'clearSelection',
#  'selectWidget', written by hand on 2026-12-17, and '_needResources',
#  'activeResourceFilePaths' and 'activateResourceFilePaths', written by hand
#  on 2026-12-23, and 'cursor', '__virtual_functions__', written by hand on
#  2026-12-26 (the ledger's P360), and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import AbstractCute, CuteMixin, CuteFlags, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QObject, QStringList, QList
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
        CuteMixin._lentAddressOf(w),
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
        CuteMixin._lentAddressOf(obj),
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
      'cursor': (
          ('_ZNK28QDesignerFormWindowInterface6cursorEv',
           ('address', 'address',
            'QtDesigner:QDesignerFormWindowCursorInterface'),
           ()),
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

  @AbstractCute
  def fileName(self) -> str:
    """
    Qt's 'QString QDesignerFormWindowInterface::fileName() const', an
    abstract method: a class built on QDesignerFormWindowInterface writes it,
    and Qt calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#fileName

    Returns
    -------

    str
      The text Qt gave back.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerFormWindowInterface, as 'super().fileName()': Qt has no
      'fileName' of its own to run.
    """
    #  QString QDesignerFormWindowInterface::fileName() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerFormWindowInterface has no 'fileName' of
      its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK28QDesignerFormWindowInterface8fileNameEv',
    )

  @AbstractCute
  def absoluteDir(self) -> QDir:
    """
    Qt's 'QDir QDesignerFormWindowInterface::absoluteDir() const', an
    abstract method: a class built on QDesignerFormWindowInterface writes it,
    and Qt calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#absoluteDir

    Returns
    -------

    QDir
      A new cute QDir around the copy Qt gave back. Python owns it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerFormWindowInterface, as 'super().absoluteDir()': Qt has no
      'absoluteDir' of its own to run.
    """
    #  QDir QDesignerFormWindowInterface::absoluteDir() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerFormWindowInterface has no 'absoluteDir'
      of its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZNK28QDesignerFormWindowInterface11absoluteDirEv',
    )
    from ..QtCore import QDir
    return QDir._cuteOwning(address)

  @AbstractCute
  def contents(self) -> str:
    """
    Qt's 'QString QDesignerFormWindowInterface::contents() const', an
    abstract method: a class built on QDesignerFormWindowInterface writes it,
    and Qt calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#contents

    Returns
    -------

    str
      The text Qt gave back.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerFormWindowInterface, as 'super().contents()': Qt has no
      'contents' of its own to run.
    """
    #  QString QDesignerFormWindowInterface::contents() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerFormWindowInterface has no 'contents' of
      its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK28QDesignerFormWindowInterface8contentsEv',
    )

  @AbstractCute
  def checkContents(self) -> QStringList:
    """
    Qt's 'QStringList QDesignerFormWindowInterface::checkContents() const',
    an abstract method: a class built on QDesignerFormWindowInterface writes
    it, and Qt calls what it wrote. No object is made of a class that leaves
    it unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt
    made of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#checkContents

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerFormWindowInterface, as 'super().checkContents()': Qt has no
      'checkContents' of its own to run.
    """
    #  QStringList QDesignerFormWindowInterface::checkContents() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerFormWindowInterface has no
      'checkContents' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZNK28QDesignerFormWindowInterface13checkContentsEv',
    )
    return QStringList._cuteOwning(address)

  @AbstractCute
  def features(self) -> Feature:
    """
    Qt's 'Feature QDesignerFormWindowInterface::features() const', an
    abstract method: a class built on QDesignerFormWindowInterface writes it,
    and Qt calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#features

    Returns
    -------

    Feature
      The value standing for the combination Qt gave back.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerFormWindowInterface, as 'super().features()': Qt has no
      'features' of its own to run.
    """
    #  Feature QDesignerFormWindowInterface::features() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerFormWindowInterface has no 'features' of
      its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return QDesignerFormWindowInterface.Feature(self.uglySide.call(
        'ritual_ZNK28QDesignerFormWindowInterface8featuresEv',
    ))

  @overload(Feature)
  @AbstractCute
  def hasFeature(self, f: Feature) -> bool:
    """
    Qt's 'bool QDesignerFormWindowInterface::hasFeature(Feature f) const', an
    abstract method: a class built on QDesignerFormWindowInterface writes it,
    and Qt calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#hasFeature

    Parameters
    ----------

    f : Feature
      Passed on as its number.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerFormWindowInterface, as 'super().hasFeature(f)': Qt has no
      'hasFeature' of its own to run.
    """
    #  bool QDesignerFormWindowInterface::hasFeature(Feature f) const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerFormWindowInterface has no 'hasFeature'
      of its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK28QDesignerFormWindowInterface10hasFeatureE6QFlagsINS_11'
        'FeatureFlagEE',
        f.value,
    )

  @AbstractCute
  def author(self) -> str:
    """
    Qt's 'QString QDesignerFormWindowInterface::author() const', an abstract
    method: a class built on QDesignerFormWindowInterface writes it, and Qt
    calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#author

    Returns
    -------

    str
      The text Qt gave back.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerFormWindowInterface, as 'super().author()': Qt has no 'author'
      of its own to run.
    """
    #  QString QDesignerFormWindowInterface::author() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerFormWindowInterface has no 'author' of
      its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK28QDesignerFormWindowInterface6authorEv',
    )

  @AbstractCute
  def comment(self) -> str:
    """
    Qt's 'QString QDesignerFormWindowInterface::comment() const', an abstract
    method: a class built on QDesignerFormWindowInterface writes it, and Qt
    calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#comment

    Returns
    -------

    str
      The text Qt gave back.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerFormWindowInterface, as 'super().comment()': Qt has no
      'comment' of its own to run.
    """
    #  QString QDesignerFormWindowInterface::comment() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerFormWindowInterface has no 'comment' of
      its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK28QDesignerFormWindowInterface7commentEv',
    )

  @AbstractCute
  def pixmapFunction(self) -> str:
    """
    Qt's 'QString QDesignerFormWindowInterface::pixmapFunction() const', an
    abstract method: a class built on QDesignerFormWindowInterface writes it,
    and Qt calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#pixmapFunction

    Returns
    -------

    str
      The text Qt gave back.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerFormWindowInterface, as 'super().pixmapFunction()': Qt has no
      'pixmapFunction' of its own to run.
    """
    #  QString QDesignerFormWindowInterface::pixmapFunction() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerFormWindowInterface has no
      'pixmapFunction' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK28QDesignerFormWindowInterface14pixmapFunctionEv',
    )

  @AbstractCute
  def exportMacro(self) -> str:
    """
    Qt's 'QString QDesignerFormWindowInterface::exportMacro() const', an
    abstract method: a class built on QDesignerFormWindowInterface writes it,
    and Qt calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#exportMacro

    Returns
    -------

    str
      The text Qt gave back.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerFormWindowInterface, as 'super().exportMacro()': Qt has no
      'exportMacro' of its own to run.
    """
    #  QString QDesignerFormWindowInterface::exportMacro() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerFormWindowInterface has no 'exportMacro'
      of its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK28QDesignerFormWindowInterface11exportMacroEv',
    )

  @AbstractCute
  def includeHints(self) -> QStringList:
    """
    Qt's 'QStringList QDesignerFormWindowInterface::includeHints() const', an
    abstract method: a class built on QDesignerFormWindowInterface writes it,
    and Qt calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#includeHints

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerFormWindowInterface, as 'super().includeHints()': Qt has no
      'includeHints' of its own to run.
    """
    #  QStringList QDesignerFormWindowInterface::includeHints() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerFormWindowInterface has no
      'includeHints' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZNK28QDesignerFormWindowInterface12includeHintsEv',
    )
    return QStringList._cuteOwning(address)

  @AbstractCute
  def resourceFileSaveMode(self) -> ResourceFileSaveMode:
    """
    Qt's 'ResourceFileSaveMode
    QDesignerFormWindowInterface::resourceFileSaveMode() const', an abstract
    method: a class built on QDesignerFormWindowInterface writes it, and Qt
    calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html

    Returns
    -------

    ResourceFileSaveMode
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'ResourceFileSaveMode(number)' gives.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerFormWindowInterface, as 'super().resourceFileSaveMode()': Qt
      has no 'resourceFileSaveMode' of its own to run.
    """
    #  ResourceFileSaveMode
    #      QDesignerFormWindowInterface::resourceFileSaveMode() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerFormWindowInterface has no
      'resourceFileSaveMode' of its own: it is an abstract method, which
      '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return QDesignerFormWindowInterface.ResourceFileSaveMode(
        self.uglySide.call(
            'ritual_ZNK28QDesignerFormWindowInterface20resourceFileSaveMode'
            'Ev',
        ))

  def _needResources(self) -> None:
    """
    Refuses what Qt does with the resources of a form where there are none.
    Written by hand on 2026-12-23 (the ledger's P247).

    Raises
    ------

    RuntimeError
      The form is of a class of the program: Qt's 'resourceSet()' gives it no
      object, and Qt reads through it.
    """
    if self.uglySide.isOurs():
      infoSpec = """%r has no resources: Qt Designer alone gives a form a set
      of them, 'QtResourceSet', which is not in Qt's public API."""
      raise RuntimeError(' '.join((infoSpec % (self,)).split()))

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
    self._needResources()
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

  @AbstractCute
  def cursor(self) -> Optional[QDesignerFormWindowCursorInterface]:
    """
    Qt's 'QDesignerFormWindowCursorInterface
    *QDesignerFormWindowInterface::cursor() const', an abstract method: a
    class built on QDesignerFormWindowInterface writes it, and Qt calls what
    it wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#cursor

    Returns
    -------

    Optional[QDesignerFormWindowCursorInterface]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerFormWindowInterface, as 'super().cursor()': Qt has no 'cursor'
      of its own to run.
    """
    #  QDesignerFormWindowCursorInterface
    #      *QDesignerFormWindowInterface::cursor() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerFormWindowInterface has no 'cursor' of
      its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZNK28QDesignerFormWindowInterface6cursorEv',
    )
    from . import QDesignerFormWindowCursorInterface
    return QDesignerFormWindowCursorInterface._cuteAt(address)

  @AbstractCute
  def toolCount(self) -> int:
    """
    Qt's 'int QDesignerFormWindowInterface::toolCount() const', an abstract
    method: a class built on QDesignerFormWindowInterface writes it, and Qt
    calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#toolCount

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerFormWindowInterface, as 'super().toolCount()': Qt has no
      'toolCount' of its own to run.
    """
    #  int QDesignerFormWindowInterface::toolCount() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerFormWindowInterface has no 'toolCount'
      of its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK28QDesignerFormWindowInterface9toolCountEv',
    )

  @AbstractCute
  def currentTool(self) -> int:
    """
    Qt's 'int QDesignerFormWindowInterface::currentTool() const', an abstract
    method: a class built on QDesignerFormWindowInterface writes it, and Qt
    calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#currentTool

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerFormWindowInterface, as 'super().currentTool()': Qt has no
      'currentTool' of its own to run.
    """
    #  int QDesignerFormWindowInterface::currentTool() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerFormWindowInterface has no 'currentTool'
      of its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK28QDesignerFormWindowInterface11currentToolEv',
    )

  @overload(int)
  @AbstractCute
  def tool(self, index: int) -> Optional[QDesignerFormWindowToolInterface]:
    """
    Qt's 'QDesignerFormWindowToolInterface
    *QDesignerFormWindowInterface::tool(int index) const', an abstract
    method: a class built on QDesignerFormWindowInterface writes it, and Qt
    calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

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

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerFormWindowInterface, as 'super().tool(index)': Qt has no
      'tool' of its own to run.
    """
    #  QDesignerFormWindowToolInterface
    #      *QDesignerFormWindowInterface::tool(int index) const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerFormWindowInterface has no 'tool' of its
      own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZNK28QDesignerFormWindowInterface4toolEi', index,
    )
    from . import QDesignerFormWindowToolInterface
    return QDesignerFormWindowToolInterface._cuteAt(address)

  @AbstractCute
  def grid(self) -> QPoint:
    """
    Qt's 'QPoint QDesignerFormWindowInterface::grid() const', an abstract
    method: a class built on QDesignerFormWindowInterface writes it, and Qt
    calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#grid

    Returns
    -------

    QPoint
      A new cute QPoint around the copy Qt gave back. Python owns it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerFormWindowInterface, as 'super().grid()': Qt has no 'grid' of
      its own to run.
    """
    #  QPoint QDesignerFormWindowInterface::grid() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerFormWindowInterface has no 'grid' of its
      own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZNK28QDesignerFormWindowInterface4gridEv',
    )
    from ..QtCore import QPoint
    return QPoint._cuteOwning(address)

  @AbstractCute
  def mainContainer(self) -> Optional[QWidget]:
    """
    Qt's 'QWidget *QDesignerFormWindowInterface::mainContainer() const', an
    abstract method: a class built on QDesignerFormWindowInterface writes it,
    and Qt calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#mainContainer

    Returns
    -------

    Optional[QWidget]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerFormWindowInterface, as 'super().mainContainer()': Qt has no
      'mainContainer' of its own to run.
    """
    #  QWidget *QDesignerFormWindowInterface::mainContainer() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerFormWindowInterface has no
      'mainContainer' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZNK28QDesignerFormWindowInterface13mainContainerEv',
    )
    return QWidget._cuteAt(address)

  @AbstractCute
  def formContainer(self) -> Optional[QWidget]:
    """
    Qt's 'QWidget *QDesignerFormWindowInterface::formContainer() const', an
    abstract method: a class built on QDesignerFormWindowInterface writes it,
    and Qt calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#formContainer

    Returns
    -------

    Optional[QWidget]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerFormWindowInterface, as 'super().formContainer()': Qt has no
      'formContainer' of its own to run.
    """
    #  QWidget *QDesignerFormWindowInterface::formContainer() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerFormWindowInterface has no
      'formContainer' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZNK28QDesignerFormWindowInterface13formContainerEv',
    )
    return QWidget._cuteAt(address)

  @overload(QWidget)
  @overload(NoneType)
  @AbstractCute
  def isManaged(self, widget: Optional[QWidget]) -> bool:
    """
    Qt's 'bool QDesignerFormWindowInterface::isManaged(QWidget *widget)
    const', an abstract method: a class built on QDesignerFormWindowInterface
    writes it, and Qt calls what it wrote. No object is made of a class that
    leaves it unwritten; see 'AbstractCute'. Called on an eldritch object,
    one Qt made of a class of its own that writes the method in C++, it calls
    Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#isManaged

    Parameters
    ----------

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerFormWindowInterface, as 'super().isManaged(widget)': Qt has no
      'isManaged' of its own to run.
    """
    #  bool QDesignerFormWindowInterface::isManaged(QWidget *widget) const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerFormWindowInterface has no 'isManaged'
      of its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK28QDesignerFormWindowInterface9isManagedEP7QWidget',
        self._addressOf(widget),
    )

  @AbstractCute
  def isDirty(self) -> bool:
    """
    Qt's 'bool QDesignerFormWindowInterface::isDirty() const', an abstract
    method: a class built on QDesignerFormWindowInterface writes it, and Qt
    calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#isDirty

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerFormWindowInterface, as 'super().isDirty()': Qt has no
      'isDirty' of its own to run.
    """
    #  bool QDesignerFormWindowInterface::isDirty() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerFormWindowInterface has no 'isDirty' of
      its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK28QDesignerFormWindowInterface7isDirtyEv',
    )

  @AbstractCute
  def commandHistory(self) -> Optional[QUndoStack]:
    """
    Qt's 'QUndoStack *QDesignerFormWindowInterface::commandHistory() const',
    an abstract method: a class built on QDesignerFormWindowInterface writes
    it, and Qt calls what it wrote. No object is made of a class that leaves
    it unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt
    made of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#commandHistory

    Returns
    -------

    Optional[QUndoStack]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerFormWindowInterface, as 'super().commandHistory()': Qt has no
      'commandHistory' of its own to run.
    """
    #  QUndoStack *QDesignerFormWindowInterface::commandHistory() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerFormWindowInterface has no
      'commandHistory' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZNK28QDesignerFormWindowInterface14commandHistoryEv',
    )
    from ..QtGui import QUndoStack
    return QUndoStack._cuteAt(address)

  @AbstractCute
  def resourceFiles(self) -> QStringList:
    """
    Qt's 'QStringList QDesignerFormWindowInterface::resourceFiles() const',
    an abstract method: a class built on QDesignerFormWindowInterface writes
    it, and Qt calls what it wrote. No object is made of a class that leaves
    it unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt
    made of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#resourceFiles

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerFormWindowInterface, as 'super().resourceFiles()': Qt has no
      'resourceFiles' of its own to run.
    """
    #  QStringList QDesignerFormWindowInterface::resourceFiles() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerFormWindowInterface has no
      'resourceFiles' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZNK28QDesignerFormWindowInterface13resourceFilesEv',
    )
    return QStringList._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QIODevice, QString)
  @overload(QIODevice, NoneType)
  @overload(NoneType, QString)
  @overload(NoneType, NoneType)
  @AbstractCute
  def setContents(
      self,
      dev: Optional[QIODevice],
      errorMessage: Optional[QString],
  ) -> bool:
    """
    Qt's 'bool QDesignerFormWindowInterface::setContents(QIODevice *dev,
    QString *errorMessage)', an abstract method: a class built on
    QDesignerFormWindowInterface writes it, and Qt calls what it wrote. No
    object is made of a class that leaves it unwritten; see 'AbstractCute'.
    Called on an eldritch object, one Qt made of a class of its own that
    writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#setContents

    Parameters
    ----------

    dev : Optional[QIODevice]
      Passed on as the address of its C++ object, which Qt reads for the call
      alone: it stays Python's own. None is passed on as no object.

    errorMessage : Optional[QString]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerFormWindowInterface, as 'super().setContents(dev,
      errorMessage)': Qt has no 'setContents' of its own to run.
    """
    #  bool QDesignerFormWindowInterface::setContents(QIODevice *dev, QString
    #      *errorMessage)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerFormWindowInterface has no 'setContents'
      of its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZN28QDesignerFormWindowInterface11setContentsEP9QIODeviceP7'
        'QString',
        self._lentAddressOf(dev), self._addressOf(errorMessage),
    )

  @overload(QIODevice)
  @overload(NoneType)
  def setContents(
      self,
      dev: Optional[QIODevice],
      errorMessage: Optional[QString] = None,
  ) -> bool:
    """
    Calls 'setContents' with 'errorMessage' left out, as Qt's header lets a
    program do. In a class of a program it calls what the class wrote: a
    class writes the longest form alone.

    Parameters
    ----------

    dev : Optional[QIODevice]
      Passed on as the address of its C++ object, which Qt reads for the call
      alone: it stays Python's own. None is passed on as no object.

    errorMessage : Optional[QString]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    Raises
    ------

    NotImplementedError
      Called by 'super()' in a class of a program that writes 'setContents':
      Qt's QDesignerFormWindowInterface has none of its own to run.
    """
    return self._callFilled(
        QDesignerFormWindowInterface, 'setContents', dev, errorMessage)

  @overload(str)
  @AbstractCute
  def setContents(self, contents: str) -> bool:
    """
    Qt's 'bool QDesignerFormWindowInterface::setContents(const QString
    &contents)', an abstract method: a class built on
    QDesignerFormWindowInterface writes it, and Qt calls what it wrote. No
    object is made of a class that leaves it unwritten; see 'AbstractCute'.
    Called on an eldritch object, one Qt made of a class of its own that
    writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#setContents

    Parameters
    ----------

    contents : str
      Passed on as it is: a QString is made of it for the call.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerFormWindowInterface, as 'super().setContents(contents)': Qt
      has no 'setContents' of its own to run.
    """
    #  bool QDesignerFormWindowInterface::setContents(const QString
    #      &contents)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerFormWindowInterface has no 'setContents'
      of its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZN28QDesignerFormWindowInterface11setContentsERK7QString',
        contents,
    )

  @overload(str)
  @AbstractCute
  def setAuthor(self, author: str) -> None:
    """
    Qt's 'void QDesignerFormWindowInterface::setAuthor(const QString
    &author)', an abstract method: a class built on
    QDesignerFormWindowInterface writes it, and Qt calls what it wrote. No
    object is made of a class that leaves it unwritten; see 'AbstractCute'.
    Called on an eldritch object, one Qt made of a class of its own that
    writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#setAuthor

    Parameters
    ----------

    author : str
      Passed on as it is: a QString is made of it for the call.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerFormWindowInterface, as 'super().setAuthor(author)': Qt has no
      'setAuthor' of its own to run.
    """
    #  void QDesignerFormWindowInterface::setAuthor(const QString &author)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerFormWindowInterface has no 'setAuthor'
      of its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN28QDesignerFormWindowInterface9setAuthorERK7QString',
        author,
    )

  @overload(str)
  @AbstractCute
  def setComment(self, comment: str) -> None:
    """
    Qt's 'void QDesignerFormWindowInterface::setComment(const QString
    &comment)', an abstract method: a class built on
    QDesignerFormWindowInterface writes it, and Qt calls what it wrote. No
    object is made of a class that leaves it unwritten; see 'AbstractCute'.
    Called on an eldritch object, one Qt made of a class of its own that
    writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#setComment

    Parameters
    ----------

    comment : str
      Passed on as it is: a QString is made of it for the call.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerFormWindowInterface, as 'super().setComment(comment)': Qt has
      no 'setComment' of its own to run.
    """
    #  void QDesignerFormWindowInterface::setComment(const QString &comment)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerFormWindowInterface has no 'setComment'
      of its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN28QDesignerFormWindowInterface10setCommentERK7QString',
        comment,
    )

  @overload(int, int)
  @AbstractCute
  def setLayoutDefault(self, margin: int, spacing: int) -> None:
    """
    Qt's 'void QDesignerFormWindowInterface::setLayoutDefault(int margin, int
    spacing)', an abstract method: a class built on
    QDesignerFormWindowInterface writes it, and Qt calls what it wrote. No
    object is made of a class that leaves it unwritten; see 'AbstractCute'.
    Called on an eldritch object, one Qt made of a class of its own that
    writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#setLayoutDefault

    Parameters
    ----------

    margin : int
      Passed on as it is.

    spacing : int
      Passed on as it is.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerFormWindowInterface, as 'super().setLayoutDefault(margin,
      spacing)': Qt has no 'setLayoutDefault' of its own to run.
    """
    #  void QDesignerFormWindowInterface::setLayoutDefault(int margin, int
    #      spacing)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerFormWindowInterface has no
      'setLayoutDefault' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN28QDesignerFormWindowInterface16setLayoutDefaultEii',
        margin, spacing,
    )

  @overload(str, str)
  @AbstractCute
  def setLayoutFunction(self, margin: str, spacing: str) -> None:
    """
    Qt's 'void QDesignerFormWindowInterface::setLayoutFunction(const QString
    &margin, const QString &spacing)', an abstract method: a class built on
    QDesignerFormWindowInterface writes it, and Qt calls what it wrote. No
    object is made of a class that leaves it unwritten; see 'AbstractCute'.
    Called on an eldritch object, one Qt made of a class of its own that
    writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html

    Parameters
    ----------

    margin : str
      Passed on as it is: a QString is made of it for the call.

    spacing : str
      Passed on as it is: a QString is made of it for the call.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerFormWindowInterface, as 'super().setLayoutFunction(margin,
      spacing)': Qt has no 'setLayoutFunction' of its own to run.
    """
    #  void QDesignerFormWindowInterface::setLayoutFunction(const QString
    #      &margin, const QString &spacing)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerFormWindowInterface has no
      'setLayoutFunction' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN28QDesignerFormWindowInterface17setLayoutFunctionERK7QStr'
        'ingS2_',
        margin, spacing,
    )

  @overload(str)
  @AbstractCute
  def setPixmapFunction(self, pixmapFunction: str) -> None:
    """
    Qt's 'void QDesignerFormWindowInterface::setPixmapFunction(const QString
    &pixmapFunction)', an abstract method: a class built on
    QDesignerFormWindowInterface writes it, and Qt calls what it wrote. No
    object is made of a class that leaves it unwritten; see 'AbstractCute'.
    Called on an eldritch object, one Qt made of a class of its own that
    writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html

    Parameters
    ----------

    pixmapFunction : str
      Passed on as it is: a QString is made of it for the call.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerFormWindowInterface, as
      'super().setPixmapFunction(pixmapFunction)': Qt has no
      'setPixmapFunction' of its own to run.
    """
    #  void QDesignerFormWindowInterface::setPixmapFunction(const QString
    #      &pixmapFunction)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerFormWindowInterface has no
      'setPixmapFunction' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN28QDesignerFormWindowInterface17setPixmapFunctionERK7QStr'
        'ing',
        pixmapFunction,
    )

  @overload(str)
  @AbstractCute
  def setExportMacro(self, exportMacro: str) -> None:
    """
    Qt's 'void QDesignerFormWindowInterface::setExportMacro(const QString
    &exportMacro)', an abstract method: a class built on
    QDesignerFormWindowInterface writes it, and Qt calls what it wrote. No
    object is made of a class that leaves it unwritten; see 'AbstractCute'.
    Called on an eldritch object, one Qt made of a class of its own that
    writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#setExportMacro

    Parameters
    ----------

    exportMacro : str
      Passed on as it is: a QString is made of it for the call.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerFormWindowInterface, as 'super().setExportMacro(exportMacro)':
      Qt has no 'setExportMacro' of its own to run.
    """
    #  void QDesignerFormWindowInterface::setExportMacro(const QString
    #      &exportMacro)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerFormWindowInterface has no
      'setExportMacro' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN28QDesignerFormWindowInterface14setExportMacroERK7QString',
        exportMacro,
    )

  @overload(QStringList)
  @AbstractCute
  def setIncludeHints(self, includeHints: QStringList) -> None:
    """
    Qt's 'void QDesignerFormWindowInterface::setIncludeHints(const
    QStringList &includeHints)', an abstract method: a class built on
    QDesignerFormWindowInterface writes it, and Qt calls what it wrote. No
    object is made of a class that leaves it unwritten; see 'AbstractCute'.
    Called on an eldritch object, one Qt made of a class of its own that
    writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#setIncludeHints

    Parameters
    ----------

    includeHints : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerFormWindowInterface, as
      'super().setIncludeHints(includeHints)': Qt has no 'setIncludeHints' of
      its own to run.
    """
    #  void QDesignerFormWindowInterface::setIncludeHints(const QStringList
    #      &includeHints)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerFormWindowInterface has no
      'setIncludeHints' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN28QDesignerFormWindowInterface15setIncludeHintsERK5QListI'
        '7QStringE',
        self._valueOf(includeHints),
    )

  @overload(ResourceFileSaveMode)
  @AbstractCute
  def setResourceFileSaveMode(self, behaviour: ResourceFileSaveMode) -> None:
    """
    Qt's 'void QDesignerFormWindowInterface::setResourceFileSaveMode(
    ResourceFileSaveMode behaviour)', an abstract method: a class built on
    QDesignerFormWindowInterface writes it, and Qt calls what it wrote. No
    object is made of a class that leaves it unwritten; see 'AbstractCute'.
    Called on an eldritch object, one Qt made of a class of its own that
    writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html

    Parameters
    ----------

    behaviour : ResourceFileSaveMode
      Passed on as its number.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerFormWindowInterface, as
      'super().setResourceFileSaveMode(behaviour)': Qt has no
      'setResourceFileSaveMode' of its own to run.
    """
    #  void QDesignerFormWindowInterface::setResourceFileSaveMode(
    #      ResourceFileSaveMode behaviour)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerFormWindowInterface has no
      'setResourceFileSaveMode' of its own: it is an abstract method,
      which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN28QDesignerFormWindowInterface23setResourceFileSaveModeEN'
        'S_20ResourceFileSaveModeE',
        behaviour.value,
    )

  @overload(int)
  @AbstractCute
  def setCurrentTool(self, index: int) -> None:
    """
    Qt's 'void QDesignerFormWindowInterface::setCurrentTool(int index)', an
    abstract method: a class built on QDesignerFormWindowInterface writes it,
    and Qt calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#setCurrentTool

    Parameters
    ----------

    index : int
      Passed on as it is.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerFormWindowInterface, as 'super().setCurrentTool(index)': Qt
      has no 'setCurrentTool' of its own to run.
    """
    #  void QDesignerFormWindowInterface::setCurrentTool(int index)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerFormWindowInterface has no
      'setCurrentTool' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN28QDesignerFormWindowInterface14setCurrentToolEi', index,
    )

  @overload(QWidget)
  @overload(NoneType)
  @AbstractCute
  def setMainContainer(self, mainContainer: Optional[QWidget]) -> None:
    """
    Qt's 'void QDesignerFormWindowInterface::setMainContainer(QWidget
    *mainContainer)', an abstract method: a class built on
    QDesignerFormWindowInterface writes it, and Qt calls what it wrote. No
    object is made of a class that leaves it unwritten; see 'AbstractCute'.
    Called on an eldritch object, one Qt made of a class of its own that
    writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#setMainContainer

    Parameters
    ----------

    mainContainer : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerFormWindowInterface, as
      'super().setMainContainer(mainContainer)': Qt has no 'setMainContainer'
      of its own to run.
    """
    #  void QDesignerFormWindowInterface::setMainContainer(QWidget
    #      *mainContainer)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerFormWindowInterface has no
      'setMainContainer' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN28QDesignerFormWindowInterface16setMainContainerEP7QWidge'
        't',
        self._addressOf(mainContainer),
    )

  @overload(Feature)
  @AbstractCute
  def setFeatures(self, f: Feature) -> None:
    """
    Qt's 'void QDesignerFormWindowInterface::setFeatures(Feature f)', an
    abstract method: a class built on QDesignerFormWindowInterface writes it,
    and Qt calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#setFeatures

    Parameters
    ----------

    f : Feature
      Passed on as its number.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerFormWindowInterface, as 'super().setFeatures(f)': Qt has no
      'setFeatures' of its own to run.
    """
    #  void QDesignerFormWindowInterface::setFeatures(Feature f)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerFormWindowInterface has no 'setFeatures'
      of its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN28QDesignerFormWindowInterface11setFeaturesE6QFlagsINS_11'
        'FeatureFlagEE',
        f.value,
    )

  @overload(bool)
  @AbstractCute
  def setDirty(self, dirty: bool) -> None:
    """
    Qt's 'void QDesignerFormWindowInterface::setDirty(bool dirty)', an
    abstract method: a class built on QDesignerFormWindowInterface writes it,
    and Qt calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#setDirty

    Parameters
    ----------

    dirty : bool
      Passed on as it is.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerFormWindowInterface, as 'super().setDirty(dirty)': Qt has no
      'setDirty' of its own to run.
    """
    #  void QDesignerFormWindowInterface::setDirty(bool dirty)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerFormWindowInterface has no 'setDirty' of
      its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN28QDesignerFormWindowInterface8setDirtyEb', dirty,
    )

  @overload(QPoint)
  @AbstractCute
  def setGrid(self, grid: QPoint) -> None:
    """
    Qt's 'void QDesignerFormWindowInterface::setGrid(const QPoint &grid)', an
    abstract method: a class built on QDesignerFormWindowInterface writes it,
    and Qt calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#setGrid

    Parameters
    ----------

    grid : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerFormWindowInterface, as 'super().setGrid(grid)': Qt has no
      'setGrid' of its own to run.
    """
    #  void QDesignerFormWindowInterface::setGrid(const QPoint &grid)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerFormWindowInterface has no 'setGrid' of
      its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN28QDesignerFormWindowInterface7setGridERK6QPoint',
        self._valueOf(grid),
    )

  @overload(str)
  @AbstractCute
  def setFileName(self, fileName: str) -> None:
    """
    Qt's 'void QDesignerFormWindowInterface::setFileName(const QString
    &fileName)', an abstract method: a class built on
    QDesignerFormWindowInterface writes it, and Qt calls what it wrote. No
    object is made of a class that leaves it unwritten; see 'AbstractCute'.
    Called on an eldritch object, one Qt made of a class of its own that
    writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#setFileName

    Parameters
    ----------

    fileName : str
      Passed on as it is: a QString is made of it for the call.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerFormWindowInterface, as 'super().setFileName(fileName)': Qt
      has no 'setFileName' of its own to run.
    """
    #  void QDesignerFormWindowInterface::setFileName(const QString
    #      &fileName)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerFormWindowInterface has no 'setFileName'
      of its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN28QDesignerFormWindowInterface11setFileNameERK7QString',
        fileName,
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
    Calls Qt's
    'QDesignerFormWindowInterface::QDesignerFormWindowInterface(QWidget
    *parent, Qt::WindowFlags flags)' at once: Qt watches the object from then
    on.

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

  @AbstractCute
  def layoutDefault(self) -> Tuple[int, int]:
    """
    Qt's 'void QDesignerFormWindowInterface::layoutDefault(int *margin, int
    *spacing)', an abstract method: a class built on
    QDesignerFormWindowInterface writes it, and Qt calls what it wrote. No
    object is made of a class that leaves it unwritten; see 'AbstractCute'.
    Called on an eldritch object, one Qt made of a class of its own that
    writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#layoutDefault

    Returns
    -------

    Tuple[int, int]
      The numbers Qt takes back for 'margin' and 'spacing', written nowhere
      where Qt hands no place for one.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerFormWindowInterface, as 'super().layoutDefault()': Qt has no
      'layoutDefault' of its own to run.
    """
    #  void QDesignerFormWindowInterface::layoutDefault(int *margin, int
    #      *spacing)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerFormWindowInterface has no
      'layoutDefault' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    margin = ctypes.c_int()
    spacing = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN28QDesignerFormWindowInterface13layoutDefaultEPiS0_',
        ctypes.addressof(margin), ctypes.addressof(spacing),
    )
    return margin.value, spacing.value

  @overload(QString, QString)
  @overload(QString, NoneType)
  @overload(NoneType, QString)
  @overload(NoneType, NoneType)
  @AbstractCute
  def layoutFunction(
      self,
      margin: Optional[QString],
      spacing: Optional[QString],
  ) -> None:
    """
    Qt's 'void QDesignerFormWindowInterface::layoutFunction(QString *margin,
    QString *spacing)', an abstract method: a class built on
    QDesignerFormWindowInterface writes it, and Qt calls what it wrote. No
    object is made of a class that leaves it unwritten; see 'AbstractCute'.
    Called on an eldritch object, one Qt made of a class of its own that
    writes the method in C++, it calls Qt.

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

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerFormWindowInterface, as 'super().layoutFunction(margin,
      spacing)': Qt has no 'layoutFunction' of its own to run.
    """
    #  void QDesignerFormWindowInterface::layoutFunction(QString *margin,
    #      QString *spacing)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerFormWindowInterface has no
      'layoutFunction' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN28QDesignerFormWindowInterface14layoutFunctionEP7QStringS'
        '1_',
        self._addressOf(margin), self._addressOf(spacing),
    )

  @overload(QDesignerFormWindowToolInterface)
  @overload(NoneType)
  @AbstractCute
  def registerTool(
      self,
      tool: Optional[QDesignerFormWindowToolInterface],
  ) -> None:
    """
    Qt's 'void QDesignerFormWindowInterface::registerTool(
    QDesignerFormWindowToolInterface *tool)', an abstract method: a class
    built on QDesignerFormWindowInterface writes it, and Qt calls what it
    wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#registerTool

    Parameters
    ----------

    tool : Optional[QDesignerFormWindowToolInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerFormWindowInterface, as 'super().registerTool(tool)': Qt has
      no 'registerTool' of its own to run.
    """
    #  void QDesignerFormWindowInterface::registerTool(
    #      QDesignerFormWindowToolInterface *tool)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerFormWindowInterface has no
      'registerTool' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN28QDesignerFormWindowInterface12registerToolEP32QDesigner'
        'FormWindowToolInterface',
        self._addressOf(tool),
    )

  @overload(str)
  @AbstractCute
  def beginCommand(self, description: str) -> None:
    """
    Qt's 'void QDesignerFormWindowInterface::beginCommand(const QString
    &description)', an abstract method: a class built on
    QDesignerFormWindowInterface writes it, and Qt calls what it wrote. No
    object is made of a class that leaves it unwritten; see 'AbstractCute'.
    Called on an eldritch object, one Qt made of a class of its own that
    writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#beginCommand

    Parameters
    ----------

    description : str
      Passed on as it is: a QString is made of it for the call.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerFormWindowInterface, as 'super().beginCommand(description)':
      Qt has no 'beginCommand' of its own to run.
    """
    #  void QDesignerFormWindowInterface::beginCommand(const QString
    #      &description)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerFormWindowInterface has no
      'beginCommand' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN28QDesignerFormWindowInterface12beginCommandERK7QString',
        description,
    )

  @AbstractCute
  def endCommand(self) -> None:
    """
    Qt's 'void QDesignerFormWindowInterface::endCommand()', an abstract
    method: a class built on QDesignerFormWindowInterface writes it, and Qt
    calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#endCommand

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerFormWindowInterface, as 'super().endCommand()': Qt has no
      'endCommand' of its own to run.
    """
    #  void QDesignerFormWindowInterface::endCommand()
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerFormWindowInterface has no 'endCommand'
      of its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN28QDesignerFormWindowInterface10endCommandEv',
    )

  @overload(QList[QWidget])
  @AbstractCute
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

    Called on an object Qt made of a class of its own, it calls Qt's,
    which that class writes in C++: Qt simplifies
    'widgets' in place, and the same list is given back.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerFormWindowInterface, as
      'super().simplifySelection(...)': Qt has no
      'simplifySelection' of its own to run.
    """
    #  Written by hand on 2026-12-14 (the ledger's P79): the call to Qt,
    #  for a form window Qt made of a class of its own. Qt is handed the
    #  C++ list behind 'widgets' and changes it in place.
    #  void QDesignerFormWindowInterface::simplifySelection(QList<QWidget
    #  *> *widgets) const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerFormWindowInterface has no
      'simplifySelection' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZNK28QDesignerFormWindowInterface17simplifySelectionEP5QLis'
        'tIP7QWidgetE',
        self._valueOf(widgets),
    )
    return widgets

  @AbstractCute
  def emitSelectionChanged(self) -> None:
    """
    Qt's 'void QDesignerFormWindowInterface::emitSelectionChanged()', an
    abstract method: a class built on QDesignerFormWindowInterface writes it,
    and Qt calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerFormWindowInterface, as 'super().emitSelectionChanged()': Qt
      has no 'emitSelectionChanged' of its own to run.
    """
    #  void QDesignerFormWindowInterface::emitSelectionChanged()
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerFormWindowInterface has no
      'emitSelectionChanged' of its own: it is an abstract method, which
      '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN28QDesignerFormWindowInterface20emitSelectionChangedEv',
    )

  @overload(str)
  @AbstractCute
  def addResourceFile(self, path: str) -> None:
    """
    Qt's 'void QDesignerFormWindowInterface::addResourceFile(const QString
    &path)', an abstract method: a class built on
    QDesignerFormWindowInterface writes it, and Qt calls what it wrote. No
    object is made of a class that leaves it unwritten; see 'AbstractCute'.
    Called on an eldritch object, one Qt made of a class of its own that
    writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#addResourceFile

    Parameters
    ----------

    path : str
      Passed on as it is: a QString is made of it for the call.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerFormWindowInterface, as 'super().addResourceFile(path)': Qt
      has no 'addResourceFile' of its own to run.
    """
    #  void QDesignerFormWindowInterface::addResourceFile(const QString
    #      &path)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerFormWindowInterface has no
      'addResourceFile' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN28QDesignerFormWindowInterface15addResourceFileERK7QStrin'
        'g',
        path,
    )

  @overload(str)
  @AbstractCute
  def removeResourceFile(self, path: str) -> None:
    """
    Qt's 'void QDesignerFormWindowInterface::removeResourceFile(const QString
    &path)', an abstract method: a class built on
    QDesignerFormWindowInterface writes it, and Qt calls what it wrote. No
    object is made of a class that leaves it unwritten; see 'AbstractCute'.
    Called on an eldritch object, one Qt made of a class of its own that
    writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html

    Parameters
    ----------

    path : str
      Passed on as it is: a QString is made of it for the call.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerFormWindowInterface, as 'super().removeResourceFile(path)': Qt
      has no 'removeResourceFile' of its own to run.
    """
    #  void QDesignerFormWindowInterface::removeResourceFile(const QString
    #      &path)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerFormWindowInterface has no
      'removeResourceFile' of its own: it is an abstract method, which
      '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN28QDesignerFormWindowInterface18removeResourceFileERK7QSt'
        'ring',
        path,
    )

  @overload(QObject)
  @overload(NoneType)
  @AbstractCute
  def ensureUniqueObjectName(self, object: Optional[QObject]) -> None:
    """
    Qt's 'void QDesignerFormWindowInterface::ensureUniqueObjectName(QObject
    *object)', an abstract method: a class built on
    QDesignerFormWindowInterface writes it, and Qt calls what it wrote. No
    object is made of a class that leaves it unwritten; see 'AbstractCute'.
    Called on an eldritch object, one Qt made of a class of its own that
    writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerFormWindowInterface, as
      'super().ensureUniqueObjectName(object)': Qt has no
      'ensureUniqueObjectName' of its own to run.
    """
    #  void QDesignerFormWindowInterface::ensureUniqueObjectName(QObject
    #      *object)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerFormWindowInterface has no
      'ensureUniqueObjectName' of its own: it is an abstract method, which
      '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN28QDesignerFormWindowInterface22ensureUniqueObjectNameEP7'
        'QObject',
        self._addressOf(object),
    )

  @overload(QWidget)
  @overload(NoneType)
  @AbstractCute
  def manageWidget(self, widget: Optional[QWidget]) -> None:
    """
    Qt's 'void QDesignerFormWindowInterface::manageWidget(QWidget *widget)',
    an abstract method: a class built on QDesignerFormWindowInterface writes
    it, and Qt calls what it wrote. No object is made of a class that leaves
    it unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt
    made of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#manageWidget

    Parameters
    ----------

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerFormWindowInterface, as 'super().manageWidget(widget)': Qt has
      no 'manageWidget' of its own to run.
    """
    #  void QDesignerFormWindowInterface::manageWidget(QWidget *widget)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerFormWindowInterface has no
      'manageWidget' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN28QDesignerFormWindowInterface12manageWidgetEP7QWidget',
        self._addressOf(widget),
    )

  @overload(QWidget)
  @overload(NoneType)
  @AbstractCute
  def unmanageWidget(self, widget: Optional[QWidget]) -> None:
    """
    Qt's 'void QDesignerFormWindowInterface::unmanageWidget(QWidget
    *widget)', an abstract method: a class built on
    QDesignerFormWindowInterface writes it, and Qt calls what it wrote. No
    object is made of a class that leaves it unwritten; see 'AbstractCute'.
    Called on an eldritch object, one Qt made of a class of its own that
    writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#unmanageWidget

    Parameters
    ----------

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerFormWindowInterface, as 'super().unmanageWidget(widget)': Qt
      has no 'unmanageWidget' of its own to run.
    """
    #  void QDesignerFormWindowInterface::unmanageWidget(QWidget *widget)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerFormWindowInterface has no
      'unmanageWidget' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN28QDesignerFormWindowInterface14unmanageWidgetEP7QWidget',
        self._addressOf(widget),
    )

  @overload(bool)
  @AbstractCute
  def clearSelection(self, changePropertyDisplay: bool) -> None:
    """
    Qt's 'void QDesignerFormWindowInterface::clearSelection(bool
    changePropertyDisplay)', an abstract method: a class built on
    QDesignerFormWindowInterface writes it, and Qt calls what it wrote. No
    object is made of a class that leaves it unwritten; see 'AbstractCute'.
    Called on an eldritch object, one Qt made of a class of its own that
    writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#clearSelection

    Parameters
    ----------

    changePropertyDisplay : bool
      Passed on as it is.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerFormWindowInterface, as
      'super().clearSelection(changePropertyDisplay)': Qt has no
      'clearSelection' of its own to run.
    """
    #  void QDesignerFormWindowInterface::clearSelection(bool
    #      changePropertyDisplay)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerFormWindowInterface has no
      'clearSelection' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN28QDesignerFormWindowInterface14clearSelectionEb',
        changePropertyDisplay,
    )

  @overload()
  def clearSelection(self, changePropertyDisplay: bool = True) -> None:
    """
    Calls 'clearSelection' with 'changePropertyDisplay' left out, as Qt's
    header lets a program do. In a class of a program it calls what the class
    wrote: a class writes the longest form alone.

    Parameters
    ----------

    changePropertyDisplay : bool
      Passed on as it is. May be left out, as in Qt: it is then True.

    Raises
    ------

    NotImplementedError
      Called by 'super()' in a class of a program that writes
      'clearSelection': Qt's QDesignerFormWindowInterface has none of its own
      to run.
    """
    self._callFilled(
        QDesignerFormWindowInterface, 'clearSelection',
        changePropertyDisplay)

  @overload(QWidget, bool)
  @overload(NoneType, bool)
  @AbstractCute
  def selectWidget(self, w: Optional[QWidget], select: bool) -> None:
    """
    Qt's 'void QDesignerFormWindowInterface::selectWidget(QWidget *w, bool
    select)', an abstract method: a class built on
    QDesignerFormWindowInterface writes it, and Qt calls what it wrote. No
    object is made of a class that leaves it unwritten; see 'AbstractCute'.
    Called on an eldritch object, one Qt made of a class of its own that
    writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#selectWidget

    Parameters
    ----------

    w : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    select : bool
      Passed on as it is.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerFormWindowInterface, as 'super().selectWidget(w, select)': Qt
      has no 'selectWidget' of its own to run.
    """
    #  void QDesignerFormWindowInterface::selectWidget(QWidget *w, bool
    #      select)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerFormWindowInterface has no
      'selectWidget' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN28QDesignerFormWindowInterface12selectWidgetEP7QWidgetb',
        self._addressOf(w), select,
    )

  @overload(QWidget)
  @overload(NoneType)
  def selectWidget(self, w: Optional[QWidget], select: bool = True) -> None:
    """
    Calls 'selectWidget' with 'select' left out, as Qt's header lets a
    program do. In a class of a program it calls what the class wrote: a
    class writes the longest form alone.

    Parameters
    ----------

    w : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    select : bool
      Passed on as it is. May be left out, as in Qt: it is then True.

    Raises
    ------

    NotImplementedError
      Called by 'super()' in a class of a program that writes 'selectWidget':
      Qt's QDesignerFormWindowInterface has none of its own to run.
    """
    self._callFilled(QDesignerFormWindowInterface, 'selectWidget', w, select)

  @AbstractCute
  def editWidgets(self) -> None:
    """
    Qt's 'void QDesignerFormWindowInterface::editWidgets()', an abstract
    method: a class built on QDesignerFormWindowInterface writes it, and Qt
    calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowinterface.html#editWidgets

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerFormWindowInterface, as 'super().editWidgets()': Qt has no
      'editWidgets' of its own to run.
    """
    #  void QDesignerFormWindowInterface::editWidgets()
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerFormWindowInterface has no 'editWidgets'
      of its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN28QDesignerFormWindowInterface11editWidgetsEv',
    )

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
    self._needResources()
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
