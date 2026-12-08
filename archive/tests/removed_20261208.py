#  Test methods taken out on 2026-12-08, with the public-only
#  course: each tests what is out of Qt's public API.


#  From tests/test_stubs_by_hand_g03_qtcore.py, class TestStubsByHandG03QtCore:
  def test_fast_try_lock_for_read(self) -> None:
    """Readers join a lock held for reading; the state comes back."""
    from cutienator.QtCore import QBasicReadWriteLock
    lock = QBasicReadWriteLock()
    self.assertEqual(lock.fastTryLockForRead(None), (True, None))
    #  Seen as free, but held by one reader: Qt writes the state it found.
    self.assertEqual(lock.fastTryLockForRead(None), (False, 1))
    self.assertEqual(lock.fastTryLockForRead(1), (True, 1))
    self.assertEqual(lock.fastTryLockForWrite(None), (False, 0x11))
    lock.unlock()
    lock.unlock()
    self.assertEqual(lock.fastTryLockForRead(0), (True, None))
    lock.unlock()


#  From tests/test_stubs_by_hand_g03_qtcore.py, class TestStubsByHandG03QtCore:
  def test_fast_try_lock_for_write(self) -> None:
    """A writer takes only a free lock."""
    from cutienator.QtCore import QBasicReadWriteLock
    lock = QBasicReadWriteLock()
    self.assertEqual(lock.fastTryLockForWrite(None), (True, None))
    self.assertEqual(lock.fastTryLockForWrite(None), (False, 2))
    self.assertEqual(lock.fastTryLockForRead(2), (False, 2))
    #  A state not free: Qt does not try, and writes nothing.
    self.assertEqual(lock.fastTryLockForWrite(2), (False, 2))
    lock.unlock()
    self.assertEqual(lock.fastTryLockForWrite(None), (True, None))
    lock.unlock()


#  From tests/test_stubs_by_hand_g03_qtcore.py, class TestStubsByHandG03QtCore:
  def test_fast_try_lock_refusals(self) -> None:
    """A number no address can be never reaches C++."""
    from cutienator.QtCore import QBasicReadWriteLock
    lock = QBasicReadWriteLock()
    for number in (-1, 1 << (8 * ctypes.sizeof(ctypes.c_void_p))):
      with self.assertRaises(OverflowError):
        lock.fastTryLockForRead(number)
      with self.assertRaises(OverflowError):
        lock.fastTryLockForWrite(number)
    with self.assertRaises(TypeError):
      lock.fastTryLockForRead('free')
    #  A bool is no pointer, though worktoy takes it where an int goes.
    for flag in (True, False):
      with self.assertRaises(TypeError):
        lock.fastTryLockForRead(flag)
      with self.assertRaises(TypeError):
        lock.fastTryLockForWrite(flag)
    self.assertEqual(lock.fastTryLockForWrite(None), (True, None))
    lock.unlock()


#  From tests/test_stubs_by_hand_g12_qtgui.py, class TestStubsByHandG12QtGui:
  def test_texture_functions(self) -> None:
    """A function Qt calls at 'destroy' of a context, held exactly as
    long as Qt keeps it."""
    from cutienator.QtGui import QOpenGLContext
    from cutienator.QtGui import _q_open_g_l_context as module
    context = QOpenGLContext()
    calls = []
    self._orSkip(lambda: context.setTextureFunctions(
        None, lambda: calls.append('first')))
    held = self._held(module, '__texture_callbacks__')
    self.assertEqual(len(held), 1)
    context.setTextureFunctions(None, lambda: calls.append('second'))
    self.assertEqual(len(held), 1)
    self.assertEqual(calls, [])
    context.destroy()
    self.assertEqual(calls, ['second'])
    self.assertEqual(len(held), 0)
    context.destroy()
    self.assertEqual(calls, ['second'])
    context.setTextureFunctions(None, None)
    context.destroy()
    self.assertEqual(calls, ['second'])

    def failing() -> None:
      """Raises inside Qt's call."""
      raise KeyError('lost')

    context.setTextureFunctions(None, failing)
    with self.assertRaises(KeyError):
      context.destroy()
    self.assertEqual(len(held), 0)
    with self.assertRaises(TypeException):
      context.setTextureFunctions(None, 5)
    with self.assertRaises(TypeError):
      context.setTextureFunctions(None, lambda one: None)
    self.assertEqual(len(held), 0)


#  From tests/test_ledger_by_hand_qml_list_property.py, class TestLedgerByHandQmlListProperty:
  def test_theme_children(self) -> None:
    """QGraphsTheme.themeChildren: append alone, as Qt's."""
    from cutienator.QtCore import QObject
    from cutienator.QtGraphs import QGraphsTheme
    theme = QGraphsTheme()
    children = theme.themeChildren()
    self.assertIs(self._orSkip(children.object), theme)
    children.append(QObject())
    with self.assertRaises(TypeError):
      len(children)
    with self.assertRaises(TypeError):
      children.replace(0, QObject())


#  From tests/test_ledger_by_hand_qml_list_property.py, class TestLedgerByHandQmlListProperty:
  def test_base_gradients(self) -> None:
    """QGraphsTheme.baseGradientsQML: a list of QQuickGradient."""
    from cutienator.QtCore import QObject
    from cutienator.QtGraphs import QGraphsTheme
    from cutienator.QtQuick import QQuickGradient
    theme = QGraphsTheme()
    gradients = theme.baseGradientsQML()
    self.assertEqual(self._orSkip(lambda: len(gradients)), 0)
    gradient = QQuickGradient()
    gradients.append(gradient)
    self.assertEqual(len(gradients), 1)
    self.assertIs(gradients[0], gradient)
    with self.assertRaises(TypeException):
      gradients.append(QObject())
    #  Qt's 'addGradient' reads a null pointer: refused before C++.
    with self.assertRaises(TypeException):
      gradients.append(None)
    with self.assertRaises(TypeException):
      gradients.replace(0, None)
    self.assertEqual(list(gradients), [gradient])
    gradients.replace(0, gradient)
    self.assertEqual(list(gradients), [gradient])
    gradients.clear()
    self.assertEqual(list(gradients), [])


#  From tests/test_ledger_by_hand_qml_list_property.py, class TestLedgerByHandQmlListProperty:
  def test_base_colors(self) -> None:
    """QGraphsTheme.baseColorsQML: a list of QQuickGraphsColor, the
    colors a new theme has, which takes no other object."""
    from cutienator.QtCore import QObject
    from cutienator.QtGraphs import QGraphsTheme, QQuickGraphsColor
    theme = QGraphsTheme()
    colors = theme.baseColorsQML()
    size = self._orSkip(lambda: len(colors))
    self.assertGreater(size, 1)
    self.assertIs(colors.object(), theme)
    held = list(colors)
    self.assertEqual(len(held), size)
    for color in held:
      self.assertIsInstance(color, QQuickGraphsColor)
    self.assertIs(colors[0], held[0])
    self.assertIs(colors[-1], held[-1])
    with self.assertRaises(TypeException):
      colors.append(QObject())
    with self.assertRaises(IndexError):
      colors.at(size)
    #  Qt's 'replace' and 'removeLast' of this list delete the stand-ins
    #  and append them again, and a stand-in given to a list is deleted
    #  under it: each would crash, so each is refused before C++.
    self.assertTrue(theme.d_func().m_dummyColors)
    with self.assertRaises(TypeError):
      colors.removeLast()
    with self.assertRaises(TypeError):
      colors.replace(0, held[1])
    with self.assertRaises(TypeError):
      colors[0] = None
    with self.assertRaises(ValueError):
      colors.append(held[0])
    other = QGraphsTheme().baseColorsQML()
    with self.assertRaises(ValueError):
      other.append(held[0])
    self.assertEqual(list(colors), held)
    self.assertFalse(held[0].uglySide.isGone())
    #  The colors of a new theme are Qt's stand-ins, which Qt's 'clear'
    #  removes, making new ones: the cute objects of the old then stand
    #  for nothing.
    colors.clear()
    self.assertTrue(held[0].uglySide.isGone())
    for color in colors:
      self.assertIsInstance(color, QQuickGraphsColor)
      self.assertNotIn(color, held)


#  From tests/test_ledger_by_hand_qtdesigner.py, class TestLedgerByHandQtDesigner:
  def test_property_map(self) -> None:
    """The properties by their attribute names, the last of a name
    winning, in a new map Python owns."""
    from cutienator.QtCore import QHash, QList
    from cutienator.QtDesigner import DomProperty, QAbstractFormBuilder
    first = _createProperty('text', number=1)
    other = _createProperty('toolBarArea', number=2)
    last = _createProperty('text', number=3)
    found = self._orSkip(
        lambda: QAbstractFormBuilder.propertyMap([first, other, last]))
    self.assertIsInstance(found, QHash[str, DomProperty])
    self.assertEqual(self._orSkip(lambda: len(found)), 2)
    self.assertEqual(sorted(found), ['text', 'toolBarArea'])
    self.assertIs(found['text'], last)
    self.assertIs(found['toolBarArea'], other)
    self.assertEqual(found['text'].elementNumber(), 3)
    self.assertNotIn('absent', found)
    asList = QList[DomProperty]((first, other))
    found = QAbstractFormBuilder.propertyMap(asList)
    self.assertIs(found['text'], first)
    self.assertEqual(len(QAbstractFormBuilder.propertyMap([])), 0)


#  From tests/test_ledger_by_hand_qtdesigner.py, class TestLedgerByHandQtDesigner:
  def test_property_map_refuses(self) -> None:
    """What is no list of DomProperty is refused before C++."""
    from cutienator.QtDesigner import QAbstractFormBuilder
    for wrong in [5, 'text', None, [5], [None], True,
                  [_createProperty('a'), 'b']]:
      with self.assertRaises(TypeError):
        QAbstractFormBuilder.propertyMap(wrong)


#  From tests/test_ledger_by_hand_qtdesigner.py, class TestLedgerByHandQtDesigner:
  def test_toolbar_area(self) -> None:
    """The area of the property 'toolBarArea', by number or by the name
    of a member, and the top area where there is none."""
    from cutienator.QtCore import Qt
    from cutienator.QtDesigner import QAbstractFormBuilder
    read = QAbstractFormBuilder.toolbarAreaFromDOMAttributes
    right = _createProperty('toolBarArea', number=2)
    bottom = _createProperty('toolBarArea', enum='BottomToolBarArea')
    found = self._orSkip(lambda: read({'toolBarArea': right}))
    self.assertIs(found, Qt.ToolBarArea.RightToolBarArea)
    self.assertIs(read({'toolBarArea': bottom}),
                  Qt.ToolBarArea.BottomToolBarArea)
    self.assertIs(read(QAbstractFormBuilder.propertyMap([right])),
                  Qt.ToolBarArea.RightToolBarArea)
    self.assertIs(read({}), Qt.ToolBarArea.TopToolBarArea)
    self.assertIs(read({'toolBarBreak': right}),
                  Qt.ToolBarArea.TopToolBarArea)
    #  A property of another kind is the top area, as in Qt.
    text = _createProperty('toolBarArea')
    text.setElementString(None)
    self.assertIs(read({'toolBarArea': text}),
                  Qt.ToolBarArea.TopToolBarArea)


#  From tests/test_ledger_by_hand_qtdesigner.py, class TestLedgerByHandQtDesigner:
  def test_toolbar_area_refuses(self) -> None:
    """What is no map of properties is refused before C++."""
    from cutienator.QtDesigner import QAbstractFormBuilder
    read = QAbstractFormBuilder.toolbarAreaFromDOMAttributes
    self._orSkip(lambda: read({}))
    for wrong in [5, 'toolBarArea', None, [1, 2], {'toolBarArea': 5},
                  {1: _createProperty('toolBarArea', number=2)}]:
      with self.assertRaises(TypeException):
        read(wrong)


#  From tests/test_function_templates_any_value.py, class TestFunctionTemplatesAnyValue:
  def test_script_values(self) -> None:
    """A JavaScript value of each type Python has as its own, of a
    sized number, of a value and an object of Qt, and of a QVariant."""
    from cutienator.cute import qint64, quint8, quint64
    from cutienator.QtCore import QTimer, QUrl, QVariant
    from cutienator.QtQml import QJSEngine
    engine = QJSEngine()
    whole = engine.toScriptValue(5)
    self.assertTrue(whole.isNumber())
    self.assertEqual(whole.toInt(), 5)
    self.assertEqual(engine.toScriptValue(-2 ** 31).toInt(), -2 ** 31)
    self.assertEqual(engine.toScriptValue(2 ** 40).toNumber(), 2.0 ** 40)
    self.assertEqual(engine.toScriptValue(1.5).toNumber(), 1.5)
    self.assertTrue(engine.toScriptValue(True).isBool())
    self.assertFalse(engine.toScriptValue(False).toBool())
    text = engine.toScriptValue('hej')
    self.assertTrue(text.isString())
    self.assertEqual(text.toString(), 'hej')
    self.assertEqual(engine.toScriptValue('').toString(), '')
    self.assertEqual(engine.toScriptValue(quint8(200)).toInt(), 200)
    self.assertEqual(
        engine.toScriptValue(qint64(2 ** 40)).toNumber(), 2.0 ** 40)
    most = engine.toScriptValue(quint64(2 ** 64 - 1))
    self.assertEqual(most.toNumber(), 2.0 ** 64)
    with self.assertRaises(OverflowError):
      engine.toScriptValue(2 ** 63)
    with self.assertRaises(OverflowError):
      engine.toScriptValue([1, {'a': (2 ** 70,)}])
    several = engine.toScriptValue([1, 'a', 2.5])
    self.assertEqual(several.property('length').toInt(), 3)
    self.assertEqual(engine.toScriptValue({'a': 7}).property('a').toInt(), 7)
    url = engine.toScriptValue(QUrl('http://a.b/c'))
    self.assertEqual(url.toString(), 'http://a.b/c')
    self.assertEqual(engine.toScriptValue(QVariant(3.5)).toNumber(), 3.5)
    self.assertTrue(engine.toScriptValue(QVariant()).isUndefined())
    timer = QTimer()
    timer.setObjectName('tick')
    wrapped = engine.toScriptValue(timer)
    self.assertTrue(wrapped.isQObject())
    self.assertIs(wrapped.toQObject(), timer)
    self.assertEqual(wrapped.property('objectName').toString(), 'tick')
    again = engine.toScriptValue(engine.evaluate('40 + 2'))
    self.assertEqual(again.toInt(), 42)
    boxed = QVariant('kept')
    self.assertEqual(engine.toScriptValue(boxed).toString(), 'kept')
    self.assertTrue(boxed.uglySide.isOwned())
    self.assertEqual(boxed.value(), 'kept')
    with self.assertRaises(TypeError):
      engine.toScriptValue(None)
    with self.assertRaises(TypeError):
      engine.toScriptValue(object())


#  From tests/test_function_templates_any_value.py, class TestFunctionTemplatesAnyValue:
  def test_managed_values(self) -> None:
    """A value the engine manages, by Qt's 'createManaged'."""
    from cutienator.QtCore import QTimer, QUrl, QVariant
    from cutienator.QtQml import QJSEngine, QJSManagedValue
    engine = QJSEngine()
    whole = engine.toManagedValue(5)
    self.assertIsInstance(whole, QJSManagedValue)
    self.assertTrue(whole.isInteger())
    self.assertEqual(whole.toInteger(), 5)
    self.assertEqual(engine.toManagedValue(2.5).toNumber(), 2.5)
    self.assertTrue(engine.toManagedValue(True).isBoolean())
    text = engine.toManagedValue('x')
    self.assertTrue(text.isString())
    self.assertEqual(text.toString(), 'x')
    self.assertEqual(engine.toManagedValue(QVariant('v')).toString(), 'v')
    self.assertTrue(engine.toManagedValue(QUrl('http://a.b/c')).isUrl())
    timer = QTimer()
    self.assertIs(engine.toManagedValue(timer).toQObject(), timer)
    with self.assertRaises(TypeError):
      engine.toManagedValue(None)


#  From tests/test_function_templates_any_value.py, class TestFunctionTemplatesAnyValue:
  def test_primitive_values(self) -> None:
    """The four types a QJSPrimitiveValue is made of itself, and
    another one by Qt's 'createPrimitive'."""
    from cutienator.cute import quint32
    from cutienator.QtCore import QUrl, QVariant
    from cutienator.QtQml import QJSEngine, QJSPrimitiveValue
    engine = QJSEngine()
    kinds = QJSPrimitiveValue.Type
    whole = engine.toPrimitiveValue(5)
    self.assertEqual(whole.type(), kinds.Integer)
    self.assertEqual(whole.toInteger(), 5)
    truth = engine.toPrimitiveValue(True)
    self.assertEqual(truth.type(), kinds.Boolean)
    self.assertTrue(truth.toBoolean())
    real = engine.toPrimitiveValue(2.0)
    self.assertEqual(real.type(), kinds.Double)
    self.assertEqual(engine.toPrimitiveValue(2.5).toDouble(), 2.5)
    text = engine.toPrimitiveValue('s')
    self.assertEqual(text.type(), kinds.String)
    self.assertEqual(text.toString(), 's')
    large = engine.toPrimitiveValue(2 ** 40)
    self.assertEqual(large.type(), kinds.Double)
    self.assertEqual(large.toDouble(), 2.0 ** 40)
    self.assertEqual(engine.toPrimitiveValue(quint32(7)).toInteger(), 7)
    boxed = engine.toPrimitiveValue(QVariant(9))
    self.assertEqual(boxed.type(), kinds.Integer)
    self.assertEqual(boxed.toInteger(), 9)
    url = engine.toPrimitiveValue(QUrl('http://a.b/c'))
    self.assertEqual(url.type(), kinds.String)
    with self.assertRaises(TypeError):
      engine.toPrimitiveValue(None)


#  From tests/test_function_templates_any_value.py, class TestFunctionTemplatesAnyValue:
  def test_coerced_through_javascript(self) -> None:
    """To and from the three JavaScript values and QVariant, and a
    value that is of the class already."""
    from cutienator.QtCore import QDate, QStringList, QTimer, QVariant
    from cutienator.QtQml import (QJSEngine, QJSManagedValue,
                                  QJSPrimitiveValue, QJSValue)
    engine = QJSEngine()
    self.assertEqual(engine.coerceValue('a', str), 'a')
    day = QDate(2024, 5, 6)
    copied = engine.coerceValue(day, QDate)
    self.assertIsNot(copied, day)
    self.assertEqual(copied.toString(), day.toString())
    self.assertEqual(engine.coerceValue([1, 2], list), [1, 2])
    self.assertEqual(engine.coerceValue((1, 2), list), [1, 2])
    self.assertEqual(engine.coerceValue(bytearray(b'ab'), bytes), b'ab')
    names = QStringList(['a', 'b'])
    twins = engine.coerceValue(names, QStringList)
    self.assertIsNot(twins, names)
    self.assertEqual(list(twins), ['a', 'b'])
    self.assertEqual(engine.coerceValue(5, QJSValue).toInt(), 5)
    joined = engine.evaluate('"a" + "b"')
    self.assertEqual(engine.coerceValue(joined, str), 'ab')
    managed = engine.coerceValue('m', QJSManagedValue)
    self.assertEqual(managed.toString(), 'm')
    self.assertEqual(engine.coerceValue(engine.toManagedValue(11), int), 11)
    primitive = engine.coerceValue(1.5, QJSPrimitiveValue)
    self.assertEqual(primitive.toDouble(), 1.5)
    self.assertEqual(engine.coerceValue(QJSPrimitiveValue(2.9), int), 2)
    self.assertEqual(engine.coerceValue(QVariant(3.7), int), 3)
    boxed = engine.coerceValue(5, QVariant)
    self.assertEqual(boxed.typeName(), 'int')
    self.assertEqual(boxed.value(), 5)
    with self.assertRaises(OverflowError):
      engine.coerceValue(2 ** 70, QVariant)
    with self.assertRaises(OverflowError):
      engine.coerceValue([2 ** 70], QVariant)
    again = QVariant('x')
    self.assertEqual(engine.coerceValue(again, QJSValue).toString(), 'x')
    self.assertEqual(engine.fromVariant(again, QJSValue).toString(), 'x')
    self.assertTrue(again.uglySide.isOwned())
    timer = QTimer()
    timer.setObjectName('tick')
    self.assertTrue(engine.coerceValue(timer, str).startswith('QTimer('))


#  From tests/test_function_templates_any_value.py, class TestFunctionTemplatesAnyValue:
  def test_coerced_dates(self) -> None:
    """A QDateTime, a QDate and a QTime to one another, to text and
    to a number, as JavaScript has dates."""
    from cutienator.QtCore import QDate, QDateTime, QTime
    from cutienator.QtQml import QJSEngine
    engine = QJSEngine()
    day, time = QDate(2024, 5, 6), QTime(1, 2, 3)
    stamp = QDateTime(day, time)
    self.assertEqual(
        engine.coerceValue(stamp, QDate).toString(), day.toString())
    self.assertEqual(
        engine.coerceValue(stamp, QTime).toString(), time.toString())
    self.assertIn('01:02:03 2024', engine.coerceValue(stamp, str))
    self.assertEqual(
        engine.coerceValue(stamp, float), float(stamp.toMSecsSinceEpoch()))
    start = engine.coerceValue(day, QDateTime)
    self.assertEqual(start.toString(), 'Mon May 6 00:00:00 2024 GMT')
    self.assertEqual(engine.coerceValue(day, float), 1714953600000.0)
    self.assertEqual(
        engine.coerceValue(day, QTime).toString(),
        start.toLocalTime().time().toString())
    self.assertIn('2024', engine.coerceValue(day, str))
    self.assertEqual(
        engine.coerceValue(time, QDate).toString(),
        QDate(1971, 4, 1).toString())
    self.assertFalse(engine.coerceValue(QTime(), QDate).isValid())
    self.assertEqual(
        engine.coerceValue(time, QDateTime).toString(),
        'Thu Apr 1 01:02:03 1971')
    self.assertIn('01:02:03 1971', engine.coerceValue(time, str))
    self.assertIsInstance(engine.coerceValue(time, float), float)


#  From tests/test_function_templates_any_value.py, class TestFunctionTemplatesAnyValue:
  def test_coerced_numbers_and_text(self) -> None:
    """A number of one type to the other as JavaScript makes it, the
    rest by Qt's converters, and what nothing converts refused."""
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtCore import QObject, QPoint, QTimer, QUrl
    from cutienator.QtQml import QJSEngine
    engine = QJSEngine()
    real = engine.coerceValue(3, float)
    self.assertIsInstance(real, float)
    self.assertEqual(real, 3.0)
    self.assertEqual(engine.coerceValue(3.9, int), 3)
    self.assertEqual(engine.coerceValue(-3.9, int), -3)
    self.assertEqual(engine.coerceValue(2.0 ** 32 + 5, int), 5)
    self.assertEqual(engine.coerceValue(7, str), '7')
    self.assertEqual(engine.coerceValue('12', int), 12)
    self.assertEqual(engine.coerceValue('1.5', float), 1.5)
    one = engine.coerceValue(True, int)
    self.assertIs(type(one), int)
    self.assertEqual(one, 1)
    self.assertIs(engine.coerceValue(0, bool), False)
    self.assertIs(engine.coerceValue(5, bool), True)
    url = engine.coerceValue('http://a.b/c', QUrl)
    self.assertEqual(url.toString(), 'http://a.b/c')
    self.assertEqual(engine.coerceValue(url, str), 'http://a.b/c')
    timer = QTimer()
    self.assertIs(engine.coerceValue(timer, QObject), timer)
    self.assertIs(engine.coerceValue(timer, QTimer), timer)
    with self.assertRaises(TypeError):
      engine.coerceValue('nope', QPoint)
    with self.assertRaises(TypeError):
      engine.coerceValue(5, object)
    with self.assertRaises(TypeError):
      engine.coerceValue(None, int)
    with self.assertRaises(DispatchException):
      engine.coerceValue(5, 7)


#  From tests/test_function_templates_any_value.py, class TestFunctionTemplatesAnyValue:
  def test_moved_results(self) -> None:
    """A result of each type in a store, refused where one is there
    already, read back and cleared by the class of the value."""
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtCore import QtPrivate, QUrl, QVariant
    store = QtPrivate.ResultStoreBase()
    self.assertEqual(store.moveResult(0, 41), 0)
    self.assertEqual(store.moveResult(0, 42), -1)
    self.assertEqual(store.moveResult(-1, 43), 1)
    self.assertEqual(store.count(), 2)
    self.assertTrue(store.containsValidResultItem(0))
    with self.assertRaises(TypeError):
      store.moveResult(0, None)
    with self.assertRaises(OverflowError):
      store.moveResult(0, 2 ** 63)
    with self.assertRaises(DispatchException):
      store.moveResult('a', 5)
    first = self._orSkip(lambda: store.resultAt(0).value(int))
    self.assertEqual(first, 41)
    self.assertEqual(store.resultAt(1).value(int), 43)
    store.clear(int)
    self.assertEqual(store.count(), 0)
    self.assertTrue(store.uglySide.isOwned())
    for value, cls in ((-2 ** 31, int), (2 ** 31 - 1, int), (2.5, float),
                       (True, bool), ('text', str), ('', str),
                       (b'ab', bytes), (['a', 'b'], list),
                       ([1, 'a', 2.5], list), ({'a': 1}, dict)):
      self.assertEqual(store.moveResult(0, value), 0)
      self.assertEqual(store.resultAt(0).value(cls), value)
      store.clear(cls)
    url = QUrl('http://kept')
    store.moveResult(0, url)
    url.setHost('changed')
    self.assertEqual(store.resultAt(0).value(QUrl).toString(), 'http://kept')
    store.clear(QUrl)
    boxed = QVariant('kept')
    store.moveResult(0, boxed)
    self.assertEqual(store.resultAt(0).value(QVariant).value(), 'kept')
    self.assertEqual(boxed.value(), 'kept')
    store.clear(QVariant)
    self.assertEqual(store.count(), 0)


#  From tests/test_function_templates_any_value.py, class TestFunctionTemplatesAnyValue:
  def test_moved_objects_and_refusals(self) -> None:
    """A QObject in a store by its address, and what the store's readers
    have no name for refused before anything is added."""
    from cutienator.cute import quint8
    from cutienator.QtCore import QObject, QtPrivate, QTimer
    store = QtPrivate.ResultStoreBase()
    for wrong in (2 ** 31, -2 ** 31 - 1, [2 ** 70]):
      with self.assertRaises(OverflowError):
        store.moveResult(0, wrong)
    for wrong in ((1, 2), quint8(200), bytearray(b'a'), object()):
      with self.assertRaises(TypeError):
        store.moveResult(0, wrong)
    self.assertEqual(store.count(), 0)
    self.assertFalse(store.contains(0))
    timer = QTimer()
    self.assertEqual(store.moveResult(0, timer), 0)
    found = self._orSkip(lambda: store.resultAt(0).value(QTimer))
    self.assertIs(found, timer)
    self.assertIs(store.resultAt(0).value(QObject), timer)
    store.clear(QTimer)
    self.assertEqual(store.count(), 0)
    self.assertEqual(timer.interval(), 0)


#  From tests/test_function_templates_any_value.py, class TestFunctionTemplatesAnyValue:
  def test_values_qt_cannot_copy(self) -> None:
    """A QJSManagedValue, which Qt cannot copy: read where it is by the
    engine, and refused where a copy is what is kept."""
    from cutienator.QtCore import QDebug, QModelRoleData, QtPrivate, QUrl
    from cutienator.QtQml import QJSEngine
    engine = QJSEngine()
    managed = engine.toManagedValue(11)
    #  A conversion Qt refuses has it look at the type, which tells Qt
    #  its name.
    with self.assertRaises(TypeError):
      engine.coerceValue(5, QUrl)
    held = QModelRoleData(0)
    held.setData(7)
    with self.assertRaises(TypeError):
      self._orSkip(lambda: held.setData(managed))
    self.assertEqual(held.data().value(), 7)
    store = QtPrivate.ResultStoreBase()
    with self.assertRaises(TypeError):
      store.moveResult(0, managed)
    self.assertEqual(store.count(), 0)
    with self.assertRaises(TypeError):
      QDebug.toString(managed)
    self.assertEqual(engine.coerceValue(managed, int), 11)
    self.assertEqual(managed.toInteger(), 11)


#  From tests/test_function_templates_durations.py, class TestFunctionTemplatesDurations:
  def test_what_is_refused(self) -> None:
    """No duration, no point in time, or more than Qt counts."""
    from cutienator.QtCore import QMutex, QRecursiveMutex, QSemaphore
    mutex, recursive, semaphore = QMutex(), QRecursiveMutex(), QSemaphore()
    self._checkRefusals(mutex.try_lock_for, mutex.try_lock_until)
    self._checkRefusals(recursive.try_lock_for, recursive.try_lock_until)
    self._checkRefusals(
        semaphore.try_acquire_for, semaphore.try_acquire_until)
    #  Nothing was locked or acquired on the way.
    self.assertIs(mutex.try_lock(), True)
    mutex.unlock()
    self.assertEqual(recursive.count, 0)
    self.assertEqual(semaphore.available(), 0)
    #  The longest time Qt counts is taken: the lock is free.
    fits = timedelta(microseconds=(2 ** 63 - 1) // 1000)
    self.assertIs(recursive.try_lock_for(fits), True)
    recursive.unlock()


#  From tests/test_function_templates_internals.py, class TestFunctionTemplatesInternals:
  def test_internal_data(self) -> None:
    """The cute object stands for the weak pointer to it."""
    from cutienator.QtCore import QObject, QTimer, QtPrivate
    internalData = QtPrivate.EnableInternalData.internalData

    class Mine(QObject):
      """A class of a program."""

    timer = QTimer()
    mine = Mine()
    self.assertIs(self._orSkip(lambda: internalData(timer)), timer)
    self.assertIs(internalData(mine), mine)
    self.assertIsNone(internalData(None))


#  From tests/test_function_templates_internals.py, class TestFunctionTemplatesInternals:
  def test_internal_data_of_what_is_gone(self) -> None:
    """After Qt removed the object the pointer gives None; a value that
    no shared pointer holds is no weak pointer."""
    from cutienator.QtCore import QCoreApplication, QEvent, QObject, QUrl
    from cutienator.QtCore import QtPrivate
    internalData = QtPrivate.EnableInternalData.internalData
    parent = QObject()
    child = QObject(parent)
    parent.deleteLater()
    QCoreApplication.sendPostedEvents(
        None, QEvent.Type.DeferredDelete.value)
    QCoreApplication.processEvents()
    self.assertTrue(child.uglySide.isGone())
    self.assertIsNone(internalData(child))
    self.assertIsNone(internalData(parent))
    with self.assertRaises(TypeException):
      internalData(QUrl('http://example.org'))
    with self.assertRaises(DispatchException):
      internalData(5)


#  From tests/test_function_templates_internals.py, class TestFunctionTemplatesInternals:
  def test_layout_description(self) -> None:
    """The numbers Qt writes for bindings come back, four for each."""
    from cutienator.QtGui import QRhiShaderResourceBinding as Binding
    serialize = Binding.serializeLayoutDescription
    vertex = Binding.StageFlag.VertexStage
    fragment = Binding.StageFlag.FragmentStage
    first = Binding.uniformBuffer(3, vertex, None)
    second = Binding.sampledTexture(7, fragment, None, None)
    third = Binding.bufferLoad(1, vertex | fragment, None)
    written = self._orSkip(lambda: serialize([first, second, third]))
    uniform = Binding.Type.UniformBuffer.value
    sampled = Binding.Type.SampledTexture.value
    loaded = Binding.Type.BufferLoad.value
    self.assertEqual([*written], [
        3, vertex.value, uniform, 1,
        7, fragment.value, sampled, 1,
        1, vertex.value | fragment.value, loaded, 1])
    self.assertEqual(type(written).__name__, "QList['quint32']")
    self.assertEqual([*serialize(b for b in (third, first))][0::4], [1, 3])
    self.assertEqual([*serialize((second,))][0], 7)
    self.assertEqual([*serialize([])], [])
    many = [Binding.uniformBuffer(n, vertex, None) for n in range(40)]
    self.assertEqual([*serialize(many)][0::4], [*range(40)])


#  From tests/test_function_templates_internals.py, class TestFunctionTemplatesInternals:
  def test_layout_description_refused(self) -> None:
    """What is no iterable, or holds anything but a binding, is refused
    with TypeException before C++."""
    from cutienator.QtGui import QRhiShaderResourceBinding as Binding
    serialize = Binding.serializeLayoutDescription
    right = Binding.uniformBuffer(0, Binding.StageFlag.VertexStage, None)
    for wrong in (5, None, 2.5, right, [right, 7], [None], 'ab', [[right]]):
      with self.assertRaises(TypeException):
        serialize(wrong)
    with self.assertRaises(TypeError):
      serialize()

    def failing() -> Any:
      """An iterable of a program that raises by itself."""
      yield right
      raise TypeError('from inside the iterable')

    with self.assertRaises(TypeError) as caught:
      serialize(failing())
    self.assertNotIsInstance(caught.exception, TypeException)
    self.assertEqual(str(caught.exception), 'from inside the iterable')


#  From tests/test_function_templates_internals.py, class TestFunctionTemplatesInternals:
  def test_native_touch_points(self) -> None:
    """Each point of the list through Qt's own function, in order."""
    from cutienator.QtCore import QList, QPointF
    from cutienator.QtGui import QEventPoint, QGuiApplication, QWindow
    from cutienator.QtGui import QWindowSystemInterface
    from cutienator.QtGui import QWindowSystemInterfacePrivate as Private
    pressed = QEventPoint(
        3, QEventPoint.State.Pressed, QPointF(1, 2), QPointF(10, 20))
    updated = QEventPoint(
        4, QEventPoint.State.Updated, QPointF(5, 6), QPointF(50, 60))
    points = QList[QEventPoint]([pressed, updated])
    native = Private.toNativeTouchPoints(points, None)
    self.assertIsInstance(native, QList[QWindowSystemInterface.TouchPoint])
    self.assertEqual(
        [(point.id, point.area.x(), point.area.y()) for point in native],
        [(3, 10.0, 20.0), (4, 50.0, 60.0)])
    self.assertEqual(native[0].state, QEventPoint.State.Pressed)
    single = Private.toNativeTouchPoint(updated, None)
    self.assertEqual(native[1].id, single.id)
    self.assertEqual(native[1].area.x(), single.area.x())
    turned = Private.toNativeTouchPoints([updated, pressed], None)
    self.assertEqual([point.id for point in turned], [4, 3])
    self.assertEqual(len(Private.toNativeTouchPoints((pressed,), None)), 1)
    self.assertEqual(len(Private.toNativeTouchPoints([], None)), 0)
    if isinstance(self.app, QGuiApplication):
      window = QWindow()
      inWindow = Private.toNativeTouchPoints(points, window)
      self.assertEqual([point.id for point in inWindow], [3, 4])
    with self.assertRaises(DispatchException):
      Private.toNativeTouchPoints([pressed, 5], None)
    with self.assertRaises(DispatchException):
      Private.toNativeTouchPoints(5, None)
    with self.assertRaises(DispatchException):
      Private.toNativeTouchPoints(points, 5)
    with self.assertRaises(DispatchException):
      Private.toNativeTouchPoints(points)


#  From tests/test_function_templates_rest_core_callables.py, class TestFunctionTemplatesRestCoreCallables:
  def test_visit_of_a_locker(self) -> None:
    """The function is called at once with what the locker operates on,
    the event loop, the thread or the application; not called for a
    locker of nothing; what it raises is raised."""
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtCore import QEventLoop, QEventLoopLocker, QThread
    loop, thread = QEventLoop(), QThread()
    for locker, held in ((QEventLoopLocker(loop), loop),
                         (QEventLoopLocker(thread), thread),
                         (QEventLoopLocker(), self.app)):
      seen = []
      self.assertIsNone(locker.visit(seen.append))
      self.assertEqual(len(seen), 1)
      self.assertIs(seen[0], held)
    counter = _Counter()
    QEventLoopLocker(None).visit(counter)
    self.assertEqual(counter.calls, [])
    first, second = QEventLoopLocker(loop), QEventLoopLocker(thread)
    first.swap(second)
    seen = []
    first.visit(seen.append)
    second.visit(seen.append)
    self.assertIs(seen[0], thread)
    self.assertIs(seen[1], loop)

    def fail(held: Any) -> None:
      raise KeyError(type(held).__name__)

    with self.assertRaises(KeyError):
      first.visit(fail)
    for wrong in ((5,), (None,), ()):
      with self.assertRaises(DispatchException):
        first.visit(*wrong)


#  From tests/test_function_templates_rest_core_callables.py, class TestFunctionTemplatesRestCoreCallables:
  def test_emplaced_results(self) -> None:
    """A result made of the arguments, of the class that comes last:
    Python's own types, value classes of Qt by their constructors, and
    a QObject by its address."""
    from cutienator.QtCore import QPoint, QtPrivate, QTimer, QUrl, QVariant
    store = QtPrivate.ResultStoreBase()
    self.assertEqual(store.emplaceResult(0, 41, int), 0)
    self.assertEqual(store.emplaceResult(0, 42, int), -1)
    self.assertEqual(store.emplaceResult(-1, int), 1)
    first = self._orSkip(lambda: store.resultAt(0).value(int))
    self.assertEqual(first, 41)
    self.assertEqual(store.resultAt(1).value(int), 0)
    store.clear(int)
    for given, cls, value in (
        ((), int, 0), ((True,), int, 1), ((2.0,), int, 2),
        ((-2 ** 31,), int, -2 ** 31), ((), float, 0.0), ((5,), float, 5.0),
        ((), bool, False), ((1,), bool, True), ((), str, ''),
        (('x',), str, 'x'), ((b'ab',), str, 'ab'), ((), bytes, b''),
        (('ab',), bytes, b'ab'), ((), list, []),
        ((['a', 1],), list, ['a', 1]), ((), dict, {}),
        (({'a': 1},), dict, {'a': 1})):
      self.assertEqual(store.emplaceResult(0, *given, cls), 0)
      found = store.resultAt(0).value(cls)
      self.assertIs(type(found), cls)
      self.assertEqual(found, value)
      store.clear(cls)
    self.assertEqual(store.emplaceResult(0, 'http://a.b/c', QUrl), 0)
    found = store.resultAt(0).value(QUrl)
    self.assertEqual(found.toString(), 'http://a.b/c')
    store.clear(QUrl)
    store.emplaceResult(0, QUrl)
    self.assertEqual(store.resultAt(0).value(QUrl).toString(), '')
    store.clear(QUrl)
    store.emplaceResult(0, 3, 4, QPoint)
    self.assertEqual(store.resultAt(0).value(QPoint).y(), 4)
    store.clear(QPoint)
    store.emplaceResult(0, 5, QVariant)
    self.assertEqual(store.resultAt(0).value(QVariant).value(), 5)
    store.clear(QVariant)
    timer = QTimer()
    self.assertEqual(store.emplaceResult(0, timer, QTimer), 0)
    self.assertIs(store.resultAt(0).value(QTimer), timer)
    store.clear(QTimer)
    self.assertEqual(store.count(), 0)


#  From tests/test_function_templates_rest_core_callables.py, class TestFunctionTemplatesRestCoreCallables:
  def test_emplaced_refusals(self) -> None:
    """No class last, arguments that make no value of the class, a new
    QObject in the store, and a number C++'s 'int' cannot hold: refused
    before anything is added."""
    from cutienator.cute import quint8
    from cutienator.QtCore import QPoint, QtPrivate, QTimer, QUrl
    store = QtPrivate.ResultStoreBase()
    timer = QTimer()
    for wrong in ((0,), (0, 5), (0, None), (0, 2.5, int), (0, '5', int),
                  (0, 1, 2, int), (0, QTimer), (0, timer, QUrl),
                  (0, timer, timer, QTimer), (0, 5, quint8),
                  (0, 'a', 'b', 'c', QPoint), ('a', 5, int), (0, tuple),
                  (0, 2, bool)):
      with self.assertRaises(TypeError):
        store.emplaceResult(*wrong)
    for wrong in (2 ** 31, -2 ** 31 - 1, 2 ** 70):
      with self.assertRaises(OverflowError):
        store.emplaceResult(0, wrong, int)
    #  The index is an 'int' of C++: neither cut nor taken from a bool
    #  or a float.
    for wrong in (2 ** 31, 2 ** 32, -2 ** 31 - 1):
      with self.assertRaises(OverflowError):
        store.emplaceResult(wrong, 5, int)
    for wrong in (True, 0.0, 2.0, None):
      with self.assertRaises(TypeError):
        store.emplaceResult(wrong, 5, int)
    self.assertEqual(store.count(), 0)
    self.assertFalse(store.contains(0))


#  From tests/test_function_templates_rest_core_callables.py, class TestFunctionTemplatesRestCoreCallables:
  def test_call_internal_writes_the_value(self) -> None:
    """What the function gives is written where Qt asked for it, as the
    class says: numbers, text, lists, enums, values of Qt, sized
    numbers, and a QObject by its address."""
    from cutienator.cute import qint16, quint8, quint64
    from cutienator.QtCore import QObject, Qt, QtPrivate, QTimer, QUrl
    for cls, value, name, wanted in (
        (int, 5, 'int', 5), (int, -2 ** 31, 'int', -2 ** 31),
        (int, True, 'int', 1), (int, 2.0, 'int', 2),
        (float, 2.5, 'double', 2.5), (float, 3, 'double', 3.0),
        (bool, True, 'bool', True), (bool, 0, 'bool', False),
        (str, 'hej', 'QString', 'hej'), (str, b'ab', 'QString', 'ab'),
        (bytes, b'\x00\xff', 'QByteArray', b'\x00\xff'),
        (list, [1, 'a', 2.5], 'QVariantList', [1, 'a', 2.5]),
        (list, ['a', 'b'], 'QVariantList', ['a', 'b']),
        (dict, {'a': [1]}, 'QVariantMap', {'a': [1]})):
      self.assertEqual(self._written(cls, value), (name, wanted))
    name, found = self._written(QUrl, QUrl('http://a.b/c'))
    self.assertEqual((name, found.toString()), ('QUrl', 'http://a.b/c'))
    self.assertEqual(self._written(Qt.Key, Qt.Key.Key_A)[0], 'Qt::Key')
    for cls, value, name in (
        (quint8, 200, 'uchar'), (quint8, quint8(7), 'uchar'),
        (quint64, 2 ** 64 - 1, 'qulonglong'), (qint16, -5, 'short')):
      self.assertEqual(self._written(cls, value, name), (name, int(value)))
    call = QtPrivate.FunctorCallBase.call_internal
    key = ctypes.c_int(0)
    call((ctypes.c_void_p * 1)(ctypes.addressof(key)),
         lambda: Qt.Key.Key_A, Qt.Key)
    self.assertEqual(key.value, Qt.Key.Key_A.value)
    flags = ctypes.c_int(0)
    both = Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignTop
    call((ctypes.c_void_p * 1)(ctypes.addressof(flags)),
         lambda: both, Qt.AlignmentFlag)
    self.assertEqual(flags.value, both.value)
    slot = ctypes.c_void_p(0)
    argv = (ctypes.c_void_p * 1)(ctypes.addressof(slot))
    timer = QTimer()
    call(argv, lambda: timer, QTimer)
    self.assertIs(QObject._cuteAt(slot.value), timer)
    call(ctypes.addressof(argv), lambda: None, QObject)
    self.assertIsNone(slot.value)


#  From tests/test_function_templates_rest_core_callables.py, class TestFunctionTemplatesRestCoreCallables:
  def test_call_internal_writes_nothing(self) -> None:
    """With None for the class, where the function gives None, and
    where Qt asked for no value, the function is called and nothing is
    written; what it raises is raised."""
    from cutienator.QtCore import QtPrivate
    call = QtPrivate.FunctorCallBase.call_internal
    counter = _Counter()
    self.assertIsNone(call(None, counter, None))
    self.assertIsNone(call(None, counter, type(None)))
    self.assertEqual(len(counter.calls), 2)
    number = ctypes.c_int(77)
    argv = (ctypes.c_void_p * 1)(ctypes.addressof(number))
    call(argv, counter, int)
    self.assertEqual((number.value, len(counter.calls)), (77, 3))
    call((ctypes.c_void_p * 1)(None), lambda: counter() or 5, int)
    self.assertEqual((number.value, len(counter.calls)), (77, 4))
    call(argv, lambda: 12, int)
    self.assertEqual(number.value, 12)

    def fail() -> int:
      raise KeyError('raised by the function')

    with self.assertRaises(KeyError):
      call(argv, fail, int)
    self.assertEqual(number.value, 12)


#  From tests/test_function_templates_rest_core_callables.py, class TestFunctionTemplatesRestCoreCallables:
  def test_call_internal_refusals(self) -> None:
    """What is no value of the class, a number C++ cannot hold, a class
    Qt has no type for, and no array where one is read: refused, and
    nothing written."""
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.cute import quint8
    from cutienator.QtCore import QObject, Qt, QtPrivate, QTimer, QUrl
    call = QtPrivate.FunctorCallBase.call_internal
    number = ctypes.c_int(77)
    argv = (ctypes.c_void_p * 1)(ctypes.addressof(number))
    for cls, value in ((int, 2.5), (int, 'a'), (quint8, 'a'), (float, 'a'),
                       (str, 5), (list, (1, 2)), (QUrl, 'http://a'),
                       (QTimer, QObject()), (Qt.Key, 65),
                       (Qt.Key, Qt.AlignmentFlag.AlignLeft), (tuple, (1,)),
                       (object, 1), (bool, 2)):
      with self.assertRaises(TypeError):
        call(argv, lambda: value, cls)
    for cls, value in ((int, 2 ** 31), (int, -2 ** 31 - 1), (quint8, 256),
                       (quint8, -1), (list, [2 ** 70]),
                       (dict, {'a': 2 ** 70})):
      with self.assertRaises(OverflowError):
        call(argv, lambda: value, cls)
    with self.assertRaises(TypeError):
      call(None, lambda: 5, int)
    for wrong in ((argv, 5, int), (argv, lambda: 5), (argv, lambda: 5, 5)):
      with self.assertRaises(DispatchException):
        call(*wrong)
    self.assertEqual(number.value, 77)


#  From tests/test_function_templates_rest_core_callables.py, class TestFunctionTemplatesRestCoreCallables:
  def test_binding_table_typed(self) -> None:
    """A binding Qt makes of a function of Python by the table of its
    class: Qt calls it at once and again when a property it read
    changes, for a whole number, a bool, text and an enum."""
    from cutienator.QtCore import QBindable, Qt, QtPrivate, QTimer
    fast, slow = QTimer(), QTimer()
    fast.setInterval(25)

    def tenfold() -> int:
      return fast.interval() * 10

    create = QtPrivate.BindingFunctionVTable.createFor
    table = create(type(tenfold), int)
    self.assertIsInstance(table, QtPrivate.BindingFunctionVTable)
    self.assertEqual(table.size, ctypes.sizeof(ctypes.c_void_p))
    self.assertIs(create(type(tenfold), int), table)
    self.assertIsNot(create(type(tenfold), bool), table)
    slow.bindableInterval().setBinding(self._binding(tenfold, int, int))
    self.assertEqual(slow.interval(), 250)
    self.assertTrue(slow.bindableInterval().hasBinding())
    fast.setInterval(30)
    self.assertEqual(slow.interval(), 300)
    timer = QTimer()
    for name, cls, function, read, wanted in (
        ('singleShot', bool, lambda: True, timer.isSingleShot, True),
        ('timerType', Qt.TimerType, lambda: Qt.TimerType.PreciseTimer,
         timer.timerType, Qt.TimerType.PreciseTimer),
        ('objectName', str, lambda: 'named', timer.objectName, 'named')):
      QBindable(timer, name).setBinding(self._binding(function, cls, cls))
      self.assertEqual(read(), wanted)
    counter = _Counter()
    counted = QTimer()
    counted.setInterval(4)
    with self.assertRaises(TypeError):
      #  A callable object giving None, where Qt needs an int.
      counted.bindableInterval().setBinding(
          self._binding(counter, int, int))
    self.assertEqual(counted.interval(), 4)
    self.assertEqual(counter.calls, [()])
    with self.assertRaises(TypeError):
      #  The table of a float for a property that holds an int: C++
      #  would write eight bytes where four are.
      counted.bindableInterval().setBinding(
          self._binding(lambda: 2.5, int, float))
    self.assertEqual(counted.interval(), 4)


#  From tests/test_function_templates_rest_core_callables.py, class TestFunctionTemplatesRestCoreCallables:
  def test_binding_table_of_objects(self) -> None:
    """A property holding a QObject holds its address: the table writes
    the address of the object the function gives, says so only where it
    changed, and refuses a property that holds no QObject."""
    from cutienator.occult import Rituals
    from cutienator.QtCore import QMetaType, QObject, QtPrivate

    def addressOf(metaType: Any) -> Any:
      """Gives the one address a QMetaType is, as C++ hands one over."""
      held = metaType.uglySide.getAddress()
      return ctypes.c_void_p.from_address(held).value

    target = QObject()
    given = [target]

    def give() -> Any:
      return given[0]

    create = QtPrivate.BindingFunctionVTable.createFor
    table = create(type(give), QObject)
    #  Qt's table, as C lays it out: its first address is the function
    #  evaluating a binding, called here as Qt calls it; its last number
    #  the size of a functor.
    laidOut = (ctypes.c_void_p * 4).from_address(table.uglySide.getAddress())
    self.assertEqual(laidOut[3], ctypes.sizeof(ctypes.c_void_p))
    shape = ctypes.CFUNCTYPE(
        ctypes.c_bool, ctypes.c_void_p, ctypes.c_void_p, ctypes.c_void_p)
    evaluate = shape(laidOut[0])
    functor = ctypes.py_object(give)
    place = ctypes.c_void_p(None)
    star = addressOf(QMetaType(QMetaType.Type.QObjectStar.value))
    where = (ctypes.addressof(place), ctypes.addressof(functor))
    self.assertTrue(evaluate(star, *where))
    self.assertIs(QObject._cuteAt(place.value), target)
    self.assertFalse(evaluate(star, *where))
    given[0] = None
    self.assertTrue(evaluate(star, *where))
    self.assertIsNone(place.value)
    self.assertFalse(evaluate(addressOf(QMetaType.fromType(int)), *where))
    with self.assertRaises(TypeError):
      Rituals._raiseKept()
    self.assertIsNone(place.value)


#  From tests/test_function_templates_rest_core_callables.py, class TestFunctionTemplatesRestCoreCallables:
  def test_binding_table_untyped(self) -> None:
    """Qt's untyped form: the function is handed the QMetaType of the
    property and its data, writes the value itself and says whether it
    changed it."""
    from cutienator.QtCore import QMetaType, QtPrivate, QTimer
    from cutienator.QtCore import QUntypedPropertyData
    seen = []

    def write(metaType: Any, data: Any) -> bool:
      seen.append((type(metaType), metaType.name(), type(data)))
      there = ctypes.c_int.from_address(data.uglySide.getAddress())
      if there.value == 777:
        return False
      there.value = 777
      return True

    table = QtPrivate.BindingFunctionVTable.createFor(type(write))
    self.assertEqual(table.size, ctypes.sizeof(ctypes.c_void_p))
    timer = QTimer()
    timer.bindableInterval().setBinding(self._binding(write, int))
    self.assertEqual(timer.interval(), 777)
    self.assertEqual(seen[0], (QMetaType, 'int', QUntypedPropertyData))
    other = QTimer()
    other.setInterval(5)
    with self.assertRaises(TypeError):
      #  The untyped function has to say True or False.
      other.bindableInterval().setBinding(
          self._binding(lambda metaType, data: None, int))
    self.assertEqual(other.interval(), 5)


#  From tests/test_function_templates_rest_core_callables.py, class TestFunctionTemplatesRestCoreCallables:
  def test_binding_table_lifetime_and_refusals(self) -> None:
    """Python holds the function as long as Qt keeps the binding, and
    lets go when Qt removes it; what the function raises is raised where
    Python was; a class that cannot be called, and one Qt has no type
    for, are refused."""
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtCore import QtPrivate, QTimer

    class Five:
      """Gives five."""

      def __call__(self) -> int:
        return 5

    five = Five()
    held = weakref.ref(five)
    binding = self._binding(five, int, int)
    del five
    gc.collect()
    self.assertIsNotNone(held())
    timer = QTimer()
    timer.bindableInterval().setBinding(binding)
    del binding
    gc.collect()
    self.assertEqual(timer.interval(), 5)
    self.assertIsNotNone(held())
    timer.setInterval(9)
    gc.collect()
    self.assertIsNone(held())
    self.assertEqual(timer.interval(), 9)

    def fail() -> int:
      raise ValueError('raised by the binding')

    failing = QTimer()
    failing.setInterval(3)
    with self.assertRaises(ValueError):
      failing.bindableInterval().setBinding(self._binding(fail, int, int))
    self.assertEqual(failing.interval(), 3)
    create = QtPrivate.BindingFunctionVTable.createFor
    for wrong in ((int,), (int, int), (type(fail), tuple),
                  (type(fail), object)):
      with self.assertRaises(TypeError):
        create(*wrong)
    for wrong in ((5,), (type(fail), 5), (), (fail,)):
      with self.assertRaises(DispatchException):
        create(*wrong)


#  From tests/test_function_templates_rest_core_callables.py, class TestFunctionTemplatesRestCoreCallables:
  def test_templates_over_a_future_stay_stubs(self) -> None:
    """Qt's template over a QFuture of a QFuture, which no function of
    Qt gives, says so when called. (QFutureInterfaceBase.get was here
    until QFuture was written by hand on 2026-12-07.)"""
    from cutienator.QtCore import QtPrivate
    with self.assertRaises(NotImplementedError):
      QtPrivate.UnwrapHandler.unwrapImpl(None)


#  From tests/test_function_templates_rest_grpc_protobuf.py, class TestFunctionTemplatesRestGrpcProtobuf:
  def test_oneof_gives_what_it_holds(self) -> None:
    """'value' with the type as an argument, for each type Python has as
    its own, and for a QByteArray."""
    from cutienator.QtCore import QByteArray, QVariant
    from cutienator.QtProtobuf import QtProtobufPrivate
    oneof = QtProtobufPrivate.QProtobufOneof()
    self._orSkip(lambda: oneof.setValue(QVariant(7), 3))
    self.assertEqual(oneof.value(int), 7)
    self.assertIs(type(oneof.value(int)), int)
    for given, cls in ((True, bool), (-2 ** 31, int), (1.5, float),
                       ('text', str), (b'by\x00te', bytes)):
      oneof.setValue(QVariant.fromValue(given), 4)
      found = oneof.value(cls)
      self.assertIs(type(found), cls)
      self.assertEqual(found, given)
    oneof.setValue(QVariant.fromValue(b'held'), 5)
    self.assertEqual(bytes(oneof.value(QByteArray)), b'held')
    self.assertEqual(oneof.fieldNumber(), 5)


#  From tests/test_function_templates_rest_grpc_protobuf.py, class TestFunctionTemplatesRestGrpcProtobuf:
  def test_oneof_gives_sized_numbers(self) -> None:
    """'value' of protobuf's whole numbers of 32 and 64 bits, by the type
    of C++ each is on this system, at the ends of what each holds."""
    from cutienator.cute import qint32, qint64, quint32, quint64
    from cutienator.occult import Rituals
    from cutienator.QtProtobuf import QtProtobufPrivate
    oneof = QtProtobufPrivate.QProtobufOneof()
    cases = (
        (32, True, qint32, ctypes.c_int32, -2 ** 31),
        (32, False, quint32, ctypes.c_uint32, 2 ** 32 - 1),
        (64, True, qint64, ctypes.c_int64, -2 ** 63),
        (64, False, quint64, ctypes.c_uint64, 2 ** 64 - 1),
    )
    for bits, hasSign, cls, place, number in cases:
      typeId = self._orSkip(lambda: Rituals.callFrom(
          'QtProtobuf', 'ritual_cute_oneof_number_type', bits, hasSign))
      self.assertGreater(typeId, 0)
      oneof.setValue(self._createBox(typeId, place(number)), 9)
      found = oneof.value(cls)
      self.assertIs(type(found), cls)
      self.assertEqual(int(found), number)
      self.assertTrue(oneof.isEqual(cls(number), 9))
      self.assertFalse(oneof.isEqual(cls(1), 9))
      self.assertFalse(oneof.isEqual(cls(number), 8))
      if cls is not qint32:
        #  Another type than the oneof holds: no value as in C++, and
        #  nothing equal.
        with self.assertRaises(TypeError):
          oneof.value(int)
        self.assertFalse(oneof.isEqual(1, 9))
    self.assertEqual(Rituals.callFrom(
        'QtProtobuf', 'ritual_cute_oneof_number_type', 16, True), 0)


#  From tests/test_function_templates_rest_grpc_protobuf.py, class TestFunctionTemplatesRestGrpcProtobuf:
  def test_oneof_gives_an_enum(self) -> None:
    """'value' and 'isEqual' of an enum Qt's meta-objects know."""
    from cutienator.QtCore import QMetaType, Qt
    from cutienator.QtProtobuf import QtProtobufPrivate
    oneof = QtProtobufPrivate.QProtobufOneof()
    typeId = QMetaType.fromType(Qt.Orientation).id()
    number = Qt.Orientation.Vertical.value
    box = self._createBox(typeId, ctypes.c_int(number))
    self._orSkip(lambda: oneof.setValue(box, 5))
    self.assertIs(oneof.value(Qt.Orientation), Qt.Orientation.Vertical)
    self.assertTrue(oneof.isEqual(Qt.Orientation.Vertical, 5))
    self.assertFalse(oneof.isEqual(Qt.Orientation.Horizontal, 5))
    self.assertFalse(oneof.isEqual(Qt.Orientation.Vertical, 6))
    with self.assertRaises(TypeError):
      oneof.value(int)


#  From tests/test_function_templates_rest_grpc_protobuf.py, class TestFunctionTemplatesRestGrpcProtobuf:
  def test_oneof_is_equal(self) -> None:
    """'isEqual' takes its type from the value: the field, the type and
    the value all have to be the same."""
    from cutienator.cute import quint32
    from cutienator.QtCore import QByteArray, QVariant
    from cutienator.QtProtobuf import QtProtobufPrivate
    oneof = QtProtobufPrivate.QProtobufOneof()
    self._orSkip(lambda: oneof.isEqual(0, 0))
    self.assertFalse(oneof.isEqual(0, 0))
    for given, other in ((7, 8), (True, False), (1.5, 2.5), ('a', 'b'),
                         (b'a\x00', b'a')):
      oneof.setValue(QVariant.fromValue(given), 3)
      self.assertTrue(oneof.isEqual(given, 3))
      self.assertFalse(oneof.isEqual(other, 3))
      self.assertFalse(oneof.isEqual(given, 4))
      self.assertFalse(oneof.isEqual(quint32(1), 3))
    self.assertTrue(oneof.isEqual(QByteArray(b'a\x00'), 3))
    self.assertFalse(oneof.isEqual('a\x00', 3))
    oneof.setValue(QVariant(1), 3)
    #  An int is C++'s 'int', and True is a 'bool': another type.
    self.assertFalse(oneof.isEqual(True, 3))
    self.assertFalse(oneof.isEqual(1.0, 3))


#  From tests/test_function_templates_rest_grpc_protobuf.py, class TestFunctionTemplatesRestGrpcProtobuf:
  def test_oneof_refuses(self) -> None:
    """What Qt's templates refuse while C++ compiles is refused before
    C++, and so is a number C++'s 'int' does not hold."""
    from cutienator.cute import qint16, quint8
    from cutienator.QtCore import Qt, QVariant
    from cutienator.QtProtobuf import QProtobufMessage, QtProtobufPrivate
    oneof = QtProtobufPrivate.QProtobufOneof()
    for cls in (list, dict, object, complex, QVariant, QProtobufMessage,
                Qt.AlignmentFlag):
      with self.assertRaises(TypeError):
        oneof.value(cls)
    for given in (None, [1], 1j, bytearray(b'a'), object()):
      with self.assertRaises(TypeError):
        oneof.isEqual(given, 1)
    for given, field in ((2 ** 31, 1), (-2 ** 31 - 1, 1), ('a', 2 ** 31)):
      with self.assertRaises(OverflowError):
        oneof.isEqual(given, field)
    #  From here on the target file of QtProtobuf is asked. Nothing held,
    #  and a value of another type: no value to give.
    self._orSkip(lambda: oneof.fieldNumber())
    with self.assertRaises(TypeError):
      oneof.value(int)
    oneof.setValue(QVariant('text'), 2)
    with self.assertRaises(TypeError):
      oneof.value(int)
    self.assertEqual(oneof.value(str), 'text')
    #  Protobuf has no whole number of 8 or of 16 bits.
    for cls in (quint8, qint16):
      with self.assertRaises(TypeError):
        oneof.value(cls)
      with self.assertRaises(TypeError):
        oneof.isEqual(cls(1), 2)


#  From tests/test_function_templates_rest_grpc_protobuf.py, class TestFunctionTemplatesRestGrpcProtobuf:
  def test_oneof_raw_value_is_a_copy(self) -> None:
    """'rawValue' gives a copy each time, and the oneof keeps its own."""
    from cutienator.QtCore import QVariant
    from cutienator.QtProtobuf import QtProtobufPrivate
    oneof = QtProtobufPrivate.QProtobufOneof()
    self._orSkip(lambda: oneof.setValue(QVariant('kept'), 2))
    names = [oneof.rawValue().typeName() for _ in range(20)]
    gc.collect()
    self.assertEqual(names, ['QString'] * 20)
    self.assertEqual(oneof.value(str), 'kept')
    self.assertEqual(QtProtobufPrivate.QProtobufOneof(oneof).value(str),
                     'kept')


#  From tests/test_function_templates_rest_grpc_protobuf.py, class TestFunctionTemplatesRestGrpcProtobuf:
  def test_what_stays_a_stub(self) -> None:
    """The templates over classes cutienator has no cute class of."""
    from cutienator.QtProtobuf import QProtobufRepeatedIterator
    from cutienator.QtProtobuf import QtProtobufPrivate
    for stub in (QtProtobufPrivate.QProtobufOneof.message,
                 QProtobufRepeatedIterator.fromList,
                 QProtobufRepeatedIterator.MakeImpl):
      with self.assertRaises(NotImplementedError):
        stub()


#  From tests/test_function_templates_rest_grpc_protobuf.py, class TestFunctionTemplatesRestGrpcProtobuf:
  def test_iterator_reads_and_fills_a_hash(self) -> None:
    """'fromHash' of a QHash of numbers and text: Qt's iterator gives
    each pair as a message, and puts a new one in."""
    from cutienator.QtCore import QHash, QVariant
    from cutienator.QtProtobuf import QProtobufRepeatedIterator
    table = QHash[int, str]({1: 'one'})
    walker = self._orSkip(lambda: QProtobufRepeatedIterator.fromHash(table))
    self.assertIsInstance(walker, QProtobufRepeatedIterator)
    self.assertTrue(walker.isValid())
    self.assertTrue(walker.hasNext())
    entry = walker.next()
    self.assertEqual(entry.metaObject().className(),
                     'QProtobufMapEntry<int, QString>')
    self.assertEqual(entry.property('key').value(), 1)
    self.assertEqual(entry.property('value').value(), 'one')
    self.assertFalse(walker.hasNext())
    added = walker.addNext()
    self.assertTrue(added.setProperty('key', QVariant(2)))
    self.assertTrue(added.setProperty('value', QVariant('two')))
    walker.push()
    self.assertEqual(sorted(table.items()), [(1, 'one'), (2, 'two')])


#  From tests/test_function_templates_rest_grpc_protobuf.py, class TestFunctionTemplatesRestGrpcProtobuf:
  def test_iterator_of_each_specialization(self) -> None:
    """The three specializations Qt's template takes that cutienator has,
    at the ends of what an 'int' holds, and with a zero byte."""
    from cutienator.QtCore import QByteArray, QHash, QVariant
    from cutienator.QtProtobuf import QProtobufRepeatedIterator
    numbers = QHash[int, int]()
    walker = self._orSkip(
        lambda: QProtobufRepeatedIterator.fromHash(numbers))
    self.assertFalse(walker.hasNext())
    added = walker.addNext()
    added.setProperty('key', QVariant(-2 ** 31))
    added.setProperty('value', QVariant(2 ** 31 - 1))
    walker.push()
    self.assertEqual(sorted(numbers.items()), [(-2 ** 31, 2 ** 31 - 1)])
    self.assertEqual(added.metaObject().className(),
                     'QProtobufMapEntry<int, int>')
    blobs = QHash[int, QByteArray]({7: QByteArray(b'a\x00b')})
    entry = QProtobufRepeatedIterator.fromHash(blobs).next()
    self.assertEqual(entry.property('key').value(), 7)
    self.assertEqual(entry.property('value').value(), b'a\x00b')


#  From tests/test_function_templates_rest_json_debug.py, class TestFunctionTemplatesRestJsonDebug:
  def test_to_floating_point_of_other_bits(self) -> None:
    """As Qt's template, nothing asks what the element is: its bits are
    given as a number of the type asked for."""
    from cutienator.QtCore import qfloat16

    def asType(bits: int, whole: str, fraction: str) -> float:
      """Gives the lowest bits of a number as a floating-point number
      of their size."""
      size = struct.calcsize(whole)
      low = bits & ((1 << (8 * size)) - 1)
      return struct.unpack(fraction, struct.pack(whole, low))[0]

    five = self._reader(0x05, b'')
    self.assertTrue(five.isUnsignedInteger())
    self.assertEqual(five._toFloatingPoint(float), asType(5, '<Q', '<d'))
    self.assertEqual(
        five._toFloatingPoint('float'), asType(5, '<I', '<f'))
    self.assertTrue(
        five._toFloatingPoint(qfloat16) == asType(5, '<H', '<e'))
    bits = struct.unpack('>Q', struct.pack('>d', 0.1))[0]
    tenth = self._reader(0xfb, struct.pack('>d', 0.1))
    self.assertEqual(tenth.value64, bits)
    self.assertEqual(
        tenth._toFloatingPoint('float'), asType(bits, '<I', '<f'))
    self.assertTrue(
        tenth._toFloatingPoint(qfloat16) == asType(bits, '<H', '<e'))
    single = self._reader(0xfa, struct.pack('>f', 1.0))
    self.assertEqual(
        single._toFloatingPoint(float), asType(0x3f800000, '<Q', '<d'))


#  From tests/test_function_templates_rest_json_debug.py, class TestFunctionTemplatesRestJsonDebug:
  def test_to_floating_point_of_whole_numbers(self) -> None:
    """A type of whole numbers, which C++ takes too: the lowest bits of
    'value64', with a sign or without, as C++ reads them."""
    from cutienator.cute import (qint16, qint32, qint64, quint8, quint16,
                                 quint32, quint64)
    five = self._reader(0x05, b'')
    for cls in (quint8, qint16, quint16, qint32, quint32, qint64, quint64):
      got = five._toFloatingPoint(cls)
      self.assertIs(type(got), cls)
      self.assertEqual(got, 5)
    self.assertIs(type(five._toFloatingPoint(int)), int)
    self.assertEqual(five._toFloatingPoint(int), 5)
    bits = struct.unpack('>Q', struct.pack('>d', -2.5))[0]
    negative = self._reader(0xfb, struct.pack('>d', -2.5))
    self.assertEqual(negative.value64, bits)
    self.assertEqual(negative._toFloatingPoint(quint64), bits)
    self.assertEqual(
        negative._toFloatingPoint(qint64), bits - 2 ** 64)
    self.assertEqual(negative._toFloatingPoint(int), 0)
    self.assertEqual(negative._toFloatingPoint(quint32), 0)
    self.assertEqual(negative._toFloatingPoint(quint8), 0)
    full = self._reader(0x1b, b'\xff' * 8)
    self.assertEqual(full.value64, 2 ** 64 - 1)
    for cls, want in ((quint8, 255), (qint16, -1), (quint16, 65535),
                      (qint32, -1), (int, -1), (quint32, 2 ** 32 - 1),
                      (qint64, -1), (quint64, 2 ** 64 - 1)):
      self.assertEqual(full._toFloatingPoint(cls), want)
    high = self._reader(0x1b, struct.pack('>Q', 0x8000000080008080))
    for cls, want in ((quint8, 0x80), (qint16, -0x7f80),
                      (int, 0x8080 - 2 ** 31),
                      (qint64, 0x8000000080008080 - 2 ** 64)):
      self.assertEqual(high._toFloatingPoint(cls), want)


#  From tests/test_function_templates_rest_meta.py, class TestFunctionTemplatesRestMeta:
  def test_emplace_values_of_python(self) -> None:
    """A new value of each type Python has as its own, of nothing and of
    one value; a number comes back in place."""
    from cutienator.QtCore import QVariant
    box = QVariant('before')
    whole = box.emplace(7, int)
    self.assertEqual((box.typeName(), box.value()), ('int', 7))
    self.assertFalse(box.isNull())
    whole.value = 9
    self.assertEqual(box.value(), 9)
    self.assertEqual(box.emplace(int).value, 0)
    self.assertEqual((box.typeName(), box.value()), ('int', 0))
    self.assertEqual(box.emplace(True, int).value, 1)
    self.assertEqual(box.emplace(-2 ** 31, int).value, -2 ** 31)
    self.assertEqual(box.emplace(2.5, float).value, 2.5)
    self.assertEqual((box.typeName(), box.value()), ('double', 2.5))
    self.assertEqual(box.emplace(3, float).value, 3.0)
    self.assertEqual(box.emplace(float).value, 0.0)
    self.assertIs(box.emplace(1, bool).value, True)
    self.assertEqual((box.typeName(), box.value()), ('bool', True))
    self.assertIs(box.emplace(bool).value, False)
    self.assertEqual(box.emplace('text', str), 'text')
    self.assertEqual((box.typeName(), box.value()), ('QString', 'text'))
    self.assertEqual(box.emplace(str), '')
    self.assertEqual(box.typeName(), 'QString')
    self.assertEqual(box.emplace(b'by', bytes), b'by')
    self.assertEqual((box.typeName(), box.value()), ('QByteArray', b'by'))
    self.assertEqual(box.emplace(['a', 'b'], list), ['a', 'b'])
    self.assertEqual(box.typeName(), 'QVariantList')
    self.assertEqual(box.emplace([1, 'b', 2.5], list), [1, 'b', 2.5])
    self.assertEqual(box.emplace(list), [])
    self.assertEqual(box.emplace({'k': 1}, dict), {'k': 1})
    self.assertEqual(box.typeName(), 'QVariantMap')
    self.assertEqual(box.value(), {'k': 1})
    self.assertEqual(box.emplaceImpl(5, int).value, 5)


#  From tests/test_function_templates_rest_meta.py, class TestFunctionTemplatesRestMeta:
  def test_emplace_sized_numbers_and_enums(self) -> None:
    """A sized number is the number of C++ of its width; an enum is
    made of one member of it."""
    from cutienator.cute import qint64, quint8, quint32
    from cutienator.QtCore import QVariant, Qt
    box = QVariant()
    small = box.emplace(200, quint8)
    self.assertEqual((box.typeName(), box.value()), ('uchar', 200))
    small.value = 201
    self.assertEqual(box.value(), 201)
    self.assertEqual(box.emplace(2 ** 40, qint64).value, 2 ** 40)
    self.assertEqual(box.typeName(), 'qlonglong')
    self.assertEqual(box.emplace(quint32).value, 0)
    self.assertEqual(box.typeName(), 'uint')
    turned = box.emplace(Qt.Orientation.Vertical, Qt.Orientation)
    self.assertEqual(box.typeName(), 'Qt::Orientation')
    self.assertEqual(turned.value, Qt.Orientation.Vertical.value)
    self.assertEqual(box.value(Qt.Orientation), Qt.Orientation.Vertical)
    self.assertEqual(box.emplace(Qt.Orientation).value, 0)
    joined = Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignTop
    self.assertEqual(box.emplace(joined, Qt.AlignmentFlag).value, 33)
    self.assertEqual(box.value(int), 33)


#  From tests/test_function_templates_rest_meta.py, class TestFunctionTemplatesRestMeta:
  def test_emplace_values_of_qt(self) -> None:
    """A value of a class of Qt is made by its own constructors and
    comes back in place; a QVariant may hold a QVariant."""
    from cutienator.QtCore import QPoint, QRect, QUrl, QVariant
    box = QVariant('before')
    point = box.emplace(3, 4, QPoint)
    self.assertEqual(box.typeName(), 'QPoint')
    self.assertEqual((box.value().x(), box.value().y()), (3, 4))
    point.setX(11)
    self.assertEqual(box.value().x(), 11)
    self.assertEqual(box.emplace(QPoint).isNull(), True)
    self.assertEqual(box.emplace(1, 2, 3, 4, QRect).width(), 3)
    self.assertEqual(box.typeName(), 'QRect')
    self.assertEqual(
        box.emplace('https://a.b/c', QUrl).toString(), 'https://a.b/c')
    self.assertEqual(box.value().host(), 'a.b')
    inner = box.emplace(QVariant(5), QVariant)
    self.assertEqual(box.typeName(), 'QVariant')
    self.assertEqual((inner.typeName(), inner.value()), ('int', 5))
    #  A value in the box itself is copied before the box lets go of it.
    box.emplace(3, 4, QPoint)
    again = box.emplace(box.typedData(QPoint), QPoint)
    self.assertEqual((again.x(), again.y()), (3, 4))


#  From tests/test_function_templates_rest_meta.py, class TestFunctionTemplatesRestMeta:
  def test_emplace_memory(self) -> None:
    """A value too large to lie inside the box has memory of its own:
    another box sharing it keeps the old value, and a box alone has the
    new value put in the memory it has."""
    from cutienator.QtCore import QLineF, QRectF, QVariant
    box = QVariant()
    box.emplace(1, 2, 3, 4, QLineF)
    other = QVariant(box)
    #  The copy is made at its first use: now, before the box changes.
    self.assertEqual(other.typeName(), 'QLineF')
    self.assertFalse(box.isDetached())
    rect = box.emplace(5, 6, 7, 8, QRectF)
    self.assertEqual((rect.x(), rect.width()), (5.0, 7.0))
    self.assertEqual(other.typeName(), 'QLineF')
    self.assertEqual(other.value().x1(), 1.0)
    self.assertEqual((box.typeName(), box.value().height()), ('QRectF', 8.0))
    self.assertTrue(box.isDetached())
    place = box.data()
    line = box.emplace(9, 8, 7, 6, QLineF)
    self.assertEqual(box.data(), place)
    self.assertEqual((line.x1(), box.value().y2()), (9.0, 6.0))
    self.assertFalse(box.isNull())


#  From tests/test_function_templates_rest_meta.py, class TestFunctionTemplatesRestMeta:
  def test_emplace_objects(self) -> None:
    """A QObject class stands for the address of an object, as the box
    'fromValue' makes of one holds it."""
    from cutienator.QtCore import QObject, QTimer, QVariant
    timer = QTimer()
    box = QVariant(5)
    place = box.emplace(timer, QTimer)
    self.assertEqual(box.typeName(), 'QObject*')
    self.assertEqual(place.value, timer._addressAs('QObject'))
    self.assertIs(box.value(), timer)
    self.assertIs(box.value(QTimer), timer)
    self.assertIsNone(box.emplace(None, QObject).value)
    self.assertEqual(box.typeName(), 'QObject*')
    self.assertIsNone(box.value())
    self.assertIsNone(box.emplace(QTimer).value)


#  From tests/test_function_templates_rest_meta.py, class TestFunctionTemplatesRestMeta:
  def test_emplace_refused(self) -> None:
    """What the C++ compiler refuses is refused before C++, and the box
    keeps what it held."""
    from cutienator.cute import quint8
    from cutienator.QtCore import QObject, QPoint, QTimer, QVariant, Qt
    box = QVariant()
    box.emplace(3, 4, QPoint)
    refused = (
        (TypeError, (5,)), (TypeError, ()), (TypeError, ('a', QPoint)),
        (TypeError, (1, 2, 3, QPoint)), (TypeError, ('5', int)),
        (TypeError, (2.5, int)), (TypeError, (1, 2, int)),
        (OverflowError, (2 ** 31, int)), (OverflowError, (300, quint8)),
        (OverflowError, (-1, quint8)), (TypeError, (2.5, quint8)),
        (TypeError, ('1', float)), (TypeError, (5, str)),
        (TypeError, ('a', 'b', str)), (TypeError, ('a', bytes)),
        (TypeError, ((1, 2), list)), (TypeError, ({1: 2}, dict)),
        (TypeError, (2, Qt.Orientation)),
        (TypeError, (Qt.AlignmentFlag.AlignLeft, Qt.Orientation)),
        (TypeError, (QObject(), QTimer)), (TypeError, (5, QTimer)),
        (TypeError, (object,)), (TypeError, (5, object)),
    )
    for error, args in refused:
      with self.assertRaises(error, msg=repr(args)):
        box.emplace(*args)
      self.assertEqual(box.typeName(), 'QPoint', msg=repr(args))
      self.assertEqual(box.value().x(), 3, msg=repr(args))
    with self.assertRaises(TypeError):
      box.emplaceImpl(5)


#  From tests/test_function_templates_rest_meta.py, class TestFunctionTemplatesRestMeta:
  def test_verify_what_qt_cannot_copy(self) -> None:
    """A class whose values Qt cannot copy, as QJSManagedValue, is
    refused in the words of Qt's 'static_assert', and 'emplace' of it
    leaves the box as it was."""
    from cutienator.QtCore import QMetaType, QUrl, QVariant
    from cutienator.QtQml import QJSEngine, QJSManagedValue
    engine = QJSEngine()
    #  A conversion Qt refuses has it look at the type, which tells Qt
    #  its name.
    with self.assertRaises(TypeError):
      engine.coerceValue(5, QUrl)
    found = self._orSkip(lambda: QMetaType.fromType(QJSManagedValue))
    self.assertFalse(found.isCopyConstructible())
    box = QVariant(5)
    with self.assertRaises(TypeError) as caught:
      box.verifySuitableForEmplace(QJSManagedValue)
    self.assertIn('copyable', str(caught.exception))
    with self.assertRaises(TypeError):
      box.emplace(QJSManagedValue)
    self.assertEqual((box.typeName(), box.value()), ('int', 5))


#  From tests/test_function_templates_rest_meta.py, class TestFunctionTemplatesRestMeta:
  def test_pair_of_numbers(self) -> None:
    """Each member of a pair of two ints, as Qt's own instance of the
    template for that pair gives it."""
    from cutienator.occult import Rituals
    from cutienator.QtCore import QtMetaTypePrivate
    impl = QtMetaTypePrivate.QPairVariantInterfaceImpl

    class IntPair(ctypes.Structure):
      """A std::pair<int, int> as C lays it out."""
      _fields_ = [('first', ctypes.c_int), ('second', ctypes.c_int)]

    held = IntPair(7, -9)
    where = ctypes.c_void_p(ctypes.addressof(held))
    given = ctypes.c_int(0)
    self.assertIsNone(impl.getFirstImpl(where, given, (int, int)))
    self.assertEqual(given.value, 7)
    impl.getSecondImpl(where, given, (int, int))
    self.assertEqual(given.value, -9)
    #  The address of the pair in a list, and both as plain addresses.
    impl.getFirstImpl([ctypes.addressof(held)], given, (int, int))
    self.assertEqual(given.value, 7)
    impl.getSecondImpl(
        ctypes.addressof(where), ctypes.addressof(given), (int, int))
    self.assertEqual(given.value, -9)
    spec = ('ritual_ZN17QtMetaTypePrivate25QPairVariantInterfaceImpl'
            '%sISt4pairIiiEEEvPKPKvPv')
    qtGiven = ctypes.c_int(0)
    for name, wanted in (('12getFirstImpl', 7), ('13getSecondImpl', -9)):
      Rituals.callFrom(
          'QtCore', spec % name, ctypes.addressof(where),
          ctypes.addressof(qtGiven))
      self.assertEqual(qtGiven.value, wanted)


#  From tests/test_function_templates_rest_meta.py, class TestFunctionTemplatesRestMeta:
  def test_pair_layouts(self) -> None:
    """The second member lies where C puts it, for members of unlike
    sizes; a QObject class is an address and an enum its number."""
    from cutienator.cute import qint64, quint8
    from cutienator.QtCore import QTimer, Qt, QtMetaTypePrivate
    impl = QtMetaTypePrivate.QPairVariantInterfaceImpl
    kinds = (
        (quint8, float, ctypes.c_ubyte, ctypes.c_double),
        (bool, int, ctypes.c_bool, ctypes.c_int),
        (qint64, bool, ctypes.c_longlong, ctypes.c_bool),
        (float, quint8, ctypes.c_double, ctypes.c_ubyte),
        (int, qint64, ctypes.c_int, ctypes.c_longlong),
        (Qt.Orientation, float, ctypes.c_int, ctypes.c_double),
    )
    for first, second, firstC, secondC in kinds:

      class Pair(ctypes.Structure):
        """The pair as C lays it out."""
        _fields_ = [('first', firstC), ('second', secondC)]

      found = impl._findPairTypes((first, second))
      self.assertEqual(found[2], Pair.second.offset)
      held = Pair(1, 0)
      where = ctypes.c_void_p(ctypes.addressof(held))
      one, other = firstC(0), secondC(1)
      impl.getFirstImpl(where, one, (first, second))
      impl.getSecondImpl(where, other, (first, second))
      self.assertEqual((one.value, other.value), (1, 0))
    timer = QTimer()

    class ObjectPair(ctypes.Structure):
      """A std::pair<QTimer *, int>."""
      _fields_ = [('first', ctypes.c_void_p), ('second', ctypes.c_int)]

    held = ObjectPair(timer._addressAs('QObject'), 3)
    where = ctypes.c_void_p(ctypes.addressof(held))
    address, number = ctypes.c_void_p(), ctypes.c_int(0)
    impl.getFirstImpl(where, address, (QTimer, int))
    impl.getSecondImpl(where, number, (QTimer, int))
    self.assertEqual(address.value, timer._addressAs('QObject'))
    self.assertEqual(number.value, 3)


#  From tests/test_function_templates_rest_meta.py, class TestFunctionTemplatesRestMeta:
  def test_pair_of_values_of_qt(self) -> None:
    """Text and a QVariant are copied as Qt copies them, as Qt's own
    instance of the template and Qt's own object of the pair give
    them."""
    from cutienator.cute import CuteMixin
    from cutienator.occult import Rituals
    from cutienator.QtCore import QMetaType, QVariant, QtMetaTypePrivate
    impl = QtMetaTypePrivate.QPairVariantInterfaceImpl
    textType, boxType = QMetaType.fromType(str), QMetaType.fromType(QVariant)
    text = 'the first member, too long to lie inside its QString'
    textBox, numberBox = QVariant(text), QVariant(5)
    found = impl._findPairTypes((str, QVariant))
    self.assertEqual(found[2], textType.sizeOf())
    memory = (ctypes.c_ubyte * (found[2] + boxType.sizeOf()))()
    base = ctypes.addressof(memory)
    textType.construct(base, textBox.constData())
    boxType.construct(base + found[2], CuteMixin._valueOf(numberBox))
    where = ctypes.c_void_p(base)
    kinds = (str, QVariant)
    spec = ('ritual_ZN17QtMetaTypePrivate25QPairVariantInterfaceImpl'
            '%sISt4pairI7QString8QVariantEEE%s')
    try:
      first, qtFirst = QVariant('before'), QVariant('before')
      impl.getFirstImpl(where, first.data(), kinds)
      Rituals.callFrom(
          'QtCore', spec % ('12getFirstImpl', 'vPKPKvPv'),
          ctypes.addressof(where), qtFirst.data())
      self.assertEqual((first.value(), qtFirst.value()), (text, text))
      second, qtSecond = QVariant('before'), QVariant('before')
      impl.getSecondImpl(where, CuteMixin._valueOf(second), kinds)
      Rituals.callFrom(
          'QtCore', spec % ('13getSecondImpl', 'vPKPKvPv'),
          ctypes.addressof(where), CuteMixin._valueOf(qtSecond))
      self.assertEqual((second.typeName(), second.value()), ('int', 5))
      self.assertEqual((qtSecond.typeName(), qtSecond.value()), ('int', 5))
      #  The object Qt makes of the pair, whose 'first' calls Qt's own.
      made = impl._cuteOwning(Rituals.callFrom(
          'QtCore', spec % ('C2', 'PKT_'), base))
      qtOwn = QVariant('before')
      made.first(qtOwn.data())
      self.assertEqual(qtOwn.value(), text)
      self.assertEqual(made._metaType_second.name(), 'QVariant')
      #  A member copied to itself stays as it is.
      impl.getFirstImpl(where, base, kinds)
      again = QVariant('before')
      impl.getFirstImpl(where, again.data(), kinds)
      self.assertEqual(again.value(), text)
    finally:
      textType.destruct(base)
      boxType.destruct(base + found[2])


#  From tests/test_function_templates_rest_meta.py, class TestFunctionTemplatesRestMeta:
  def test_pair_refused(self) -> None:
    """What names no pair, and no address, is refused before C++."""
    from cutienator.QtCore import QtMetaTypePrivate
    impl = QtMetaTypePrivate.QPairVariantInterfaceImpl
    held = (ctypes.c_int * 2)(7, -9)
    where = ctypes.c_void_p(ctypes.addressof(held))
    given = ctypes.c_int(0)
    for kinds in ((int, int, int), (int,), (1, 2), (object, int)):
      with self.assertRaises(TypeError):
        impl.getFirstImpl(where, given, kinds)
      with self.assertRaises(TypeError):
        impl.getSecondImpl(where, given, kinds)
    with self.assertRaises(DispatchException):
      impl.getFirstImpl(where, given, int)
    with self.assertRaises(DispatchException):
      impl.getSecondImpl(where, given)
    with self.assertRaises(ValueError):
      impl.getFirstImpl(None, given, (int, int))
    with self.assertRaises(ValueError):
      impl.getFirstImpl(ctypes.c_void_p(), given, (int, int))
    with self.assertRaises(ValueError):
      impl.getSecondImpl(where, None, (int, int))
    with self.assertRaises(TypeError):
      impl.getSecondImpl(where, b'1234', (int, int))
    self.assertEqual(given.value, 0)


#  From tests/test_function_templates_rest_opcua_serialbus.py, class TestFunctionTemplatesRestOpcuaSerialbus:
  def test_modbus_encode_and_decode_data(self) -> None:
    """Any number of numbers and lists of numbers, written as the data
    and read back, each of its own class."""
    from cutienator.cute import quint8, quint16
    from cutienator.QtCore import QList
    from cutienator.QtSerialBus import QModbusPdu
    pdu = QModbusPdu()
    self._orSkip(lambda: pdu.encodeData(quint16(100), quint8(2)))
    self.assertEqual(bytes(pdu.data()), b'\x00\x64\x02')
    self.assertEqual(pdu.dataSize(), 3)
    address, count = pdu.decodeData(quint16, quint8)
    self.assertEqual((address, count), (100, 2))
    self.assertIs(type(address), quint16)
    self.assertIs(type(count), quint8)
    self.assertEqual(pdu.decodeData(quint8, quint8, quint8, quint8),
                     (0, 100, 2, 0))
    self.assertEqual(pdu.decodeData(), ())
    pdu.encodeData(QList['quint16']([1, 65535]), quint8(255),
                   QList['quint8']([0, 7]), QList['quint8']())
    self.assertEqual(bytes(pdu.data()), bytes.fromhex('0001ffffff0007'))
    self.assertEqual(
        pdu.decodeData(quint16, quint16, quint8, quint8, quint8),
        (1, 65535, 255, 0, 7))
    pdu.encodeData()
    self.assertEqual(bytes(pdu.data()), b'')
    self.assertEqual(pdu.decodeData(quint16, quint8), (0, 0))
    pdu.encode(quint8(1), quint8(2))
    self.assertEqual(bytes(pdu.data()), b'\x01\x02')

    class Wide(quint16):
      """A class of the user's own, a quint16 all the same."""

    pdu.encodeData(Wide(300))
    self.assertEqual(bytes(pdu.data()), b'\x01\x2c')
    self.assertIs(type(pdu.decodeData(Wide)[0]), Wide)


#  From tests/test_function_templates_rest_opcua_serialbus.py, class TestFunctionTemplatesRestOpcuaSerialbus:
  def test_modbus_streams(self) -> None:
    """Qt's templates of one number or one list and a stream."""
    from cutienator.cute import quint8, quint16
    from cutienator.QtCore import QByteArray, QDataStream, QIODeviceBase
    from cutienator.QtCore import QList
    from cutienator.QtSerialBus import QModbusPdu
    pdu = QModbusPdu()
    self._orSkip(lambda: pdu.encodeData(quint8(9)))
    buffer = QByteArray()
    stream = QDataStream(buffer, QIODeviceBase.OpenModeFlag.WriteOnly)
    pdu.encode(stream, quint16(0x0102))
    pdu.encode(stream, QList['quint8']([3, 4]))
    pdu.encodeData(stream, quint8(5))
    del stream
    self.assertEqual(bytes(buffer), bytes.fromhex('0102030405'))
    self.assertEqual(bytes(pdu.data()), b'\x09')
    reader = QDataStream(buffer)
    self.assertEqual(pdu.decode(reader, quint16), 0x0102)
    self.assertEqual(pdu.decodeData(reader, quint8), 3)
    self.assertEqual(pdu.decode(reader, quint8), 4)
    found = pdu.decode(reader, quint8)
    self.assertEqual(found, 5)
    self.assertIs(type(found), quint8)
    self.assertEqual(pdu.decode(reader, quint16), 0)


#  From tests/test_function_templates_rest_opcua_serialbus.py, class TestFunctionTemplatesRestOpcuaSerialbus:
  def test_modbus_request_and_response(self) -> None:
    """A request and a response, as a program of Modbus makes them."""
    from cutienator.cute import quint8, quint16
    from cutienator.QtCore import QByteArray
    from cutienator.QtSerialBus import (QModbusPdu, QModbusRequest,
                                        QModbusResponse)
    code = QModbusPdu.FunctionCode.ReadHoldingRegisters
    request = QModbusRequest(code, QByteArray())
    self._orSkip(lambda: request.encodeData(quint16(0x6b), quint16(3)))
    self.assertEqual(bytes(request.data()), bytes.fromhex('006b0003'))
    self.assertTrue(request.isValid())
    self.assertEqual(request.decodeData(quint16, quint16), (0x6b, 3))
    response = QModbusResponse(code, QByteArray(bytes([4, 0, 10, 1, 2])))
    self.assertEqual(response.decodeData(quint8, quint16, quint16),
                     (4, 10, 258))


#  From tests/test_function_templates_rest_opcua_serialbus.py, class TestFunctionTemplatesRestOpcuaSerialbus:
  def test_modbus_refusals(self) -> None:
    """What Qt's 'static_assert' refuses is refused before C++, and the
    data stays as it was."""
    from cutienator.cute import qint16, quint8, quint16, quint32
    from cutienator.QtCore import QByteArray, QList
    from cutienator.QtSerialBus import QModbusPdu
    pdu = QModbusPdu()
    for wrong in ((5,), (quint16(1), 5), (True,), (2.5,), ([quint8(1)],),
                  (qint16(1),), (quint32(1),), (QList[int]([1]),),
                  (None,), ('a',), (quint16,), (QByteArray(b'a'), 1)):
      with self.assertRaises(TypeError):
        pdu.encodeData(*wrong)
      with self.assertRaises(TypeError):
        pdu.encode(*wrong)
    for wrong in ((quint16(1),), (int,), (bool,), (5,), (qint16,),
                  (quint16, None), ('quint8',)):
      with self.assertRaises(TypeError):
        pdu.decodeData(*wrong)
      with self.assertRaises(TypeError):
        pdu.decode(*wrong)
    self._orSkip(lambda: pdu.encodeData(quint8(7)))
    with self.assertRaises(TypeError):
      pdu.encodeData(quint8(1), 2)
    self.assertEqual(bytes(pdu.data()), b'\x07')


#  From tests/test_function_templates_rest_text_bytes.py, class TestFunctionTemplatesRestTextBytes:
  def test_bit_location(self) -> None:
    """The byte of a bit in place, and its mask."""
    import copy
    from cutienator.QtCore import QBitArray
    bits = QBitArray(10)
    bits.setBit(3)
    byte, mask = QBitArray.bitLocation(bits, 3)
    self.assertIsInstance(byte, ctypes.c_ubyte)
    self.assertEqual((byte.value, mask), (8, 8))
    self.assertTrue(byte.value & mask)
    #  As Qt's 'setBit' and 'clearBit' use it.
    byte, mask = QBitArray.bitLocation(bits, 9)
    self.assertEqual((byte.value, mask), (0, 2))
    byte.value |= mask
    self.assertTrue(bits.testBit(9))
    self.assertEqual(bits.count(True), 2)
    byte, mask = QBitArray.bitLocation(bits, 3)
    byte.value &= ~mask & 0xff
    self.assertFalse(bits.testBit(3))
    self.assertEqual(
        [QBitArray.bitLocation(bits, i)[1] for i in range(10)],
        [1, 2, 4, 8, 16, 32, 64, 128, 1, 2])
    #  The bytes are made the array's own first: a copy keeps its bits.
    other = copy.copy(bits)
    byte, mask = QBitArray.bitLocation(other, 0)
    byte.value |= mask
    self.assertTrue(other.testBit(0))
    self.assertFalse(bits.testBit(0))
    #  The byte holds its array.
    byte, mask = QBitArray.bitLocation(QBitArray(16, True), 8)
    gc.collect()
    self.assertEqual((byte.value, mask), (255, 1))
    for wrong in (10, -1, 2 ** 40):
      with self.assertRaises(IndexError):
        QBitArray.bitLocation(bits, wrong)
    with self.assertRaises(IndexError):
      QBitArray.bitLocation(QBitArray(), 0)
    with self.assertRaises(DispatchException):
      QBitArray.bitLocation(5, 0)
    with self.assertRaises(DispatchException):
      QBitArray.bitLocation(bits)


#  From tests/test_function_templates_rest_text_bytes.py, class TestFunctionTemplatesRestTextBytes:
  def test_decode(self) -> None:
    """Bytes of each form into text, as C++ takes Qt's result."""
    from cutienator.QtCore import QByteArray, QByteArrayView
    from cutienator.QtCore import QStringConverter, QStringDecoder
    decoder = QStringDecoder(QStringConverter.Encoding.Utf8)
    whole = 'h\u00e9\u20ac\U0001d11e'
    self.assertEqual(decoder.decode(whole.encode()), whole)
    self.assertEqual(decoder.decode(QByteArray(whole.encode())), whole)
    view = QByteArrayView.fromArray(whole.encode())
    self.assertEqual(decoder.decode(view), whole)
    self.assertEqual(decoder.decode(b''), '')
    self.assertEqual(decoder.decode(QByteArray()), '')
    self.assertEqual(decoder.decode(b'a\x00b'), 'a\x00b')
    #  The decoder keeps a letter cut short for the next call, as in C++.
    self.assertEqual(decoder.decode(b'a\xe2\x82'), 'a')
    self.assertEqual(decoder.decode(b'\xacb'), '\u20acb')
    utf16 = QStringDecoder(QStringConverter.Encoding.Utf16LE)
    self.assertEqual(utf16.decode('h\u00e9'.encode('utf-16-le')), 'h\u00e9')
    latin1 = QStringDecoder(QStringConverter.Encoding.Latin1)
    self.assertEqual(latin1.decode(b'\xe9t\xe9'), '\u00e9t\u00e9')
    #  A decoder of no encoding gives no text, as Qt has it.
    unknown = QStringDecoder('no-such-encoding')
    self.assertFalse(unknown.isValid())
    self.assertEqual(unknown.decode(b'abc'), '')
    with self.assertRaises(TypeError):
      decoder.decode('abc')
    for wrong in (5, None, 2.5, [97]):
      with self.assertRaises(DispatchException):
        decoder.decode(wrong)
    with self.assertRaises(DispatchException):
      decoder.decode()


#  From tests/test_function_templates_rest_text_bytes.py, class TestFunctionTemplatesRestTextBytes:
  def test_encode(self) -> None:
    """Text into bytes, as C++ takes Qt's result."""
    from cutienator.QtCore import QByteArray, QStringConverter
    from cutienator.QtCore import QStringDecoder, QStringEncoder
    encoder = QStringEncoder(QStringConverter.Encoding.Utf8)
    whole = 'h\u00e9\u20ac\U0001d11e'
    made = encoder.encode(whole)
    self.assertIsInstance(made, QByteArray)
    self.assertEqual(bytes(made), whole.encode())
    self.assertEqual(bytes(encoder.encode('')), b'')
    self.assertEqual(bytes(encoder.encode('a\x00b')), b'a\x00b')
    latin1 = QStringEncoder(QStringConverter.Encoding.Latin1)
    self.assertEqual(bytes(latin1.encode('\u00e9t\u00e9')), b'\xe9t\xe9')
    utf16 = QStringEncoder(QStringConverter.Encoding.Utf16LE)
    self.assertEqual(bytes(utf16.encode('a')), b'a\x00')
    decoder = QStringDecoder(QStringConverter.Encoding.Utf8)
    self.assertEqual(decoder.decode(encoder.encode(whole)), whole)
    for wrong in (b'abc', bytearray(b'abc')):
      with self.assertRaises(TypeError):
        encoder.encode(wrong)
    for wrong in (5, None, 2.5):
      with self.assertRaises(DispatchException):
        encoder.encode(wrong)
    with self.assertRaises(DispatchException):
      encoder.encode()


#  From tests/test_function_templates_rest_text_views.py, class TestFunctionTemplatesRestTextViews:
  def test_any_view_of_an_array(self) -> None:
    """The letters of a str make a view of UTF-16, bytes one of UTF-8,
    and the size is the length of what is given."""
    from cutienator.QtCore import QAnyStringView
    text = 'hællo \U0001F600'
    wide = QAnyStringView.fromArray(text)
    self.assertIsInstance(wide, QAnyStringView)
    self.assertTrue(wide.isUtf16())
    #  The last letter takes two letters of two bytes.
    self.assertEqual(wide.size(), 8)
    self.assertEqual(wide.toString(), text)
    narrow = QAnyStringView.fromArray('hællo'.encode())
    self.assertTrue(narrow.isUtf8())
    self.assertEqual(narrow.size(), 6)
    self.assertEqual(narrow.toString(), 'hællo')
    #  No letter ends the count, and nothing is counted in.
    inner = QAnyStringView.fromArray('a\x00b')
    self.assertEqual(inner.size(), 3)
    self.assertEqual(inner.toString(), 'a\x00b')
    for empty in ('', b'', bytearray(), [], ()):
      view = QAnyStringView.fromArray(empty)
      self.assertEqual(view.size(), 0)
      self.assertEqual(view.toString(), '')
    self.assertTrue(QAnyStringView.fromArray('').isUtf16())
    self.assertTrue(QAnyStringView.fromArray(b'').isUtf8())


#  From tests/test_function_templates_rest_text_views.py, class TestFunctionTemplatesRestTextViews:
  def test_rows_read_where_they_are(self) -> None:
    """A row of letters with the buffer protocol is the array itself: a
    change of it shows in the view, and Python lets no one change its
    size meanwhile."""
    from cutienator.QtCore import QAnyStringView, QStringView
    octets = bytearray(b'abc')
    view = QAnyStringView.fromArray(octets)
    self.assertTrue(view.isUtf8())
    octets[0] = ord('X')
    self.assertEqual(view.toString(), 'Xbc')
    with self.assertRaises(BufferError):
      octets.extend(b'more')
    del view
    gc.collect()
    octets.extend(b'more')
    self.assertEqual(bytes(octets), b'Xbcmore')
    shorts = array.array('H', [72, 105])
    wide = QAnyStringView.fromArray(shorts)
    self.assertTrue(wide.isUtf16())
    self.assertEqual(wide.size(), 2)
    shorts[0] = 74
    self.assertEqual(wide.toString(), 'Ji')
    self.assertEqual(QStringView.fromArray(shorts).toString(), 'Ji')
    made = (ctypes.c_ushort * 3)(79, 75, 33)
    self.assertEqual(QAnyStringView.fromArray(made).toString(), 'OK!')
    self.assertEqual(QStringView.fromArray(made).size(), 3)
    chars = (ctypes.c_char * 2)(b'o', b'k')
    narrow = QAnyStringView.fromArray(chars)
    self.assertTrue(narrow.isUtf8())
    self.assertEqual(narrow.toString(), 'ok')
    self.assertEqual(
        QAnyStringView.fromArray(array.array('B', [111, 107])).toString(),
        'ok')
    #  Memory that cannot be written: bytes where they are, a copy else.
    self.assertEqual(
        QAnyStringView.fromArray(memoryview(b'abcd')).toString(), 'abcd')
    cast = memoryview(b'a\x00b\x00').cast('H')
    self.assertEqual(len(QAnyStringView.fromArray(cast).toString()), 2)


#  From tests/test_function_templates_rest_text_views.py, class TestFunctionTemplatesRestTextViews:
  def test_one_letter(self) -> None:
    """A letter of two bytes makes a view of UTF-16, one of one byte a
    view of Latin-1; the type is that of the letter."""
    from cutienator.cute import qint16, quint8, quint16, quint32
    from cutienator.QtCore import QAnyStringView, QChar, QLatin1Char
    letter = QChar(0xa9, 0x03)
    wide = QAnyStringView.fromCharInternal(letter)
    self.assertTrue(wide.isUtf16())
    self.assertEqual(wide.size(), 1)
    self.assertEqual(wide.toString(), 'Ω')
    #  The view reads the QChar itself.
    self.assertEqual(wide.data(), letter.uglySide.getAddress())
    sized = QAnyStringView.fromCharInternal(quint16(0x3a9))
    self.assertTrue(sized.isUtf16())
    self.assertEqual(sized.toString(), 'Ω')
    narrow = QAnyStringView.fromCharInternal(quint8(0xe6))
    self.assertTrue(narrow.isLatin1())
    self.assertEqual(narrow.size(), 1)
    self.assertEqual(narrow.charSize(), 1)
    self.assertEqual(narrow.toString(), 'æ')
    latin = QAnyStringView.fromCharInternal(QLatin1Char('æ'))
    self.assertTrue(latin.isLatin1())
    self.assertEqual(latin.toString(), 'æ')
    for refused in ('a', b'a', 65, True, None, qint16(65), quint32(65)):
      with self.assertRaises(TypeError):
        QAnyStringView.fromCharInternal(refused)


#  From tests/test_function_templates_rest_text_views.py, class TestFunctionTemplatesRestTextViews:
  def test_visit_by_the_tag(self) -> None:
    """The function is called once, with the view its tag says."""
    from cutienator.cute import quint8
    from cutienator.QtCore import QAnyStringView, QByteArray, QLatin1String
    seen = []

    def visitor(that: Any) -> str:
      """Notes what it was handed, and gives the name of its class."""
      seen.append(that)
      return type(that).__name__

    wide = QAnyStringView.fromArray('hællo')
    self.assertEqual(wide.visit(visitor), 'str')
    self.assertEqual(seen.pop(), 'hællo')
    narrow = QAnyStringView.fromArray('hællo'.encode())
    self.assertEqual(narrow.visit(visitor), 'bytes')
    self.assertEqual(seen.pop(), 'hællo'.encode())
    octets = QByteArray(b'l\xe6tin')
    source = QLatin1String(octets)
    latin = QAnyStringView(source)
    self.assertTrue(latin.isLatin1())
    self.assertEqual(latin.visit(visitor), 'QLatin1String')
    handed = seen.pop()
    self.assertIsInstance(handed, QLatin1String)
    self.assertEqual(handed.size(), 5)
    self.assertEqual(handed.toString(), 'lætin')
    self.assertEqual(seen, [])
    #  A view of nothing is one of UTF-8, as Qt has it.
    self.assertEqual(QAnyStringView().visit(visitor), 'bytes')
    self.assertEqual(seen.pop(), b'')
    #  What the function gives is given, whatever it is.
    self.assertEqual(wide.visit(len), 5)
    self.assertIsNone(wide.visit(lambda that: None))
    #  A QLatin1String handed out keeps the view, and so its letter.
    kept = QAnyStringView.fromCharInternal(quint8(0xe6)).visit(
        lambda that: that)
    held = self._churn()
    self.assertEqual(kept.toString(), 'æ')
    self.assertEqual(len(held), 128)


#  From tests/test_function_templates_rest_text_views.py, class TestFunctionTemplatesRestTextViews:
  def test_visit_raises_and_refuses(self) -> None:
    """What the function raises is raised by 'visit'; what cannot be
    called is refused."""
    from cutienator.QtCore import QAnyStringView
    from worktoy.waitaminute import TypeException
    view = QAnyStringView.fromArray('abc')

    def raising(that: Any) -> None:
      """Raises, naming what it was handed."""
      raise KeyError(that)

    with self.assertRaises(KeyError) as caught:
      view.visit(raising)
    self.assertEqual(caught.exception.args, ('abc',))
    for refused in (5, None, 'text'):
      with self.assertRaises(TypeException):
        view.visit(refused)
    with self.assertRaises(TypeError):
      view.visit()


#  From tests/test_function_templates_rest_text_views.py, class TestFunctionTemplatesRestTextViews:
  def test_arg_takes_each_form(self) -> None:
    """Each argument by the rule of its own type: what C++ makes a
    QAnyStringView of unasked."""
    from cutienator.cute import qint16, quint8, quint16
    from cutienator.QtCore import (QAnyStringView, QByteArray,
                                   QByteArrayView, QChar, QLatin1Char,
                                   QLatin1String, QString, QStringView)
    view = QStringView.fromArray('[%1]')
    self._orSkip(lambda: view.arg('probe'))
    octets = QByteArray(b'l\xe6t')
    latin = QLatin1String(octets)
    forms = (
        ('sæ\U0001F600', '[sæ\U0001F600]'),
        ('', '[]'),
        ('hæ'.encode(), '[hæ]'),
        (bytearray(b'row'), '[row]'),
        (b'a\x00b', '[a\x00b]'),
        #  Bytes are read as UTF-8, and these are none.
        (b'\xe6', '[�]'),
        (QByteArray(b'qba'), '[qba]'),
        (latin, '[læt]'),
        (QStringView.fromArray('qsv'), '[qsv]'),
        (QAnyStringView.fromArray('wide'), '[wide]'),
        (QAnyStringView.fromArray(b'narrow'), '[narrow]'),
        (QAnyStringView(latin), '[læt]'),
        (QString('qstr'), '[qstr]'),
        (QByteArrayView(), '[]'),
        (QChar(0xa9, 0x03), '[Ω]'),
        (QLatin1Char('æ'), '[æ]'),
        (QChar.SpecialCharacter.Nbsp, '[ ]'),
        (quint16(0x3a9), '[Ω]'),
        (qint16(65), '[A]'),
        (qint16(-1), '[￿]'),
        (quint8(0xe6), '[æ]'),
        #  C++'s 'nullptr', the view of nothing.
        (None, '[]'),
    )
    for given, expected in forms:
      self.assertEqual(view.arg(given), expected)
    #  One object given twice is read twice.
    twice = QAnyStringView.fromArray('same')
    self.assertEqual(
        QStringView.fromArray('%1-%2').arg(twice, twice), 'same-same')
    mixed = QLatin1String('%1 %2 %3').arg('a', b'b', QChar(0x63, 0))
    self.assertEqual(mixed, 'a b c')


#  From tests/test_function_templates_type_at_call.py, class TestFunctionTemplatesTypeAtCall:
  def test_the_result_store(self) -> None:
    """A result in, read through an iterator, canceled ones, all
    cleared."""
    from cutienator.QtCore import QMetaType, QtPrivate
    store = QtPrivate.ResultStoreBase()
    number = ctypes.c_int(41)
    made = QMetaType.fromType(int).create(ctypes.addressof(number))
    store.addResult(0, made)
    first = self._orSkip(lambda: store.resultAt(0).value(int))
    self.assertEqual(first, 41)
    self.assertEqual(store.resultAt(0).pointer(int).value, 41)
    store.addCanceledResults(1, 2, int)
    self._orSkip(lambda: store.clear(int))
    self.assertEqual(store.count(), 0)


#  From tests/test_function_templates_type_at_call.py, class TestFunctionTemplatesTypeAtCall:
  def test_javascript_values(self) -> None:
    """QJSEngine's readers, as Qt's qjsvalue_cast and fromVariant."""
    from cutienator.QtCore import QObject, QVariant
    from cutienator.QtQml import QJSEngine, QJSPrimitiveValue
    engine = QJSEngine()
    self.assertEqual(engine.fromScriptValue(engine.evaluate('6*7'), int), 42)
    self.assertEqual(
        engine.fromScriptValue(engine.evaluate('"a"+"b"'), str), 'ab')
    self.assertIs(
        engine.fromScriptValue(engine.newQObject(engine), QObject), engine)
    self.assertEqual(engine.fromVariant(QVariant(3.7), int), 3)
    self.assertEqual(engine.fromVariant(QVariant(3), float), 3.0)
    primitive = QJSPrimitiveValue(2.9)
    self.assertEqual(engine.fromPrimitiveValue(primitive, int), 2)
    self.assertIsNone(engine.fromPrimitiveValue(primitive, QObject))


#  From tests/test_function_templates_type_at_call.py, class TestFunctionTemplatesTypeAtCall:
  def test_javascript_operators(self) -> None:
    """The four structs of operators, and 'to'."""
    from cutienator.QtQml import QJSPrimitiveValue as P
    added = self._orSkip(lambda: P.operate(P(2), P(3), P.AddOperators))
    self.assertEqual(added.toInteger(), 5)
    self.assertEqual(
        P.operate(P('a'), P(3), P.AddOperators).toString(), 'a3')
    self.assertEqual(P.operate(P(7), P(2), P.DivOperators).toDouble(), 3.5)
    big = P.operateOnIntegers(P(2 ** 30), P(4), P.MulOperators, int, int)
    self.assertEqual(big.type(), P.Type.Double)
    with self.assertRaises(TypeError):
      P.operate(P(1), P(1), object)
    with self.assertRaises(TypeError):
      P.operateOnIntegers(P(1), P(1), P.AddOperators, float, int)
    self.assertEqual(P(12).to(P.Type.String).toString(), '12')
    self.assertEqual(P('7').to(P.Type.Integer).toInteger(), 7)
    self.assertEqual(P(1).to(P.Type.Null).type(), P.Type.Null)


#  From tests/test_function_templates_type_at_call.py, class TestFunctionTemplatesTypeAtCall:
  def test_qml_singletons_and_records(self) -> None:
    """A singleton by number, a permission held, a record's type."""
    from cutienator.QtCore import QCameraPermission, QFileInfo, QObject
    from cutienator.QtCore import QPermission
    from cutienator.QtQml import QQmlEngine
    qml = QQmlEngine()
    self.assertIsNone(qml.singletonInstance(-1, QObject))
    with self.assertRaises(TypeError):
      qml.singletonInstance(-1, QFileInfo)
    self.assertIsNone(self._orSkip(
        lambda: QPermission().value(QCameraPermission)))
    from cutienator.QtNfc import QNdefNfcTextRecord, QNdefNfcUriRecord
    text = QNdefNfcTextRecord()
    self.assertTrue(text.isRecordType(QNdefNfcTextRecord))
    self.assertFalse(text.isRecordType(QNdefNfcUriRecord))


#  From tests/test_function_templates_type_at_call.py, class TestFunctionTemplatesTypeAtCall:
  def test_wayland_roles_by_name(self) -> None:
    """A role Qt's Wayland code never gives is refused before C++."""
    from cutienator.QtGui import QNativeInterface
    window = QNativeInterface.Private.QWaylandWindow
    holder = type('Holder', (), {
        '__surface_roles__': window.__surface_roles__})()
    with self.assertRaises(ValueError):
      window.surfaceRole(holder, 'nope')


#  From tests/test_function_templates_whole_numbers.py, class TestFunctionTemplatesWholeNumbers:
  def test_arg_of_whole_numbers(self) -> None:
    """Qt writes an int and a bool by the template of each, a sized
    number with a sign or without one."""
    from cutienator.cute import qint16, qint64, quint8, quint64
    from cutienator.QtCore import QChar, QString
    text = QString('<%1>')
    self.assertEqual(self._orSkip(lambda: text.arg(5)), '<5>')
    self.assertEqual(text.arg(-5, 6), '<    -5>')
    self.assertEqual(text.arg(255, 0, 16), '<ff>')
    self.assertEqual(text.arg(7, 4, 10, QChar(48, 0)), '<0007>')
    self.assertEqual(text.arg(True), '<1>')
    self.assertEqual(text.arg(False, 3), '<  0>')
    self.assertEqual(text.arg(quint8(255), 0, 2), '<11111111>')
    self.assertEqual(text.arg(qint16(-1)), '<-1>')
    self.assertEqual(text.arg(qint64(-2 ** 63)), '<-9223372036854775808>')
    self.assertEqual(text.arg(quint64(2 ** 64 - 1), 0, 16),
                     '<ffffffffffffffff>')
    #  An int C++'s 'int' cannot hold is the wider number with a sign.
    self.assertEqual(text.arg(5000000000), '<5000000000>')
    self.assertEqual(text.arg(-2 ** 63), '<-9223372036854775808>')
    with self.assertRaises(OverflowError):
      text.arg(2 ** 63)
    self.assertEqual(QString(QString('%1 of %2').arg(3)).arg(9), '3 of 9')
    self.assertEqual(text.arg(35, 0, 36), '<z>')
    #  Qt asks for a base from 2 to 36: with 0 or 1 it ends the program.
    for base in (0, 1, True, 37, -1):
      with self.assertRaises(ValueError):
        text.arg(255, 0, base)
    #  A complex number is no whole number of C++, a whole one too.
    with self.assertRaises(TypeError):
      text.arg(3 + 0j)


#  From tests/test_function_templates_whole_numbers.py, class TestFunctionTemplatesWholeNumbers:
  def test_encode_type(self) -> None:
    """The number of a view of the text, as Qt itself keeps it."""
    from cutienator.QtCore import QAnyStringView, QByteArray
    encode = QAnyStringView.encodeType
    ofText = self._orSkip(lambda: QAnyStringView('héllo').m_size)
    self.assertEqual(encode('héllo', 5), ofText)
    held = QByteArray(b'hello!')
    self.assertEqual(encode(b'hello!', 6), QAnyStringView(held).m_size)
    self.assertEqual(encode('', 0), QAnyStringView('').m_size)
    #  A view Qt makes of the number reads the size and the tag back.
    letters = 'wide'.encode('utf-16-le')
    view = QAnyStringView(letters, 4, encode('wide', 4))
    self.assertEqual((view.size(), view.isUtf16()), (4, True))
    self.assertEqual(view.toString(), 'wide')
    view = QAnyStringView(b'ab\x00cd', 5, encode(b'ab\x00cd', 5))
    self.assertEqual((view.size(), view.isUtf8()), (5, True))
    for size in (-1, 2 ** 63):
      with self.assertRaises(ValueError):
        encode('abc', size)
    #  The type is that of the text as it is given, also where the size
    #  is one worktoy has to convert.
    self.assertEqual(encode('wide', 4.0), encode('wide', 4))
    self.assertEqual(encode(b'wide', 4.0), encode(b'wide', 4))
    self.assertEqual(encode(bytearray(b'wide'), 4), encode(b'wide', 4))
    for given in (None, 5, held):
      with self.assertRaises(TypeError):
        encode(given, 1)


#  From tests/test_function_templates_whole_numbers.py, class TestFunctionTemplatesWholeNumbers:
  def test_is_null(self) -> None:
    """The id that stands for nothing, in each of Qt's four enums."""
    from cutienator.QtQuick3D import QQuick3DExtensionHelpers
    from cutienator.QtQuick3DUtils import QSSGCameraId, QSSGExtensionId
    from cutienator.QtQuick3DUtils import QSSGNodeId, QSSGResourceId
    isNull = QQuick3DExtensionHelpers.isNull
    self.assertTrue(self._orSkip(lambda: isNull(QSSGNodeId.Invalid)))
    for cls in (QSSGNodeId, QSSGResourceId, QSSGCameraId, QSSGExtensionId):
      self.assertTrue(isNull(cls.Invalid))
      self.assertTrue(isNull(cls(0)))
      self.assertFalse(isNull(cls(5)))
      self.assertFalse(isNull(cls(2 ** 64 - 1)))
      #  A number 64 bits do not hold is not cut to fit, which would make
      #  'Invalid' of this one.
      with self.assertRaises(OverflowError):
        isNull(cls(2 ** 64))


#  From tests/test_ledger_by_hand_conv_numbers.py, class TestLedgerByHandConvNumbers:
  def test_q_hash_seed_int(self) -> None:
    """A QHashSeed is its seed, a size_t, up to the largest one."""
    from cutienator.QtCore import QHashSeed
    self.assertEqual(int(QHashSeed(12)), 12)
    self.assertEqual(int(QHashSeed(0)), 0)
    self.assertEqual(operator.index(QHashSeed(99)), 99)
    largest = 2 ** 64 - 1 if sys.maxsize > 2 ** 32 else 2 ** 32 - 1
    self.assertEqual(int(QHashSeed(largest)), largest)
    self.assertEqual(int(QHashSeed(12)), QHashSeed(12).data)


#  From tests/test_ledger_by_hand_conv_text.py, class TestLedgerByHandConvText:
  def test_xml_string_view(self) -> None:
    """QStringView(x) views the letters of a QXmlString."""
    from cutienator.QtCore import QStringView, QtPrivate
    text = QtPrivate.QXmlString('xml text')
    view = QStringView(text)
    self.assertEqual(self._orSkip(view.size), 8)
    self.assertEqual(str(view), 'xml text')
    self.assertEqual(view.toString(), 'xml text')
    self.assertEqual(QStringView(QtPrivate.QXmlString()).size(), 0)


#  From tests/test_ledger_by_hand_conv_text.py, class TestLedgerByHandConvText:
  def test_xml_string_view_keeps(self) -> None:
    """The view keeps the QXmlString it reads."""
    import gc
    from cutienator.QtCore import QStringView, QtPrivate
    view = QStringView(QtPrivate.QXmlString('kept'))
    gc.collect()
    self.assertEqual(self._orSkip(view.toString), 'kept')


#  From tests/test_ledger_by_hand_conv_text.py, class TestLedgerByHandConvText:
  def test_xml_string_implicit(self) -> None:
    """Where a QStringView is taken, a QXmlString makes one, as in C++."""
    from cutienator.cute._cute_space import CuteSpace
    from cutienator.QtCore import QStringView, QtPrivate
    text = QtPrivate.QXmlString('implicit')
    made, isNew = CuteSpace._fitImplicit(QStringView, text)
    self.assertIsInstance(made, QStringView)
    self.assertTrue(isNew)
    self.assertEqual(self._orSkip(made.toString), 'implicit')


#  From tests/test_ledger_by_hand_conv_text.py, class TestLedgerByHandConvText:
  def test_xml_string_where_str_is_taken(self) -> None:
    """Where Qt takes a QStringView a cute function takes a str and
    refuses a QXmlString; 'str(QStringView(x))' is the text to give."""
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtCore import QString, QStringView, QtPrivate
    text = QtPrivate.QXmlString('xml')
    with self.assertRaises(DispatchException):
      QString('xml text').startsWith(text)
    given = self._orSkip(lambda: str(QStringView(text)))
    self.assertTrue(QString('xml text').startsWith(given))


#  From tests/test_ledger_by_hand_conv_text.py, class TestLedgerByHandConvText:
  def test_string_ref_any_string_view(self) -> None:
    """QAnyStringView(ref) views the letters, as UTF-16."""
    from cutienator.QtCore import QAnyStringView
    string, ref = self._stringRef('h\xe9llo world', 0, 5)
    view = QAnyStringView(ref)
    self.assertEqual(self._orSkip(view.toString), 'h\xe9llo')
    self.assertEqual(view.size(), 5)
    self.assertTrue(view.isUtf16())
    self.assertEqual(view.visit(lambda letters: letters), 'h\xe9llo')
    self.assertTrue(QAnyStringView(type(ref)()).isNull())


#  From tests/test_ledger_by_hand_mixed_1.py, class TestLedgerByHandMixed1Core:
  def test_sort_hits(self) -> None:
    """'sortHits' sorts a Python list of hits in place, nearest first, by
    Qt's code, and leaves the hits it was given as they were."""
    from cutienator.Qt3DRender import Qt3DRender
    utils = Qt3DRender.Render.PickingUtils
    gatherer = utils.AbstractCollisionGathererFunctor
    far = self._orSkip(lambda: self._hit(3.0))
    hits = [far, self._hit(1.0), self._hit(2.0), self._hit(0.5)]
    self.assertIsNone(self._orSkip(lambda: gatherer.sortHits(hits)))
    self.assertEqual([hit.m_distance for hit in hits], [0.5, 1.0, 2.0, 3.0])
    self.assertEqual(far.m_distance, 3.0)
    empty = []
    gatherer.sortHits(empty)
    self.assertEqual(empty, [])
    with self.assertRaises(TypeException):
      gatherer.sortHits((self._hit(1.0),))
    kept = [self._hit(2.0), 7]
    with self.assertRaises(TypeException):
      gatherer.sortHits(kept)
    self.assertEqual(kept[1], 7)


#  From tests/test_ledger_by_hand_mixed_1.py, class TestLedgerByHandMixed1Core:
  def test_pick(self) -> None:
    """'pick' gives the hit of the ray of a gatherer on the bounding
    sphere of an entity as a list, none where the ray misses, and refuses
    None."""
    from cutienator.QtGui import QVector3D
    from cutienator.Qt3DCore import Qt3DCore
    from cutienator.Qt3DRender import Qt3DRender
    render = Qt3DRender.Render
    gatherer = self._orSkip(
        lambda: render.PickingUtils.EntityCollisionGathererFunctor())
    self._orSkip(lambda: setattr(
        gatherer, 'm_ray', Qt3DRender.RayCasting.QRay3D(
            QVector3D(0.0, 0.0, -10.0), QVector3D(0.0, 0.0, 1.0), 100.0)))
    managers = render.NodeManagers()
    entity = render.Entity()
    entity.setNodeManagers(managers)
    #  Enabled before, so that the first synchronisation marks nothing
    #  dirty: there is no renderer to tell.
    entity.setEnabled(True)
    front = Qt3DCore.QEntity()
    entity.syncFromFrontEnd(front, True)
    sphere = entity.worldBoundingVolume()
    sphere.setCenter(QVector3D(0.0, 0.0, 0.0))
    sphere.setRadius(1.0)
    hits = self._orSkip(lambda: gatherer.pick(entity))
    self.assertIsInstance(hits, list)
    self.assertEqual(len(hits), 1)
    self.assertAlmostEqual(hits[0].m_distance, 9.0)
    hitType = Qt3DRender.RayCasting.QCollisionQueryResult.Hit.HitType
    self.assertIs(hits[0].m_type, hitType.Entity)
    sphere.setCenter(QVector3D(5.0, 5.0, 0.0))
    self.assertEqual(gatherer.pick(entity), [])
    triangles = render.PickingUtils.TriangleCollisionGathererFunctor()
    self.assertEqual(triangles.pick(entity), [])
    with self.assertRaises(TypeException):
      gatherer.pick(None)
    with self.assertRaises(TypeException):
      gatherer.pick(front)


#  From tests/test_ledger_by_hand_mixed_3.py, class TestLedgerByHandMixed3:
  def test_generated_shaders_baked(self) -> None:
    """The pairs given are the shaders the baker makes, and no others."""
    from cutienator.QtGui import QShader, QShaderVersion
    baker = self._baker()
    self._orSkip(lambda: baker.setGeneratedShaders([
        (QShader.Source.SpirvShader, QShaderVersion(100)),
        (QShader.Source.GlslShader, 330),
        [QShader.Source.GlslShader, QShaderVersion(
            100, QShaderVersion.Flag.GlslEs)],
    ]))
    shader = baker.bake()
    self.assertEqual(baker.errorMessage(), '')
    self.assertTrue(shader.isValid())
    found = sorted(
        (key.source().value, key.sourceVersion().version(),
         key.sourceVersion().flags().value)
        for key in shader.availableShaders())
    spirv = QShader.Source.SpirvShader.value
    glsl = QShader.Source.GlslShader.value
    glslEs = QShaderVersion.Flag.GlslEs.value
    self.assertEqual(found, sorted([
        (spirv, 100, 0), (glsl, 330, 0), (glsl, 100, glslEs)]))


#  From tests/test_ledger_by_hand_mixed_3.py, class TestLedgerByHandMixed3:
  def test_generated_shaders_empty(self) -> None:
    """An empty list is taken, as in C++: the baker then makes nothing."""
    baker = self._baker()
    self._orSkip(lambda: baker.setGeneratedShaders(()))
    shader = baker.bake()
    self.assertEqual(len(shader.availableShaders()), 0)


#  From tests/test_ledger_by_hand_mixed_3.py, class TestLedgerByHandMixed3:
  def test_generated_shaders_refused(self) -> None:
    """What C++ takes for no list of pairs is refused before C++."""
    from cutienator.QtGui import QShader, QShaderVersion
    baker = self._baker()
    spirv = QShader.Source.SpirvShader
    for wrong in (
        5, None, ['ab'], [(spirv,)], [(spirv, 100, 1)], [(0, 100)],
        [(QShader.Stage.VertexStage, 100)], [(spirv, True)],
        [(spirv, 1.5)], [(spirv, '100')]):
      with self.assertRaises(TypeError):
        baker.setGeneratedShaders(wrong)
    with self.assertRaises(OverflowError):
      baker.setGeneratedShaders([(spirv, 2 ** 31)])
    with self.assertRaises(OverflowError):
      baker.setGeneratedShaders([(spirv, -2 ** 31 - 1)])
    #  Refused before C++: the call before still holds, and bakes.
    self._orSkip(lambda: baker.setGeneratedShaders(
        [(spirv, QShaderVersion(100))]))
    with self.assertRaises(TypeError):
      baker.setGeneratedShaders([(spirv, 100), (spirv, None)])
    keys = list(baker.bake().availableShaders())
    self.assertEqual(len(keys), 1)
    self.assertEqual(keys[0].source(), spirv)


#  From tests/test_ledger_by_hand_qtcore_1.py, class TestLedgerByHandQtcore1:
  def test_notify_observer_helper(self) -> None:
    """With no observer Qt evaluates nothing and keeps what was given."""
    from cutienator.QtCore import QPropertyBindingPrivatePtr
    from cutienator.QtCore import QPropertyObserverPointer, QtPrivate
    data = QtPrivate.QPropertyBindingData()
    observer = QPropertyObserverPointer()
    Result = QtPrivate.QPropertyBindingData.NotificationResult
    result, left = self._orSkip(
        lambda: data.notifyObserver_helper(None, None, observer, []))
    self.assertIs(result, Result.Evaluated)
    self.assertEqual(left, [])
    given = (QPropertyBindingPrivatePtr(), QPropertyBindingPrivatePtr())
    result, left = data.notifyObserver_helper(None, None, observer, given)
    self.assertIs(result, Result.Evaluated)
    self.assertEqual(len(left), 2)
    for one in left:
      self.assertIsInstance(one, QPropertyBindingPrivatePtr)
      self.assertFalse(one)


#  From tests/test_ledger_by_hand_qtcore_1.py, class TestLedgerByHandQtcore1:
  def test_notify_observer_helper_refused(self) -> None:
    """What is no iterable of QPropertyBindingPrivatePtr is refused."""
    from cutienator.QtCore import QPropertyObserverPointer, QtPrivate
    data = QtPrivate.QPropertyBindingData()
    observer = QPropertyObserverPointer()
    for bad in (5, [3], [None]):
      with self.assertRaises(TypeException):
        data.notifyObserver_helper(None, None, observer, bad)


#  From tests/test_ledger_by_hand_qtcore_3.py, class TestLedgerByHandQtCore3:
  def test_unwrap_impl_says_why(self) -> None:
    """'unwrapImpl' stays out, and says why."""
    from cutienator.QtCore import QtPrivate
    with self.assertRaises(NotImplementedError) as raised:
      QtPrivate.UnwrapHandler.unwrapImpl()
    self.assertIn('QFuture of a QFuture', str(raised.exception))


#  From tests/test_ledger_by_hand_qtgui_1.py, class TestLedgerByHandQtGui1:
  def test_shader_binding_map(self) -> None:
    """The map set comes back as a dict of tuples, edge numbers of Qt's
    'int' included; removed, it is empty."""
    self._needs(
        'ritual_cute_shader_native_resource_binding_map',
        'ritual_cute_shader_set_resource_binding_map')
    from cutienator.QtGui import QShader
    shader, key = QShader(), self._shaderKey()
    self.assertEqual(shader.nativeResourceBindingMap(key), {})
    shader.setResourceBindingMap(key, {3: (4, 5), 0: [1, -1]})
    found = shader.nativeResourceBindingMap(key)
    self.assertEqual(found, {0: (1, -1), 3: (4, 5)})
    self.assertEqual([*found], [0, 3])
    shader.setResourceBindingMap(
        key, {-2 ** 31: (2 ** 31 - 1, 0), 2 ** 31 - 1: (-2 ** 31, -1)})
    self.assertEqual(
        shader.nativeResourceBindingMap(key),
        {-2 ** 31: (2 ** 31 - 1, 0), 2 ** 31 - 1: (-2 ** 31, -1)})
    #  Another key has no map.
    from cutienator.QtGui import QShaderKey, QShaderVersion
    other = QShaderKey(QShader.Source.GlslShader, QShaderVersion(330))
    self.assertEqual(shader.nativeResourceBindingMap(other), {})
    shader.removeResourceBindingMap(key)
    self.assertEqual(shader.nativeResourceBindingMap(key), {})


#  From tests/test_ledger_by_hand_qtgui_1.py, class TestLedgerByHandQtGui1:
  def test_shader_binding_map_refused(self) -> None:
    """What Qt's 'int' does not hold, and what is no map of pairs, is
    refused before C++."""
    from cutienator.QtGui import QShader
    shader, key = QShader(), self._shaderKey()
    with self.assertRaises(TypeException):
      shader.setResourceBindingMap(key, [(0, (1, 2))])
    with self.assertRaises(TypeException):
      shader.setResourceBindingMap('key', {0: (1, 2)})
    for bad in ({0: (1,)}, {0: 'ab'}, {0: 7}, {True: (1, 2)},
                {0: (1.0, 2)}, {'0': (1, 2)}):
      with self.assertRaises(TypeError):
        shader.setResourceBindingMap(key, bad)
    for bad in ({0: (2 ** 31, 0)}, {-2 ** 31 - 1: (0, 0)}):
      with self.assertRaises(OverflowError):
        shader.setResourceBindingMap(key, bad)


#  From tests/test_ledger_by_hand_qtgui_1.py, class TestLedgerByHandQtGui1:
  def test_shader_sampler_mapping_list(self) -> None:
    """The list set, of Python or cute, comes back as the cute list,
    each element a copy."""
    self._needs(
        'ritual_cute_list_make_SeparateToCombinedImageSamplerMapping',
        'ritual_cute_list_size_SeparateToCombinedImageSamplerMapping')
    from cutienator.QtCore import QList
    from cutienator.QtGui import QShader
    kind = QList[QShader.SeparateToCombinedImageSamplerMapping]
    shader, key = QShader(), self._shaderKey()
    empty = shader.separateToCombinedImageSamplerMappingList(key)
    self.assertIsInstance(empty, kind)
    self.assertEqual(len(empty), 0)
    shader.setSeparateToCombinedImageSamplerMappingList(
        key, [self._mapping(b'tex_samp', 1, 2),
              self._mapping(b'other', 3, -1)])
    found = shader.separateToCombinedImageSamplerMappingList(key)
    self.assertIsInstance(found, kind)
    self.assertEqual(len(found), 2)
    self.assertEqual(bytes(found[0].combinedSamplerName), b'tex_samp')
    self.assertEqual(
        [(one.textureBinding, one.samplerBinding) for one in found],
        [(1, 2), (3, -1)])
    shader.setSeparateToCombinedImageSamplerMappingList(
        key, kind([self._mapping(b'x', 7, 8)]))
    found = shader.separateToCombinedImageSamplerMappingList(key)
    self.assertEqual([one.textureBinding for one in found], [7])
    shader.removeSeparateToCombinedImageSamplerMappingList(key)
    self.assertEqual(
        len(shader.separateToCombinedImageSamplerMappingList(key)), 0)


#  From tests/test_ledger_by_hand_qtgui_1.py, class TestLedgerByHandQtGui1:
  def test_shader_sampler_mapping_list_refused(self) -> None:
    """What is no list of mappings, and a key that is no QShaderKey, are
    refused before C++."""
    from cutienator.QtGui import QShader
    shader, key = QShader(), self._shaderKey()
    for bad in (5, [1], [None], 'ab'):
      with self.assertRaises(TypeException):
        shader.setSeparateToCombinedImageSamplerMappingList(key, bad)
    with self.assertRaises(TypeException):
      shader.setSeparateToCombinedImageSamplerMappingList(5, [])


#  From tests/test_stubs_by_hand_g04_qtcore.py, class TestStubsByHandG04QtCore:
  def test_skip_token(self) -> None:
    """The word and the spaces after it are skipped; a longer word or a
    missing one leaves the text as it is."""
    from cutienator.QtCore._qt_private__q_type_normalizer import (
      QTypeNormalizer)
    skip = QTypeNormalizer.skipToken
    self.assertEqual(skip('const  int', 'const'), (True, 'int'))
    self.assertEqual(skip('constant', 'const'), (False, 'constant'))
    self.assertEqual(skip('const', 'const'), (True, ''))
    self.assertEqual(skip('const*', 'const', True), (True, '*'))
    self.assertEqual(skip('int', 'const'), (False, 'int'))
    self.assertEqual(skip('', ''), (True, ''))
    self.assertEqual(skip('été x', 'été'), (True, 'x'))
    #  worktoy hands bytes on as the str they spell, as for every
    #  function of cutienator taking text.
    self.assertEqual(skip(b'const int', 'const'), (True, 'int'))
    with self.assertRaises(TypeError):
      skip('const', None)
    with self.assertRaises(TypeError):
      skip(5, 'const')


#  From tests/test_stubs_by_hand_g04_qtcore.py, class TestStubsByHandG04QtCore:
  def test_normalize_integer_types(self) -> None:
    """Qt's short names, counted in 'len' and 'last' of a normalizer
    with no output, and the rest of the text."""
    from cutienator.QtCore._qt_private__q_type_normalizer import (
      QTypeNormalizer)
    cases = {
      'unsigned long int *x': ('*x', 'ulong'),
      'unsigned long long': ('', 'qulonglong'),
      'signed char': ('', 'signed char'),
      'short int, y': (', y', 'short'),
      'unsigned': ('', 'uint'),
      'QString': ('QString', ''),
    }
    for text, (rest, short) in cases.items():
      normalizer = QTypeNormalizer()
      self.assertEqual(normalizer.normalizeIntegerTypes(text), rest)
      self.assertEqual(normalizer.len, len(short))
      if short:
        self.assertEqual(normalizer.last, short[-1])
    with self.assertRaises(TypeError):
      QTypeNormalizer().normalizeIntegerTypes(None)


#  From tests/test_stubs_by_hand_g04_qtcore.py, class TestStubsByHandG04QtCore:
  def test_skip_struct_and_namespace(self) -> None:
    """'struct', 'class' and 'enum' are skipped as words; Qt built in no
    namespace of its own skips none."""
    from cutienator.QtCore._qt_private__q_type_normalizer import (
      QTypeNormalizer)
    normalizer = QTypeNormalizer()
    self.assertEqual(normalizer.skipStructClassOrEnum('struct  Foo'), 'Foo')
    self.assertEqual(normalizer.skipStructClassOrEnum('class Bar'), 'Bar')
    self.assertEqual(normalizer.skipStructClassOrEnum('enum E'), 'E')
    self.assertEqual(
      normalizer.skipStructClassOrEnum('structure'), 'structure')
    self.assertEqual(normalizer.skipQtNamespace('Qt::X'), 'Qt::X')
    self.assertEqual(normalizer.len, 0)


#  From tests/test_stubs_by_hand_g05_qtcore.py, class TestStubsByHandG05QtCore:
  def test_inverted_inplace(self) -> None:
    """The bits turned over, as '~' gives them, and the array stays as
    it is."""
    from cutienator.QtCore import QBitArray
    bits = QBitArray(10)
    bits.setBit(1)
    bits.setBit(9)
    turned = bits.inverted_inplace()
    self.assertIsInstance(turned, QBitArray)
    self.assertEqual(turned.size(), 10)
    self.assertEqual(
        [turned.testBit(i) for i in range(10)],
        [True, False] + [True] * 7 + [False])
    self.assertTrue(turned == ~bits)
    self.assertEqual(bits.count(True), 2)
    self.assertTrue(bits.testBit(1))
    self.assertEqual(QBitArray().inverted_inplace().size(), 0)
    full = QBitArray(13, True)
    self.assertEqual(full.inverted_inplace().count(True), 0)
    self.assertEqual(full.count(True), 13)


#  From tests/test_stubs_by_hand_g07_qtcore.py, class TestStubsByHandG07QtCore:
  def test_unhandled_exception_std(self) -> None:
    """A QUnhandledException carrying an exception of a class built on
    std::exception gives a RuntimeError holding the words of its
    'what()'. The test has Qt's ExceptionStore make the
    std::exception_ptr, of a QException, which Qt builds on
    std::exception; its words are those the C++ library of the system
    gives for a std::exception."""
    from cutienator.occult import Rituals
    from cutienator.QtCore import QUnhandledException
    store = Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivate14ExceptionStoreC1Ev')
    thrown = Rituals.callFrom('QtCore', 'ritual_ZN10QExceptionC1Ev')
    try:
      Rituals.callFrom(
          'QtCore',
          'ritual_ZN9QtPrivate14ExceptionStore12setExceptionERK10'
          'QException', store, thrown)
      held = Rituals.callFrom(
          'QtCore', 'ritual_ZNK9QtPrivate14ExceptionStore9exceptionEv',
          store)
      try:
        address = Rituals.callFrom(
            'QtCore',
            'ritual_ZN19QUnhandledExceptionC1ENSt15__exception_ptr13'
            'exception_ptrE', held)
      finally:
        Rituals.callFrom(
            'QtCore',
            'ritual_drop_QtPrivate_ExceptionStore__std_exception_ptr',
            held)
    finally:
      Rituals.callFrom('QtCore', 'ritual_ZN10QExceptionD1Ev', thrown)
      Rituals.callFrom(
          'QtCore', 'ritual_ZN9QtPrivate14ExceptionStoreD1Ev', store)
    carrier = QUnhandledException._cuteOwning(address)
    found = self._orSkip(carrier.exception)
    self.assertIsInstance(found, RuntimeError)
    self.assertTrue(str(found))
    again = self._orSkip(QUnhandledException(carrier).exception)
    self.assertIsInstance(again, RuntimeError)
    self.assertEqual(str(again), str(found))


#  From tests/test_stubs_by_hand_g08_qtcore.py, class TestStubsByHandG08QtCore:
  def test_exception_store_exception(self) -> None:
    """None for none, else a copy Python owns, of the class it is of."""
    from cutienator.QtCore import QException, QUnhandledException
    from cutienator.QtCore.QtPrivate import ExceptionStore
    store = ExceptionStore()
    self.assertIsNone(self._orSkip(lambda: store.exception()))
    store.setException(QException())
    self.assertTrue(store.hasException())
    held = store.exception()
    self.assertIsInstance(held, QException)
    self.assertNotIsInstance(held, QUnhandledException)
    again = store.exception()
    self.assertIsNot(again, held)
    self.assertNotEqual(again._addressOf(again), held._addressOf(held))
    del held
    self.assertTrue(store.hasException())
    self.assertIsInstance(ExceptionStore(store).exception(), QException)
    self.assertIsInstance(again.clone(), QException)


#  From tests/test_stubs_by_hand_g08_qtcore.py, class TestStubsByHandG08QtCore:
  def test_cbor_preparse(self) -> None:
    """Every type and size of element, from memory and from a device."""
    from cutienator.QtCore import (QBuffer, QByteArray, QCborStreamReader,
                                   QIODevice)
    walked = self._walkPreparsed(QCborStreamReader(ELEMENTS))
    self.assertEqual(len(walked), 27)
    self.assertEqual(walked[5][:2], (0x00, 2 ** 40))
    self.assertEqual(walked[9][:2], (0x20, 2 ** 64 - 1))
    self.assertEqual(walked[10][:2], (0xe0, 20))
    self.assertEqual(walked[15][:2], (0xe0, 255))
    self.assertEqual(walked[18][:2],
                     (0xfb, struct.unpack('>Q', struct.pack('>d', 2.5))[0]))
    #  At the end Qt's preparse sets no value64, and neither does this.
    self.assertEqual(walked[-1][0], 0xff)
    self.assertEqual(walked[-1][2], 0xDEAD)
    device = QBuffer()
    device.setData(QByteArray(ELEMENTS))
    self.assertTrue(device.open(QIODevice.OpenModeFlag.ReadOnly))
    fromDevice = self._walkPreparsed(QCborStreamReader(device))
    self.assertEqual(fromDevice, walked)
    broken = QCborStreamReader(b'\x65ab')
    broken.readString()
    broken.type_ = 0x60
    broken.preparse()
    self.assertEqual(broken.type_, 0xff)


#  From tests/test_stubs_by_hand_g08_qtcore.py, class TestStubsByHandG08QtCore:
  def test_cbor_preparse_mid_string(self) -> None:
    """Refused where Qt's lines would read past the reader's bytes."""
    from cutienator.QtCore import QCborStreamReader
    Code = QCborStreamReader.StringResultCode
    size = 70000
    reader = QCborStreamReader(
        b'\x5a' + struct.pack('>I', size) + bytes(size))
    memory = bytearray(size)
    read = self._orSkip(lambda: reader.readStringChunk(memory, size))
    self.assertEqual(read, (size, Code.Ok))
    reader.type_ = 0x99
    with self.assertRaises(RuntimeError):
      self._orSkip(lambda: reader.preparse())
    self.assertEqual(reader.type_, 0x99)
    reader.type_ = 0x40
    self.assertEqual(reader.readStringChunk(memory, size),
                     (0, Code.EndOfString))
    self.assertEqual(reader.type_, 0xff)


#  From tests/test_stubs_by_hand_g08_qtcore.py, class TestStubsByHandG08QtCore:
  def test_slot_obj_shared_ptr_get(self) -> None:
    """None where the pointer holds no slot object."""
    from cutienator.QtCore.QtPrivate import SlotObjSharedPtr
    empty = SlotObjSharedPtr()
    self.assertFalse(empty)
    self.assertIsNone(self._orSkip(lambda: empty.get()))
    self.assertIsNone(SlotObjSharedPtr(empty).get())


#  From tests/test_stubs_by_hand_g09_qtcore_more.py, class TestStubsByHandG09QtCoreMore:
  def test_native_ipc_key_move_internal(self) -> None:
    """Qt's own does nothing; the key given stays as it was."""
    from cutienator.QtCore import QNativeIpcKey
    key = QNativeIpcKey('alpha')
    other = QNativeIpcKey('beta')
    self.assertIsNone(key.move_internal(other))
    self.assertEqual(key.nativeKey(), 'alpha')
    self.assertEqual(other.nativeKey(), 'beta')
    self.assertFalse(other.isEmpty())
    #  Text is made a key, as C++ makes one of a QString unasked; a Type
    #  is not, as Qt's constructor taking one is explicit.
    key.move_internal('gamma')
    self.assertEqual(key.nativeKey(), 'alpha')
    for wrong in (None, 5, QNativeIpcKey.Type.SystemV):
      with self.assertRaises(TypeError):
        key.move_internal(wrong)


#  From tests/test_stubs_by_hand_g10_qtdesigner_more.py, class TestStubsByHandG10QtDesignerMore:
  def test_chain_add_impl(self) -> None:
    """'addImpl' adds the interceptor with the bindings given, keeps it
    for as long as Qt holds it, and calls the deleter with it when Qt
    lets go."""
    from cutienator.QtGrpc import QGrpcInterceptorChain, QtGrpc
    from cutienator.QtGrpc import QtGrpcPrivate
    binding = QtGrpcPrivate.InterceptorCapabilityBinding
    capability = QtGrpc.InterceptorCapability
    chain = self._orSkip(QGrpcInterceptorChain)
    guard, tap = self._createInterceptors()
    found = self._orSkip(lambda: binding.extractFrom(guard))
    seen = []  # type: List[str]
    added = self._orSkip(lambda: chain.addImpl(
        guard, lambda one: seen.append(type(one).__name__), found))
    self.assertIs(added, True)
    self.assertIs(
        chain.addImpl(tap, None, iter(binding.extractFrom(tap))), True)
    self.assertEqual(chain.size(), 2)
    self.assertTrue(chain.hasHandlerFor(capability.Start))
    self.assertTrue(chain.hasHandlerFor(capability.Cancel))
    marks = weakref.ref(guard), weakref.ref(tap)
    del guard, tap, found
    gc.collect()
    self.assertTrue(all(mark() is not None for mark in marks))
    self.assertEqual(seen, [])
    chain.clear()
    gc.collect()
    self.assertEqual(seen, ['Guard'])
    self.assertTrue(all(mark() is None for mark in marks))


#  From tests/test_stubs_by_hand_g10_qtdesigner_more.py, class TestStubsByHandG10QtDesignerMore:
  def test_chain_add_impl_some_bindings(self) -> None:
    """Some of the bindings of an interceptor: Qt calls it for those
    alone."""
    from cutienator.QtGrpc import QGrpcInterceptorChain, QtGrpc
    from cutienator.QtGrpc import QtGrpcPrivate
    binding = QtGrpcPrivate.InterceptorCapabilityBinding
    capability = QtGrpc.InterceptorCapability
    chain = self._orSkip(QGrpcInterceptorChain)
    guard, _ = self._createInterceptors()
    found = self._orSkip(lambda: binding.extractFrom(guard))
    self.assertIs(self._orSkip(
        lambda: chain.addImpl(guard, None, found[1:])), True)
    self.assertEqual(chain.capabilities(), capability.Finished)
    self.assertFalse(chain.hasHandlerFor(capability.Start))
    chain.clear()


#  From tests/test_stubs_by_hand_g10_qtdesigner_more.py, class TestStubsByHandG10QtDesignerMore:
  def test_chain_add_impl_deleter_raises(self) -> None:
    """What the deleter raises is raised where Python was, and Qt still
    lets go of the interceptor."""
    from cutienator.QtGrpc import QGrpcInterceptorChain
    from cutienator.QtGrpc import QtGrpcPrivate
    binding = QtGrpcPrivate.InterceptorCapabilityBinding
    chain = self._orSkip(QGrpcInterceptorChain)
    guard, _ = self._createInterceptors()
    found = self._orSkip(lambda: binding.extractFrom(guard))

    def deleter(one: Any) -> None:
      """Fails."""
      raise KeyError('the deleter failed')

    self._orSkip(lambda: chain.addImpl(guard, deleter, found))
    with self.assertRaises(KeyError):
      chain.clear()
    self.assertEqual(chain.size(), 0)


#  From tests/test_stubs_by_hand_g10_qtdesigner_more.py, class TestStubsByHandG10QtDesignerMore:
  def test_chain_add_impl_deleter_raises_at_set(self) -> None:
    """What the deleter raises as 'set' puts other interceptors in the
    place of its own is raised by 'set', and the chain holds the new
    ones."""
    from cutienator.QtGrpc import QGrpcInterceptorChain
    from cutienator.QtGrpc import QtGrpcPrivate
    binding = QtGrpcPrivate.InterceptorCapabilityBinding
    chain = self._orSkip(QGrpcInterceptorChain)
    guard, tap = self._createInterceptors()
    found = self._orSkip(lambda: binding.extractFrom(guard))
    calls = []  # type: List[Any]

    def deleter(one: Any) -> None:
      """Fails."""
      calls.append(one)
      raise KeyError('the deleter failed')

    self._orSkip(lambda: chain.addImpl(guard, deleter, found))
    with self.assertRaises(KeyError):
      chain.set(tap)
    self.assertEqual(len(calls), 1)
    self.assertIs(calls[0], guard)
    self.assertEqual(chain.size(), 1)
    chain.clear()


#  From tests/test_stubs_by_hand_g10_qtdesigner_more.py, class TestStubsByHandG10QtDesignerMore:
  def test_chain_add_impl_refuses(self) -> None:
    """What C++ refuses, or Qt asserts, is refused before C++, and the
    chain stays as it was."""
    from worktoy.waitaminute import TypeException
    from cutienator.QtGrpc import QGrpcInterceptorChain
    from cutienator.QtGrpc import QtGrpcPrivate
    binding = QtGrpcPrivate.InterceptorCapabilityBinding
    chain = self._orSkip(QGrpcInterceptorChain)
    guard, tap = self._createInterceptors()
    found = self._orSkip(lambda: binding.extractFrom(guard))
    with self.assertRaises(TypeError):
      chain.addImpl(None, None, found)
    with self.assertRaises(TypeError):
      chain.addImpl(object(), None, found)
    with self.assertRaises(TypeError):
      chain.addImpl(guard, 5, found)
    with self.assertRaises(TypeException):
      chain.addImpl(guard, None, 5)
    with self.assertRaises(TypeException):
      chain.addImpl(guard, None, [object()])
    with self.assertRaises(ValueError):
      chain.addImpl(guard, None, [])
    with self.assertRaises(ValueError):
      chain.addImpl(guard, None, binding.extractFrom(tap))
    with self.assertRaises(ValueError):
      chain.addImpl(guard, None, [binding()])
    self.assertEqual(chain.size(), 0)
    kept = vars(QGrpcInterceptorChain).get('__impl_kept__', None)
    self.assertNotIn(guard, [one for one, _, _ in (kept or {}).values()])


#  From tests/test_stubs_by_hand_g10_qtdesigner_more.py, class TestStubsByHandG10QtDesignerMore:
  def test_operations_made_from_python(self) -> None:
    """Each of the four made with no channel: of its own class, of the
    method and the service given, of the type of call its class is; the
    text Qt keeps the views of lives as long as the object."""
    from cutienator.QtCore import QLatin1String
    from cutienator.QtGrpc import (
        QGrpcBidiStream, QGrpcCallOptions, QGrpcCallReply,
        QGrpcClientStream, QGrpcServerStream, QtGrpc)
    kinds = QtGrpc.RpcType
    for cls, kind in [(QGrpcBidiStream, kinds.BidiStreaming),
                      (QGrpcCallReply, kinds.UnaryCall),
                      (QGrpcClientStream, kinds.ClientStreaming),
                      (QGrpcServerStream, kinds.ServerStreaming)]:
      service, method = QLatin1String('pkg.Svc'), QLatin1String('Talk')
      made = self._orSkip(lambda: cls(
          service, method, QGrpcCallOptions(), None,
          cls.PrivateConstructor()))
      del service, method
      gc.collect()
      self.assertIsInstance(made, cls)
      self.assertEqual(made.metaObject().className(), cls.__name__)
      self.assertEqual(made.method().toString(), 'Talk')
      context = made.context()
      self.assertEqual(context.service().toString(), 'pkg.Svc')
      self.assertEqual(context.descriptor().type, kind)
      self.assertFalse(made.isFinished())


#  From tests/test_stubs_by_hand_g10_qtdesigner_more.py, class TestStubsByHandG10QtDesignerMore:
  def test_operations_refuse(self) -> None:
    """An argument of another class than Qt takes is refused before
    C++, text that is no QLatin1String among them, and a channel Python
    owns nothing of: a shared pointer made to it would remove it a
    second time."""
    from worktoy.waitaminute import TypeException
    from cutienator.QtCore import QLatin1String, QUrl
    from cutienator.QtGrpc import (
        QGrpcBidiStream, QGrpcCallOptions, QGrpcCallReply,
        QGrpcClientStream, QGrpcHttp2Channel, QGrpcServerStream)
    for cls in (QGrpcBidiStream, QGrpcCallReply, QGrpcClientStream,
                QGrpcServerStream):
      tag = cls.PrivateConstructor
      text = QLatin1String('a')
      options = QGrpcCallOptions()
      for given in [('a', text, options, None, tag()),
                    (text, b'b', options, None, tag()),
                    (text, text, None, None, tag()),
                    (text, text, options, 5, tag()),
                    (text, text, options, None, None),
                    (text, text, options, None,
                     QGrpcBidiStream.PrivateConstructor()
                     if cls is not QGrpcBidiStream
                     else QGrpcCallReply.PrivateConstructor())]:
        with self.assertRaises(TypeException):
          cls(*given)
    tag = QGrpcBidiStream.PrivateConstructor
    channel = self._orSkip(
        lambda: QGrpcHttp2Channel(QUrl('http://localhost:50051')))
    self._orSkip(lambda: channel.uglySide)
    with self.assertRaises(TypeError) as caught:
      QGrpcBidiStream(
          QLatin1String('a'), QLatin1String('b'), QGrpcCallOptions(),
          channel, tag())
    self.assertIn('shared pointer', str(caught.exception))


#  From tests/test_stubs_by_hand_g18_qtlocation_more.py, class TestStubsByHandG18QtLocationMore:
  def test_inner_data_stays_a_stub(self) -> None:
    """Qt's pointer to the inner data of QGeoRoute is the inside of the
    class, which Python does not hand out: both stay stubs."""
    from cutienator.QtLocation import QGeoRoute
    route = QGeoRoute()
    for name in ('d', 'const_d'):
      with self.assertRaises(NotImplementedError):
        getattr(route, name)()


#  From tests/test_stubs_by_hand_g24_qtprintsupport_more.py, class TestStubsByHandG24:
  def test_construct_by_name_well_known(self) -> None:
    """A message of Qt's well-known types, made by its name, owned by
    the cute object, and removed with it."""
    from cutienator.QtCore import QVariant
    from cutienator.QtProtobuf import QProtobufMessage
    self._orSkip(
        lambda: QProtobufMessage.constructByName('no.such.Message'))
    path = _wellKnownTypes()
    if path is None:
      self.skipTest('no QtProtobufWellKnownTypes beside QtProtobuf')
    ctypes.CDLL(path, mode=ctypes.RTLD_GLOBAL)
    stamp = QProtobufMessage.constructByName('google.protobuf.Timestamp')
    self.assertIsInstance(stamp, QProtobufMessage)
    self.assertEqual(
        stamp.metaObject().className(), 'google::protobuf::Timestamp')
    self.assertTrue(stamp.setProperty('seconds', QVariant(42)))
    self.assertEqual(stamp.property('seconds').toLongLong()[0], 42)
    other = QProtobufMessage.constructByName('google.protobuf.Duration')
    self.assertEqual(
        other.metaObject().className(), 'google::protobuf::Duration')
    del stamp, other
    gc.collect()


#  From tests/test_stubs_by_hand_g24_qtprintsupport_more.py, class TestStubsByHandG24:
  def test_bindings_by_location_refuses_without_private(self) -> None:
    """A pass manager Python made has no private part: refused."""
    from cutienator.QtQmlCompiler import QQmlSA
    with self.assertRaises(RuntimeError):
      QQmlSA.PassManager().bindingsByLocation()


#  From tests/test_stubs_by_hand_g24_qtprintsupport_more.py, class TestStubsByHandG24:
  def test_bindings_by_location_empty(self) -> None:
    """A pass manager that analysed nothing has no bindings: an empty
    dict."""
    from cutienator.QtQmlCompiler import QQmlSA
    manager = QQmlSA.PassManagerPrivate.createPassManager(None, None)
    try:
      found = self._orSkip(manager.bindingsByLocation)
      self.assertEqual(found, {})
      self.assertIsInstance(found, dict)
    finally:
      QQmlSA.PassManagerPrivate.deletePassManager(manager)


#  From tests/test_stubs_by_hand_g26_qtremoteobjects_more.py, class TestStubsByHandG26:
  @_orSkipAll
  def test_with_timeout_raising(self) -> None:
    """What the handler raises is raised where Python was."""
    from cutienator.QtCore import QTimer
    from cutienator.QtTaskTree import QtTaskTree
    timer = QTimer()
    waiting = QtTaskTree.QSyncTask(lambda: True).withAccept(
        lambda: timer.timeout)

    def boom() -> None:
      """Raises."""
      raise KeyError('from the handler')

    recipe = self._orSkip(
        lambda: waiting.withTimeout(timedelta(milliseconds=10), boom))
    self.addCleanup(_clearQuitMark)
    with self.assertRaises(KeyError):
      QtTaskTree.QTaskTree.runBlocking(recipe)


#  From tests/test_ledger_by_hand_qtopcua.py, class TestLedgerByHandQtOpcUa:
  def test_call_method_and_write_attributes_unconnected(self) -> None:
    """A node of no client: Qt gives False for both, having been handed
    the list and the map, as for a client that is not connected."""
    from cutienator.QtCore import QMap, QVariant
    from cutienator.QtOpcUa import QOpcUa, QOpcUaNode
    types = QOpcUa.Types
    attribute = QOpcUa.NodeAttribute

    def run() -> None:
      """Both functions, each form, on a node Qt made with no client."""
      node = QOpcUaNode(None, None)
      self.assertIs(node.callMethod('ns=3;s=Reset'), False)
      self.assertIs(node.callMethod(
          'ns=3;s=Multiply',
          [(4, types.Int32), (QVariant(2.5), types.Double),
           ('text', 'String')]), False)
      self.assertIs(node.callMethod(
          'ns=3;s=Many', tuple((i, types.Int64) for i in range(200))),
          False)
      self.assertIs(node.writeAttributes({attribute.Value: 42}), False)
      self.assertIs(node.writeAttributes(
          {attribute.Value: 42, attribute.DisplayName: 'x'}, types.Int32),
          False)
      self.assertIs(node.writeAttributes(
          QMap[attribute, QVariant]({attribute.Value: QVariant(1)}),
          types.Int32), False)

    self._orSkip(run)


#  From tests/test_ledger_by_hand_qtserialbus_1.py, class TestLedgerByHandQtSerialBus1:
  def test_map_of_signal_descriptions(self) -> None:
    """The map QHash<QString, QCanSignalDescription>, whose rituals were
    mended: a description goes in and comes back."""
    from cutienator.QtCore import QHash
    from cutienator.QtSerialBus import QCanSignalDescription
    signal = QCanSignalDescription()
    self._orSkip(lambda: signal.setName('speed'))
    signal.setBitLength(8)
    specialization = QHash[str, QCanSignalDescription]
    held = self._orSkip(lambda: specialization({'speed': signal}))
    self.assertEqual(self._orSkip(lambda: len(held)), 1)
    self.assertEqual(held['speed'].name(), 'speed')
    self.assertEqual(held['speed'].bitLength(), 8)
    self.assertEqual(held.value('none').name(), '')
