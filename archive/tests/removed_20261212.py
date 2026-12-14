#  Test methods taken out on 2026-12-12: each tests what the
#  public-only course of 2026-12-08 took out of cutienator, and
#  failed where its module ran alone since (a discover run hid
#  it: a QCoreApplication made first skips their classes). Two
#  modules went whole, beside this file:
#  test_stubs_by_hand_g14_qtgui.py (QBasicPlatformVulkanInstance)
#  and test_stubs_by_hand_g22_qtopengl.py ('init' of the backends
#  of OpenGL, private in qopenglversionfunctions.h).
#
#  The numbers of Vulkan the tests of test_stubs_by_hand_g25_qtquick.py
#  below name, as vulkan_core.h has them (the module has the last four
#  again, with the tests that came back to it; the first two are named
#  here alone):
#  VK_NULL_HANDLE = 0
#  VK_IMAGE_LAYOUT_UNDEFINED = 0
#  VK_IMAGE_LAYOUT_COLOR_ATTACHMENT_OPTIMAL = 2
#  VK_IMAGE_LAYOUT_SHADER_READ_ONLY_OPTIMAL = 5
#  VK_FORMAT_R8G8B8A8_UNORM = 37
#  VK_FORMAT_R8G8B8A8_SRGB = 43


#  From tests/test_function_templates_rest_gui_qml.py, class TestFunctionTemplatesRestGuiQml:
  def test_window(self) -> None:
    """A window has no native interface before 'create', then that of
    its platform alone, and none again after 'destroy'."""
    from cutienator.QtGui import QNativeInterface, QWindow
    private = QNativeInterface.Private
    classes = dict(xcb=private.QXcbWindow, wayland=private.QWaylandWindow)
    window = QWindow()
    for cls in classes.values():
      found = self._orElsewhere(lambda: window.nativeInterface(cls))
      self.assertIn(found, (None, NotImplemented))
      if sys.platform.startswith('linux'):
        self.assertIsNone(found)
    window.create()
    for platform, cls in classes.items():
      found = self._orElsewhere(lambda: window.nativeInterface(cls))
      if platform == self.app.platformName():
        self.assertIsInstance(found, cls)
        self.assertIs(window.nativeInterface(cls), found)
      else:
        self.assertIn(found, (None, NotImplemented))
    window.destroy()
    for cls in classes.values():
      found = self._orElsewhere(lambda: window.nativeInterface(cls))
      self.assertIn(found, (None, NotImplemented))


#  From tests/test_function_templates_rest_gui_qml.py, class TestFunctionTemplatesRestGuiQml:
  def test_screen(self) -> None:
    """A screen has the native interface of its platform alone. The one
    of X11 is declared in a header apart, and stands on a ritual of
    2026-12-06."""
    from cutienator.QtGui import QNativeInterface
    screen = self.app.primaryScreen()
    platform = self.app.platformName()
    wayland = QNativeInterface.QWaylandScreen
    found = self._orElsewhere(lambda: screen.nativeInterface(wayland))
    if platform == 'wayland':
      self.assertIsInstance(found, wayland)
      self.assertIs(screen.nativeInterface(wayland), found)
    else:
      self.assertIn(found, (None, NotImplemented))
    if sys.platform.startswith('linux'):
      self.assertIsNot(found, NotImplemented)
    #  No system cutienator is built on has Renesas' VSP2 screens.
    with self.assertRaises(NotImplementedError):
      screen.nativeInterface(QNativeInterface.Private.QVsp2Screen)
    xcb = QNativeInterface.Private.QXcbScreen
    if not sys.platform.startswith('linux'):
      with self.assertRaises(NotImplementedError):
        screen.nativeInterface(xcb)
      return
    found = self._orSkip(lambda: screen.nativeInterface(xcb))
    if platform == 'xcb':
      self.assertIsInstance(found, xcb)
    else:
      self.assertIsNone(found)


#  From tests/test_function_templates_rest_gui_qml.py, class TestFunctionTemplatesRestGuiQml:
  def _holders(self) -> Tuple[Tuple[Any, type], ...]:
    """Gives an object of each class with a 'nativeInterface', each with
    a cute class of a native interface Qt declares for it, or for
    another class where cutienator has none."""
    from cutienator.QtGui import QNativeInterface as Gui
    from cutienator.QtGui import QOffscreenSurface, QOpenGLContext, QWindow
    from cutienator.QtQuick import QNativeInterface as Quick
    texture = self._orElsewhere(self._createTexture)
    holders = (
        (QWindow(), Gui.Private.QXcbWindow),
        (self.app.primaryScreen(), Gui.QWaylandScreen),
        (QOpenGLContext(), Gui.QEGLContext),
        (QOffscreenSurface(), Gui.QX11Application),
        (texture, Quick.QSGOpenGLTexture),
    )
    return (*(pair for pair in holders if pair[0] is not NotImplemented),)


#  From tests/test_function_templates_rest_gui_qml.py, class TestFunctionTemplatesRestGuiQml:
  def test_refusals(self) -> None:
    """What is no cute class of a native interface Qt declares for the
    class at hand is refused with TypeError before C++, and says what Qt
    takes: no class, another class, a native interface of another class,
    and a class of a program built on a right one."""
    holders = self._holders()
    self.assertGreaterEqual(len(holders), 4)
    for place, (holder, right) in enumerate(holders):
      other = holders[place - 1][1]

      class Mine(right):
        """A class of a program built on a cute native interface."""

      for wrong in (int, object, type(holder), other, Mine, 5, None,
                    right.__name__, (right,), right.TypeInfo):
        with self.assertRaises(TypeError) as caught:
          holder.nativeInterface(wrong)
        self.assertIn('QNativeInterface::', str(caught.exception))
      with self.assertRaises(TypeError):
        holder.nativeInterface()
      with self.assertRaises(TypeError):
        holder.nativeInterface(right, right)


#  From tests/test_function_templates_rest_gui_qml.py, class TestFunctionTemplatesRestGuiQml:
  def test_integration_call_refusals(self) -> None:
    """What the C++ compiler refuses of 'call', Python refuses before
    C++ with TypeError: no function, a function of no cute class, and
    arguments the function does not take. A function of a cute class
    cutienator has no ritual of 'call' for says so."""
    from cutienator.QtGui import QGuiApplicationPrivate, QNativeInterface
    from cutienator.QtGui import QScreen
    integration = QGuiApplicationPrivate.platformIntegration()
    self.assertIsNotNone(integration)
    egl = QNativeInterface.Private.QEGLIntegration.createOpenGLContext
    glx = QNativeInterface.Private.QGLXIntegration.createOpenGLContext
    wrongs = (
        (),
        (None, None, None),
        (None, None, None, 'createOpenGLContext'),
        (None, None, None, len),
        (None, None, None, lambda *args: None),
        (None, None, None, QNativeInterface.Private.QEGLIntegration),
        (None, None, None, egl.__get__(integration)),
        (egl,),
        (None, None, egl),
        (None, None, None, None, egl),
        (None, None, 5, egl),
        (None, None, integration, egl),
        ('context', None, None, egl),
        (None, [1, 2], None, egl),
        (2.5, None, None, glx),
        (True, None, None, glx),
        ('context', None, None, glx),
        (None, (1, 2), None, glx),
        (egl, None, None, None),
    )
    for wrong in wrongs:
      with self.assertRaises(TypeError):
        integration.call(*wrong)
    #  A whole number that is no address of the machine.
    most = 2 ** (8 * ctypes.sizeof(ctypes.c_void_p))
    wrongs = (
        (-1, None, None, glx),
        (most, None, None, glx),
        (None, -1, None, glx),
        (most * 64, None, None, egl),
        (None, -4096, None, egl),
    )
    for wrong in wrongs:
      with self.assertRaises(OverflowError):
        integration.call(*wrong)
    with self.assertRaises(NotImplementedError) as caught:
      integration.call(QScreen.name)
    self.assertIn('QScreen::name', str(caught.exception))
    self.assertIn('QEGLIntegration', str(caught.exception))


#  From tests/test_function_templates_rest_gui_qml.py, class TestFunctionTemplatesRestGuiQml:
  def test_integration_call(self) -> None:
    """Qt's template asks whether the integration is of the interface:
    the one of 'offscreen' is of neither, so nothing is called and
    nothing comes back, whatever is handed over."""
    from cutienator.QtGui import QGuiApplicationPrivate, QNativeInterface
    from cutienator.QtGui import QOpenGLContext
    if self.app.platformName() != 'offscreen':
      self.skipTest('the integration of this platform may be of the '
                    'interface, and would then make a context')
    integration = QGuiApplicationPrivate.platformIntegration()
    egl = QNativeInterface.Private.QEGLIntegration.createOpenGLContext
    glx = QNativeInterface.Private.QGLXIntegration.createOpenGLContext
    share = QOpenGLContext()
    for function in (egl, glx):
      found = self._orSkip(
          lambda: integration.call(None, None, None, function))
      self.assertIsNone(found)
      self.assertIsNone(integration.call(0, None, None, function))
      self.assertIsNone(integration.call(4096, None, share, function))
      most = 2 ** (8 * ctypes.sizeof(ctypes.c_void_p)) - 1
      self.assertIsNone(integration.call(most, most, None, function))
      self.assertIsNone(
          integration.call(None, bytearray(8), share, function))
    self.assertIsNone(
        integration.call(bytearray(8), bytearray(8), None, egl))


#  From tests/test_function_templates_rest_media_misc.py, class TestFunctionTemplatesRestMediaMisc:
  def _painting(self) -> Any:
    """Gives a painter factory with its painter made, on Qt's graphics
    backend that draws nothing ('Null'), which every machine has, with
    the QRhi it stands on; skips the test where that cannot be had."""
    from cutienator.QtGui import QGuiApplication
    if not isinstance(self.app, QGuiApplication):
      self.skipTest('needs a QGuiApplication, and a QCoreApplication was '
                    'made before these tests')
    from cutienator.QtCanvasPainter import QCanvasPainterFactory
    from cutienator.QtGui import QRhi, QRhiNullInitParams
    rhi = self._orSkip(lambda: QRhi.create(
        QRhi.Implementation.Null, QRhiNullInitParams()))
    if rhi is None:
      self.skipTest("Qt made no QRhi of its backend 'Null' here")
    factory = self._orSkip(QCanvasPainterFactory)
    if self._orSkip(lambda: factory.create(rhi)) is None:
      self.skipTest('Qt made no canvas painter here')
    return factory, rhi


#  From tests/test_function_templates_rest_media_misc.py, class TestFunctionTemplatesRestMediaMisc:
  def test_grab_canvas_of_the_driver(self) -> None:
    """Qt hands the function the picture of the canvas, a QImage of
    Python's own; a function taking nothing is called with nothing; and
    Python holds the function exactly as long as Qt does."""
    from cutienator.QtCanvasPainter import QCanvasOffscreenCanvas
    from cutienator.QtCanvasPainter import QCanvasRhiPaintDriver
    from cutienator.QtCore import QObject, QSize
    from cutienator.QtGui import QColor, QImage
    factory, rhi = self._painting()
    driver = factory.paintDriver()
    self.assertIsInstance(driver, QCanvasRhiPaintDriver)
    canvas = factory.painter().createCanvas(QSize(16, 8))
    self.assertFalse(canvas.isNull())
    held = QCanvasRhiPaintDriver._getGrabHold()[2]
    before = len(held)
    pictures = []
    self._orSkip(lambda: driver.grabCanvas(canvas, None, pictures.append))
    #  Outside a frame Qt reads the texture back before it returns.
    self.assertEqual(len(pictures), 1)
    self.assertEqual(len(held), before)
    picture = pictures[0]
    self.assertIsInstance(picture, QImage)
    self.assertTrue(picture.uglySide.isOwned())
    self.assertEqual((picture.width(), picture.height()), (16, 8))
    self.assertFalse(picture.isNull())
    #  Its pixels are its own: they are written and read after the call.
    picture.fill(QColor(10, 20, 30))
    self.assertEqual(picture.pixelColor(3, 3).green(), 20)
    #  With a context, and a function taking nothing.
    context = QObject()
    sizes, calls = [], []
    driver.grabCanvas(
        canvas, context, lambda image: sizes.append(image.width()))
    driver.grabCanvas(canvas, None, lambda: calls.append(None))
    self.assertEqual(sizes, [16])
    self.assertEqual(calls, [None])
    #  A null canvas: Qt says so on the console, calls nothing and lets
    #  go of the function.
    driver.grabCanvas(QCanvasOffscreenCanvas(), None, pictures.append)
    self.assertEqual(len(pictures), 1)
    self.assertEqual(len(held), before)

    #  What the function raises is raised where Python was.
    def fail(image: Any) -> None:
      """Raises with the picture."""
      raise KeyError('from the function')

    with self.assertRaises(KeyError):
      driver.grabCanvas(canvas, None, fail)
    self.assertEqual(len(held), before)
    #  After 'destroy' the renderer is no longer valid: C++ ends the
    #  program there, Python refuses, until 'create' again.
    factory.destroy()
    self.assertFalse(factory.isValid())
    with self.assertRaises(RuntimeError) as caught:
      driver.grabCanvas(canvas, None, pictures.append)
    self.assertIn('destroy', str(caught.exception))
    self.assertEqual(len(held), before)
    self.assertEqual(len(pictures), 1)
    factory.create(rhi)
    canvas = factory.painter().createCanvas(QSize(16, 8))
    driver.grabCanvas(canvas, None, pictures.append)
    self.assertEqual(len(pictures), 2)
    self.assertEqual(len(held), before)


#  From tests/test_ledger_by_hand_qml_list_property.py, class TestLedgerByHandQmlListProperty:
  def test_transform_of_quick_item(self) -> None:
    """QQuickItem.transform: a list of QQuickTransform, all six
    functions offered, each through Qt's own."""
    from cutienator.QtQuick import QQuickItem, QQuickRotation, QQuickScale
    from cutienator.QtQml import QQmlListProperty
    item = QQuickItem()
    transforms = item.transform()
    self.assertIsInstance(transforms, QQmlListProperty)
    self.assertEqual(self._orSkip(lambda: len(transforms)), 0)
    self.assertIs(transforms.object(), item)
    rotation, scale = QQuickRotation(), QQuickScale()
    transforms.append(rotation)
    transforms.append(scale)
    self.assertEqual(len(transforms), 2)
    self.assertIs(transforms[0], rotation)
    self.assertIs(transforms[-1], scale)
    self.assertEqual(list(transforms), [rotation, scale])
    transforms.replace(1, QQuickRotation())
    self.assertIsInstance(transforms[1], QQuickRotation)
    transforms.removeLast()
    self.assertEqual(list(transforms), [rotation])
    transforms.clear()
    self.assertEqual(len(transforms), 0)


#  From tests/test_ledger_by_hand_qml_list_property.py, class TestLedgerByHandQmlListProperty:
  def test_refusals(self) -> None:
    """What C++ would take wrongly never reaches it."""
    from cutienator.QtCore import QObject
    from cutienator.QtQuick import QQuickItem, QQuickRotation
    item = QQuickItem()
    transforms = item.transform()
    self._orSkip(lambda: len(transforms))
    plain = QObject()
    with self.assertRaises(TypeException):
      transforms.append(plain)
    self.assertFalse(plain.uglySide.isKept())
    with self.assertRaises(TypeException):
      transforms.append(5)
    transforms.append(QQuickRotation())
    for place in (1, 2, -1, 2 ** 70):
      with self.assertRaises(IndexError):
        transforms.at(place)
      with self.assertRaises(IndexError):
        transforms.replace(place, QQuickRotation())
    with self.assertRaises(IndexError):
      transforms[-2]
    with self.assertRaises(TypeError):
      transforms[0:1]
    with self.assertRaises(TypeException):
      transforms['0']
    with self.assertRaises(TypeException):
      transforms.at(0.0)
    for place in (True, False):
      with self.assertRaises(TypeException):
        transforms.at(place)
      with self.assertRaises(TypeException):
        transforms[place]
      with self.assertRaises(TypeException):
        transforms[place] = QQuickRotation()
      with self.assertRaises(TypeException):
        transforms.replace(place, QQuickRotation())
    self.assertEqual(len(transforms), 1)


#  From tests/test_ledger_by_hand_qtgui_2.py, class TestLedgerByHandQtGui2:
  def test_rhi_begin_frame_flags(self) -> None:
    """QRhi.BeginFrameFlag has no names: its one value is NULL."""
    from cutienator.QtGui import QRhi
    self.assertIs(QRhi.BeginFrameFlags, QRhi.BeginFrameFlag)
    self.assertIs(QRhi.BeginFrameFlags(), QRhi.BeginFrameFlag.NULL)
    self.assertEqual(QRhi.BeginFrameFlags().value, 0)
    self.assertEqual(list(QRhi.BeginFrameFlag), [])


#  From tests/test_ledger_by_hand_qtgui_2.py, class TestLedgerByHandQtGui2:
  def test_rhi_offscreen_frame(self) -> None:
    """A frame of the Null backend, with the command buffer Qt writes
    given back after the result."""
    from cutienator.occult import Rituals
    from cutienator.QtGui import QRhi, QRhiCommandBuffer
    rhi = QRhi.create(QRhi.Implementation.Null, None)
    self.assertIsNotNone(rhi)
    try:
      result, cb = rhi.beginOffscreenFrame()
      self.assertIs(result, QRhi.FrameOpResult.FrameOpSuccess)
      self.assertIsInstance(cb, QRhiCommandBuffer)
      self.assertTrue(rhi.isRecordingFrame())
      #  Within a frame, Qt ignores the call and writes no buffer.
      again = rhi.beginOffscreenFrame(QRhi.BeginFrameFlags())
      self.assertEqual(again, (QRhi.FrameOpResult.FrameOpSuccess, None))
      self.assertIs(rhi.endOffscreenFrame(),
                    QRhi.FrameOpResult.FrameOpSuccess)
      self.assertFalse(rhi.isRecordingFrame())
      result, other = rhi.beginOffscreenFrame(QRhi.BeginFrameFlag.NULL)
      self.assertIs(result, QRhi.FrameOpResult.FrameOpSuccess)
      #  The Null backend has one command buffer for offscreen frames.
      self.assertIs(other, cb)
      rhi.endOffscreenFrame()
      with self.assertRaises(DispatchException):
        rhi.beginOffscreenFrame(QRhi.EndFrameFlag.SkipPresent)
      with self.assertRaises(DispatchException):
        rhi.beginOffscreenFrame(None, QRhi.BeginFrameFlags())
      #  Flags given by their keyword are sorted as by position.
      with self.assertRaises(DispatchException):
        rhi.beginOffscreenFrame(flags=QRhi.EndFrameFlag.SkipPresent)
      self.assertFalse(rhi.isRecordingFrame())
      result, again = rhi.beginOffscreenFrame(flags=QRhi.BeginFrameFlags())
      self.assertIs(result, QRhi.FrameOpResult.FrameOpSuccess)
      self.assertIs(again, cb)
      rhi.endOffscreenFrame()
    finally:
      #  Python never removes a QRhi; C++ does, here by its destructor.
      Rituals.callFrom('QtGui', 'ritual_ZN4QRhiD1Ev', rhi._addressOf(rhi))


#  From tests/test_ledger_by_hand_qtgui_2.py, class TestLedgerByHandQtGui2:
  def test_rhi_begin_frame(self) -> None:
    """A frame on a swap chain of the Null backend, with and without
    flags."""
    from cutienator.occult import Rituals
    from cutienator.QtGui import QRhi
    rhi = QRhi.create(QRhi.Implementation.Null, None)
    self.assertIsNotNone(rhi)
    try:
      swapChain = rhi.newSwapChain()
      self.assertIsNotNone(swapChain)
      self.assertFalse(rhi.isRecordingFrame())
      self.assertIs(rhi.beginFrame(swapChain),
                    QRhi.FrameOpResult.FrameOpSuccess)
      self.assertTrue(rhi.isRecordingFrame())
      self.assertIs(rhi.endFrame(swapChain),
                    QRhi.FrameOpResult.FrameOpSuccess)
      self.assertFalse(rhi.isRecordingFrame())
      self.assertIs(rhi.beginFrame(swapChain, QRhi.BeginFrameFlags()),
                    QRhi.FrameOpResult.FrameOpSuccess)
      self.assertTrue(rhi.isRecordingFrame())
      rhi.endFrame(swapChain)
      with self.assertRaises(DispatchException):
        rhi.beginFrame(swapChain, QRhi.EndFrameFlag.SkipPresent)
      with self.assertRaises(DispatchException):
        rhi.beginFrame(rhi)
      #  Flags given by their keyword are sorted as by position.
      with self.assertRaises(DispatchException):
        rhi.beginFrame(swapChain, flags=QRhi.EndFrameFlag.SkipPresent)
      self.assertFalse(rhi.isRecordingFrame())
      self.assertIs(rhi.beginFrame(swapChain, flags=QRhi.BeginFrameFlags()),
                    QRhi.FrameOpResult.FrameOpSuccess)
      rhi.endFrame(swapChain)
      self.assertFalse(rhi.isRecordingFrame())
    finally:
      Rituals.callFrom('QtGui', 'ritual_ZN4QRhiD1Ev', rhi._addressOf(rhi))


#  From tests/test_qt_calls_python_words.py, class TestQtCallsPythonWords:
  def _needGui(self) -> None:
    """Skips a test of a window where the application of the suite is
    no QGuiApplication: an earlier module made a QCoreApplication."""
    from cutienator.QtGui import QGuiApplication
    if not isinstance(self.app, QGuiApplication):
      self.skipTest('the application of this run is no QGuiApplication')


#  From tests/test_qt_calls_python_words.py, class TestQtCallsPythonWords:
  def test_window_native_event(self) -> None:
    """Qt's own QWindowSystemInterface.handleNativeEvent hands the event
    to the nativeEvent a window of a program wrote, and gives on what it
    gave back."""
    self._needGui()
    from cutienator.QtCore import QByteArray
    from cutienator.QtGui import QWindow, QWindowSystemInterface

    class Native(QWindow):
      """A window that reads the native events Qt hands it."""

      def __init__(self) -> None:
        super().__init__()
        self.seen = []  # type: List[Tuple[Any, ...]]

      def nativeEvent(self, eventType: Any,
                      message: Optional[int]) -> Tuple[bool, int]:
        """Reads the first byte of the event at its address; stops one
        whose first byte is 7, and gives Qt the result 4660 and that
        byte."""
        self.seen.append((bytes(eventType), message))
        if message is None:
          return False, 0
        first = ctypes.c_uint8.from_address(message).value
        return first == 7, 4660 + first
    window = Native()
    kind = QByteArray(b'xcb_generic_event_t')
    event = (ctypes.c_uint8 * 4)(7, 1, 2, 3)
    address = ctypes.addressof(event)
    self.assertEqual(QWindowSystemInterface.handleNativeEvent(
        window, kind, address), (True, 4667))
    self.assertEqual(window.seen, [(b'xcb_generic_event_t', address)])
    other = (ctypes.c_uint8 * 4)(8, 0, 0, 0)
    stopped, _ = QWindowSystemInterface.handleNativeEvent(
        window, kind, ctypes.addressof(other))
    self.assertFalse(stopped)


#  From tests/test_qt_calls_python_words.py, class TestQtCallsPythonWords:
  def test_widget_native_event(self) -> None:
    """Qt hands the native event of the window of a widget on to the
    nativeEvent the widget of a program wrote."""
    self._needGui()
    from cutienator.QtCore import QByteArray
    from cutienator.QtGui import QWindowSystemInterface
    from cutienator.QtWidgets import QApplication, QWidget
    if not isinstance(self.app, QApplication):
      self.skipTest('the application of this run is no QApplication')

    class Native(QWidget):
      """A widget that reads the native events Qt hands it."""

      def __init__(self) -> None:
        super().__init__()
        self.seen = []  # type: List[Tuple[Any, ...]]

      def nativeEvent(self, eventType: Any,
                      message: Optional[int]) -> Tuple[bool, int]:
        """Reads the first byte of the event at its address; stops one
        whose first byte is 7, and gives Qt the result 4660 and that
        byte."""
        self.seen.append((bytes(eventType), message))
        if message is None:
          return False, 0
        first = ctypes.c_uint8.from_address(message).value
        return first == 7, 4660 + first
    widget = Native()
    widget.winId()
    window = widget.windowHandle()
    self.assertIsNotNone(window)
    kind = QByteArray(b'xcb_generic_event_t')
    event = (ctypes.c_uint8 * 2)(7, 9)
    address = ctypes.addressof(event)
    self.assertEqual(QWindowSystemInterface.handleNativeEvent(
        window, kind, address), (True, 4667))
    self.assertEqual(widget.seen, [(b'xcb_generic_event_t', address)])


#  From tests/test_qt_calls_python_words.py, class TestQtCallsPythonWords:
  def test_pixmap_bytes_beside_length(self) -> None:
    """'fromData' of a platform pixmap a program writes is handed the
    bytes Qt hands, a copy of as many as the length beside them says,
    the length itself, and the format, text as C has it, as 'str', in
    the shape of the cute fromData(buffer, len, format, flags). Qt calls
    it on a pixmap of its own platform alone, so the test calls it
    through the ritual of the cute function, whose C++ call goes to the
    Cute++ class, as Qt's would."""
    self._needGui()
    from cutienator.occult import Rituals
    from cutienator.QtGui import QImage, QPlatformPixmap
    ritual = ('ritual_ZN15QPlatformPixmap8fromDataEPKhjPKc6QFlagsIN2Qt19'
              'ImageConversionFlagEE')

    class Pix(QPlatformPixmap):
      """A platform pixmap that notes the data Qt hands it."""

      def __init__(self) -> None:
        super().__init__(QPlatformPixmap.PixelType.PixmapType, 77)
        self.calls = []  # type: List[Tuple[Any, ...]]

      def metric(self, metric: Any) -> int:
        """No metric."""
        return 0

      def hasAlphaChannel(self) -> bool:
        """No alpha channel."""
        return False

      def toImage(self) -> Any:
        """An empty image."""
        return QImage()

      def paintEngine(self) -> Any:
        """No engine."""
        return None

      def devicePixelRatio(self) -> float:
        """One pixel to a pixel."""
        return 1.0

      def setDevicePixelRatio(self, scaleFactor: float) -> None:
        """Keeps nothing."""

      def resize(self, width: int, height: int) -> None:
        """Keeps nothing."""

      def fromImage(self, image: Any, flags: Any) -> None:
        """Keeps nothing."""

      def fill(self, color: Any) -> None:
        """Keeps nothing."""

      def fromData(self, buffer: bytes, length: int,
                   format: Optional[str], flags: Any) -> bool:
        """Notes what Qt handed."""
        self.calls.append((buffer, length, format))
        return True

    pix = Pix()
    data = ctypes.create_string_buffer(b'\x89PNG\x00rest', 10)
    self.assertTrue(Rituals.callFrom(
        'QtGui', ritual, pix.uglySide.getAddress(),
        ctypes.addressof(data), 5, b'PNG', 0))
    self.assertEqual(pix.calls, [(b'\x89PNG\x00', 5, 'PNG')])
    self.assertTrue(Rituals.callFrom(
        'QtGui', ritual, pix.uglySide.getAddress(), None, 0, None, 0))
    self.assertEqual(pix.calls[-1], (b'', 0, None))


#  From tests/test_stubs_by_hand_g01_qt3dcore_more.py, class TestStubsByHandG01Qt3dcoreMore:
  def test_compute_hits(self) -> None:
    """Any iterable of entities; the hits are a list. What Qt refuses is
    refused before C++."""
    from cutienator.Qt3DRender import Qt3DRender
    utils = Qt3DRender.Render.PickingUtils
    mode = Qt3DRender.QPickingSettings.PickResultMode
    gatherer = self._orSkip(lambda: utils.EntityCollisionGathererFunctor())
    hits = self._orSkip(lambda: gatherer.computeHits([], mode.AllPicks))
    self.assertEqual(hits, [])
    self.assertEqual(gatherer.computeHits(iter(()), mode.NearestPick), [])
    triangles = utils.TriangleCollisionGathererFunctor()
    self.assertEqual(
        triangles.computeHits((), mode.NearestPriorityPick), [])
    with self.assertRaises(TypeException):
      gatherer.computeHits(5, mode.AllPicks)
    with self.assertRaises(TypeException):
      gatherer.computeHits([1], mode.AllPicks)
    with self.assertRaises(TypeException):
      gatherer.computeHits([], 1)


#  From tests/test_stubs_by_hand_g02_qtcanvaspainter_more.py, class TestStubsByHandG02QtCanvasPainterMore:
  def test_property_binding_data_d_ref(self) -> None:
    """d_ref gives the number of the binding data in place."""
    from cutienator.QtCore import QtPrivate
    data = QtPrivate.QPropertyBindingData()
    number = data.d_ref()
    self.assertIsInstance(number, ctypes.c_size_t)
    self.assertEqual(number.value, 0)
    self.assertEqual(data.d(), 0)
    #  A number with neither of Qt's two low bits set: no binding, no
    #  proxy; nothing of Qt reads it as an address before it is put back.
    number.value = 8
    self.assertEqual(data.d_ptr, 8)
    self.assertEqual(data.d(), 8)
    data.d_ptr = 0
    self.assertEqual(number.value, 0)
    self.assertFalse(data.hasBinding())


#  From tests/test_stubs_by_hand_g12_qtgui.py, class TestStubsByHandG12QtGui:
  def test_color_dialog_colors(self) -> None:
    """The colors of every color dialog in place: what is written
    through the array is what Qt reads, and the other way."""
    import ctypes
    from cutienator.QtGui import QColorDialogOptions
    custom = QColorDialogOptions.customColors()
    self.assertEqual(len(custom), QColorDialogOptions.customColorCount())
    self.assertEqual(len(custom), 16)
    self.assertIsInstance(custom[0], int)
    self.assertIs(custom._type_, ctypes.c_uint32)
    before = (custom[3], QColorDialogOptions.customColor(15))
    try:
      custom[3] = 0xff123456
      self.assertEqual(QColorDialogOptions.customColor(3), 0xff123456)
      QColorDialogOptions.setCustomColor(15, 0x80abcdef)
      self.assertEqual(custom[15], 0x80abcdef)
      again = QColorDialogOptions.customColors()
      self.assertEqual(ctypes.addressof(again), ctypes.addressof(custom))
    finally:
      custom[3] = before[0]
      QColorDialogOptions.setCustomColor(15, before[1])
    standard = QColorDialogOptions.standardColors()
    self.assertEqual(len(standard), 48)
    for index in range(48):
      self.assertEqual(
          standard[index], QColorDialogOptions.standardColor(index))
    with self.assertRaises(IndexError):
      standard[48]


#  From tests/test_stubs_by_hand_g12_qtgui.py, class TestStubsByHandG12QtGui:
  def test_rhi_cleanup_callbacks(self) -> None:
    """Functions Qt calls with the QRhi as it is removed, with and
    without a key, held exactly as long as Qt keeps them."""
    from cutienator.occult import Rituals
    from cutienator.QtGui import QRhi
    from cutienator.QtGui import _q_rhi as module
    rhi = QRhi.create(QRhi.Implementation.Null, None)
    self.assertIsNotNone(rhi)
    calls = []
    self._orSkip(lambda: rhi.addCleanupCallback(
        lambda given: calls.append(('plain', given))))
    held = self._held(module, '__rhi_cleanup_callbacks__')
    key = bytearray(1)
    rhi.addCleanupCallback(key, lambda given: calls.append(('old', given)))
    self.assertEqual(len(held), 2)
    rhi.addCleanupCallback(key, lambda given: calls.append(('new', given)))
    self.assertEqual(len(held), 2)
    rhi.addCleanupCallback(77, lambda given: calls.append(('gone', given)))
    self.assertEqual(len(held), 3)
    rhi.removeCleanupCallback(77)
    self.assertEqual(len(held), 2)
    rhi.addCleanupCallback(None, lambda given: calls.append(('none', 0)))
    self.assertEqual(len(held), 3)
    self.assertEqual(calls, [])
    with self.assertRaises(TypeError):
      rhi.addCleanupCallback(memoryview(b'ab'), lambda given: None)
    with self.assertRaises(TypeError):
      rhi.addCleanupCallback(lambda: None)
    with self.assertRaises(TypeException):
      rhi.addCleanupCallback(5)
    self.assertEqual(len(held), 3)
    #  Python never removes a QRhi; C++ does, here by its destructor.
    Rituals.callFrom('QtGui', 'ritual_ZN4QRhiD1Ev', rhi._addressOf(rhi))
    names = sorted(name for name, _ in calls)
    self.assertEqual(names, ['new', 'none', 'plain'])
    for name, given in calls:
      if name != 'none':
        self.assertIs(given, rhi)
    self.assertEqual(len(held), 0)


#  From tests/test_stubs_by_hand_g12_qtgui.py, class TestStubsByHandG12QtGui:
  def test_cleanup_key_too_large(self) -> None:
    """A key of a whole number no address of C++ can be is refused,
    where 'ctypes' would cut it to another key."""
    from cutienator.QtGui import QRhi
    from cutienator.QtGui import _q_rhi as module
    rhi = QRhi.create(QRhi.Implementation.Null, None)
    self.assertIsNotNone(rhi)
    self._orSkip(lambda: rhi.addCleanupCallback(0, lambda given: None))
    rhi.removeCleanupCallback(0)
    held = self._held(module, '__rhi_cleanup_callbacks__')
    count = len(held)
    for key in (-1, 2 ** 64, 2 ** 65 + 5):
      with self.assertRaises(OverflowError):
        rhi.addCleanupCallback(key, lambda given: None)
    self.assertEqual(len(held), count)
    rhi.addCleanupCallback(2 ** 64 - 1, lambda given: None)
    rhi.removeCleanupCallback(2 ** 64 - 1)
    self.assertEqual(len(held), count)


#  From tests/test_stubs_by_hand_g13_qtgui.py, class TestStubsByHandG13QtGui:
  def test_scissor(self) -> None:
    """The four numbers of a scissor, as a list of Python's own."""
    from cutienator.QtGui import QRhiScissor
    scissor = QRhiScissor(1, 2, 3, 4)
    found = scissor.scissor()
    self.assertIsInstance(found, list)
    self.assertEqual(found, [1, 2, 3, 4])
    found[0] = 99
    self.assertEqual(scissor.scissor(), [1, 2, 3, 4])
    self.assertEqual(QRhiScissor().scissor(), [0, 0, 0, 0])
    edge = QRhiScissor(-2 ** 31, 2 ** 31 - 1, 0, -1)
    self.assertEqual(edge.scissor(), [-2 ** 31, 2 ** 31 - 1, 0, -1])
    scissor.setScissor(5, 6, 7, 8)
    x, y, w, h = scissor.scissor()
    self.assertEqual((x, y, w, h), (5, 6, 7, 8))


#  From tests/test_stubs_by_hand_g13_qtgui.py, class TestStubsByHandG13QtGui:
  def test_viewport(self) -> None:
    """The four numbers of a viewport, each as C's 'float' holds it."""
    from cutienator.QtGui import QRhiViewport
    viewport = QRhiViewport(0.5, 2.0, 3.0, 4.0)
    found = viewport.viewport()
    self.assertIsInstance(found, list)
    self.assertEqual(found, [0.5, 2.0, 3.0, 4.0])
    tenth = QRhiViewport(0.1, -1.0, 1e30, 0.0).viewport()
    self.assertEqual(tenth[0], ctypes.c_float(0.1).value)
    self.assertEqual(tenth[1:], [-1.0, ctypes.c_float(1e30).value, 0.0])
    self.assertEqual(QRhiViewport().viewport(), [0.0, 0.0, 0.0, 0.0])
    viewport.setViewport(1.0, 2.0, 3.0, 4.0)
    self.assertEqual(viewport.viewport(), [1.0, 2.0, 3.0, 4.0])


#  From tests/test_stubs_by_hand_g13_qtgui.py, class TestStubsByHandG13QtGui:
  def test_compute_shader_local_size(self) -> None:
    """The three numbers of the local size, all 0 for a description of
    no compute shader."""
    from cutienator.QtGui import QShaderDescription
    found = QShaderDescription().computeShaderLocalSize()
    self.assertIsInstance(found, list)
    self.assertEqual(found, [0, 0, 0])


#  From tests/test_stubs_by_hand_g13_qtgui.py, class TestStubsByHandG13QtGui:
  def test_surface_role(self) -> None:
    """A cute function of its own, on a ritual of the sigil files: a
    window of Wayland is not to be had where the tests run."""
    from cutienator.occult import Rituals
    from cutienator.QtGui import QNativeInterface
    window = QNativeInterface.Private.QWaylandWindow
    self.assertNotIsInstance(window.__dict__['_surfaceRole'], staticmethod)
    self.assertIn('ritual_cute_surface_role_held',
                  Rituals.getSigils('QtGui'))


#  From tests/test_stubs_by_hand_g25_qtquick.py, class TestStubsByHandG25QtQuick:
  def test_render_target_from_vulkan_image(self) -> None:
    """The first form, with the sample count left out and given."""
    from cutienator.QtCore import QSize
    from cutienator.QtQuick import (QQuickRenderTarget,
                                    QQuickRenderTargetPrivate)
    Type = QQuickRenderTargetPrivate.Type
    target = self._orSkip(lambda: QQuickRenderTarget.fromVulkanImage(
        0x1234, VK_IMAGE_LAYOUT_COLOR_ATTACHMENT_OPTIMAL, QSize(64, 32)))
    self.assertFalse(target.isNull())
    self.assertEqual(target.d.type, Type.NativeTexture)
    self.assertEqual(target.d.pixelSize, QSize(64, 32))
    self.assertEqual(target.d.sampleCount, 1)
    four = QQuickRenderTarget.fromVulkanImage(
        0x1234, VK_IMAGE_LAYOUT_COLOR_ATTACHMENT_OPTIMAL, QSize(64, 32), 4)
    self.assertEqual(four.d.sampleCount, 4)
    #  Qt compares the handle and the layout: the numbers crossed.
    same = QQuickRenderTarget.fromVulkanImage(
        0x1234, VK_IMAGE_LAYOUT_COLOR_ATTACHMENT_OPTIMAL, QSize(64, 32))
    self.assertTrue(target == same)
    other = QQuickRenderTarget.fromVulkanImage(
        0x1235, VK_IMAGE_LAYOUT_COLOR_ATTACHMENT_OPTIMAL, QSize(64, 32))
    self.assertTrue(target != other)
    otherLayout = QQuickRenderTarget.fromVulkanImage(
        0x1234, VK_IMAGE_LAYOUT_SHADER_READ_ONLY_OPTIMAL, QSize(64, 32))
    self.assertTrue(target != otherLayout)
    #  The largest handle, and the one Qt reads as no image.
    top = QQuickRenderTarget.fromVulkanImage(
        2 ** 64 - 1, VK_IMAGE_LAYOUT_COLOR_ATTACHMENT_OPTIMAL, QSize(8, 8))
    self.assertFalse(top.isNull())
    self.assertTrue(top != QQuickRenderTarget.fromVulkanImage(
        2 ** 63, VK_IMAGE_LAYOUT_COLOR_ATTACHMENT_OPTIMAL, QSize(8, 8)))
    none = QQuickRenderTarget.fromVulkanImage(
        0, VK_IMAGE_LAYOUT_COLOR_ATTACHMENT_OPTIMAL, QSize(8, 8))
    self.assertTrue(none.isNull())
    empty = QQuickRenderTarget.fromVulkanImage(
        0x1234, VK_IMAGE_LAYOUT_COLOR_ATTACHMENT_OPTIMAL, QSize(0, 8))
    self.assertTrue(empty.isNull())


#  From tests/test_stubs_by_hand_g25_qtquick.py, class TestStubsByHandG25QtQuick:
  def test_render_target_with_format(self) -> None:
    """The second form: the format is a number Qt reads."""
    from cutienator.QtCore import QSize
    from cutienator.QtQuick import QQuickRenderTarget
    unorm = self._orSkip(lambda: QQuickRenderTarget.fromVulkanImage(
        0x99, VK_IMAGE_LAYOUT_COLOR_ATTACHMENT_OPTIMAL,
        VK_FORMAT_R8G8B8A8_UNORM, QSize(16, 16)))
    self.assertFalse(unorm.isNull())
    srgb = QQuickRenderTarget.fromVulkanImage(
        0x99, VK_IMAGE_LAYOUT_COLOR_ATTACHMENT_OPTIMAL,
        VK_FORMAT_R8G8B8A8_SRGB, QSize(16, 16), 2)
    self.assertEqual(srgb.d.sampleCount, 2)
    #  sRGB is a flag of Qt's format: the two differ.
    self.assertTrue(unorm != srgb)
    #  The first form takes its format to be R8G8B8A8_UNORM.
    plain = QQuickRenderTarget.fromVulkanImage(
        0x99, VK_IMAGE_LAYOUT_COLOR_ATTACHMENT_OPTIMAL, QSize(16, 16))
    self.assertTrue(plain == unorm)


#  From tests/test_stubs_by_hand_g25_qtquick.py, class TestStubsByHandG25QtQuick:
  def test_render_target_full_form(self) -> None:
    """The third form: the view format, the layers and the flags."""
    from cutienator.QtCore import QSize
    from cutienator.QtQuick import (QQuickRenderTarget,
                                    QQuickRenderTargetPrivate)
    Type = QQuickRenderTargetPrivate.Type
    Flag = QQuickRenderTarget.Flag
    one = self._orSkip(lambda: QQuickRenderTarget.fromVulkanImage(
        0x77, VK_IMAGE_LAYOUT_COLOR_ATTACHMENT_OPTIMAL,
        VK_FORMAT_R8G8B8A8_SRGB, VK_FORMAT_R8G8B8A8_UNORM, QSize(32, 32),
        4, 1, Flag.MultisampleResolve))
    self.assertEqual(one.d.type, Type.NativeTexture)
    self.assertTrue(one.d.multisampleResolve)
    self.assertEqual(one.d.sampleCount, 4)
    two = QQuickRenderTarget.fromVulkanImage(
        0x77, VK_IMAGE_LAYOUT_COLOR_ATTACHMENT_OPTIMAL,
        VK_FORMAT_R8G8B8A8_UNORM, VK_FORMAT_R8G8B8A8_UNORM, QSize(32, 32),
        1, 2, QQuickRenderTarget.Flags())
    self.assertEqual(two.d.type, Type.NativeTextureArray)
    self.assertFalse(two.d.multisampleResolve)


#  From tests/test_stubs_by_hand_g25_qtquick.py, class TestStubsByHandG25QtQuick:
  def test_vulkan_texture_of_a_texture(self) -> None:
    """The native interface of a texture with no image gives Qt's
    VK_NULL_HANDLE and VK_IMAGE_LAYOUT_UNDEFINED, as numbers."""
    from cutienator.QtQuick import QNativeInterface, QSGPlainTexture
    texture = QSGPlainTexture()
    vulkan = self._orSkip(lambda: texture.nativeInterface(
        QNativeInterface.QSGVulkanTexture))
    self.assertIsNotNone(vulkan)
    image = self._orSkip(vulkan.nativeImage)
    self.assertIsInstance(image, int)
    self.assertEqual(image, 0)
    self.assertEqual(vulkan.nativeImageLayout(), VK_IMAGE_LAYOUT_UNDEFINED)
