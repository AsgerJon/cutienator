# The ledger of what cutienator misses

Started 2026-12-02 on his word: "save this as a ledger that will be the
central focus of the next several sessions". Every item cutienator
misses, in one table, one gap category per cause. Work goes through it one
gap category at a time; each session starts here and ends by writing its
progress below.

## What is counted

An item is one of six things, public or private (a class file whose
heading says "Qt means X to be private" is private):

1. A stubbed function: a staticmethod of a class file that raises
   `NotImplementedError`; its docstring says why. 8,571 on 2026-12-02.
2. A function Qt calls itself that Python cannot take over yet: an
   entry of `__virtual_left_out__` in a class body. 645.
3. A whole class with no cute class, a stand-in (`UnsupportedMeta`).
   25 (counted in classes, not functions).
4. An operator the class heading leaves out with no stub, as "an
   operator Python has no name for", where Python does need it
   (`categoryOfOperator` in gap_categories.py): a conversion operator,
   as `operator int()`, which C++ calls by itself wherever the type it
   makes is taken (row 30; `operator QVariant()` is covered since
   QVariant takes any value, by hand); `bool X::operator!() const` of a
   class with no `__bool__` (row 30); the step or the read of a C++
   iterator whose class file has no `__iter__` (row 12); and
   QtTaskTree's `!`, `&&`, `||` and compound assignments Python has no
   method for (row 27). Counted since 2026-12-06 (found by CutiePy):
   198, none in the 2026-12-02 columns; 132 since the 66 `operator
   QVariant()` are covered.
5. A function whose Qt declaration takes an enum as `int role` or `int
   alignment` (Qt::ItemDataRole, Qt::Alignment): the dispatcher refuses
   `Qt.ItemDataRole.UserRole` there, where C++ turns an unscoped enum
   into its number (row 31; found by CutiePy, which writes `.value`).
   Counted since 2026-12-06: 52.
6. A name with both static and bound overloads: worktoy's dispatcher
   reaches the static ones only through the class, so
   `QFileInfo('a').exists('/etc')`, which C++ takes, is refused;
   `QFileInfo.exists('/etc')` works (row 32). Counted since 2026-12-06:
   179.

## How it is measured (here, one core, about a minute)

```sh
cd /home/AsgerJon/PycharmProjects/cutienator
taskset -c 7 python3 bin/dev_tooling/count_stubs.py src/cutienator \
  tmp/keep/stubs/stubs_detail_DATE.tsv
taskset -c 7 python3 bin/dev_tooling/gap_categories.py src/cutienator \
  tmp/keep/stubs/stubs_detail_DATE.tsv tmp/keep/stubs/unsorted_DATE.tsv
```

`bin/dev_tooling/gap_categories.py` sorts by the reason in the docstring
first, then, for a reason that only names a type, by the kind of that
type. The detail of
every stub (which class, which function, its reason) is in the `.tsv`.

## The ledger (2026-12-08 after the finishing class run, stubs_detail_20261207c.tsv; baseline 2026-12-02)

| #  | Missing                                            | Public | Private | Total | Public 12-02 | Total 12-02 | State |
|----|----------------------------------------------------|-------:|--------:|------:|-------------:|------------:|-------|
| 1  | Leans on something Qt's library does not export    |      1 |   2,802 | 2,803 |           19 |       2,818 | open  |
|    | and that has no code to copy                       |        |         |       |              |             |       |
| 2  | Qt's code does not compile copied out of its .cpp  |      2 |   1,131 | 1,133 |           80 |       1,215 | open  |
|    | file                                               |        |         |       |              |             |       |
| 3  | Lists, maps, sets of types not made yet            |     13 |     263 |   276 |          319 |         941 | part  |
| 4  | Smart pointers (QSharedPointer, unique_ptr,        |     19 |     355 |   374 |           84 |         615 | part  |
|    | ...Ptr)                                            |        |         |       |              |             |       |
| 5  | Not exported by Qt's library, and no code of it    |     52 |     524 |   576 |           66 |         593 | open  |
|    | can be copied                                      |        |         |       |              |             |       |
| 6  | Function Templates: a pattern, no single function  |     13 |     294 |   307 |          221 |         516 | open  |
| 7  | Other classes with no cute class yet               |     68 |     248 |   316 |           70 |         333 | open  |
| 8  | Other templates with no cute class (QMatrix3x3,    |      1 |     253 |   254 |           13 |         261 | open  |
|    | ...)                                               |        |         |       |              |             |       |
| 9  | Abstract classes whose abstract methods cannot all |     48 |      61 |   109 |          100 |         223 | open  |
|    | be handed over: no constructor                     |        |         |       |              |             |       |
| 10 | The compiler refuses the ritual as written         |     14 |     167 |   181 |           36 |         213 | open  |
| 11 | Enums with no class to name them, or of a class    |      0 |      42 |    42 |           61 |         206 | part  |
|    | the generator fails to name                        |        |         |       |              |             |       |
| 12 | C++ iterators (stubs that stay say Python's way;   |    105 |      56 |   161 |          150 |         198 | part  |
|    | 25 of them sort as unsorted; 43 steps and reads    |        |         |       |              |             |       |
|    | of iterators Python cannot walk, no stub, counted  |        |         |       |              |             |       |
|    | since 2026-12-06)                                  |        |         |       |              |             |       |
| 13 | QQmlListProperty                                   |      0 |     161 |   161 |           16 |         177 | open  |
| 14 | QBindable (bindable properties)                    |      0 |       0 |     0 |           91 |         169 | done  |
| 15 | Standard-library types (std::string, vector,       |      2 |      86 |    88 |           38 |         131 | open  |
|    | optional)                                          |        |         |       |              |             |       |
| 16 | Methods Qt calls that Python cannot take over:     |     12 |      29 |    41 |           27 |          81 | open  |
|    | cause not recorded                                 |        |         |       |              |             |       |
| 17 | Callbacks (std::function, function types)          |      2 |      21 |    23 |           47 |          74 | open  |
| 18 | Pairs and tuples                                   |      3 |      43 |    46 |           27 |          70 | open  |
| 19 | Raw memory (void *, char *, uchar *)               |      5 |      11 |    16 |           33 |          63 | open  |
| 20 | A number by reference or pointer (int &, qreal *)  |     10 |      10 |    20 |           31 |          56 | open  |
| 21 | QSpan (a view of memory)                           |      0 |      36 |    36 |           19 |          55 | open  |
| 22 | Vulkan handles and lists                           |      6 |       8 |    14 |           45 |          53 | open  |
| 23 | Pointers to pointers, references to pointers       |      1 |      25 |    26 |           15 |          44 | open  |
| 24 | Values moved in (&&)                               |      4 |      61 |    65 |            2 |          36 | open  |
| 25 | Native handles of the system (EGL, GLX, Wayland,   |      1 |       4 |     5 |           20 |          30 | open  |
|    | X11, Windows, macOS, Android)                      |        |         |       |              |             |       |
| 26 | Whole classes with no cute class (stand-ins, in    |      6 |      19 |    25 |            6 |          25 | open  |
|    | classes)                                           |        |         |       |              |             |       |
| 27 | Single odd cases (8 operators counted since        |      1 |      12 |    13 |            8 |          17 | open  |
|    | 2026-12-06)                                        |        |         |       |              |             |       |
| 28 | Futures (QFuture, QPromise)                        |      2 |      13 |    15 |            4 |          16 | open  |
| 29 | QDBusReply<T>                                      |      0 |       2 |     2 |           10 |          12 | done  |
| 30 | Conversion operators and '!' (operator int(),      |      2 |      35 |    37 |            - |           - | open  |
|    | operator QPointF(), operator!()): no stub, so not  |        |         |       |              |             |       |
|    | counted before 2026-12-06; operator QVariant()     |        |         |       |              |             |       |
|    | covered by QVariant by hand since 2026-12-06       |        |         |       |              |             |       |
| 31 | A Qt enum where Qt takes 'int' (int role, int      |      0 |       0 |     0 |            - |           - | done  |
|    | alignment): never a gap. The door of CuteSpace     |        |         |       |              |             |       |
|    | hands a member over as its number (since           |        |         |       |              |             |       |
|    | 2026-11-18); counted by mistake on 2026-12-06      |        |         |       |              |             |       |
| 32 | A static overload called through an object         |      1 |       0 |     1 |            - |           - | done  |
|    | (info.exists(path)): worktoy reaches static        |        |         |       |              |             |       |
|    | overloads only through the class where bound ones  |        |         |       |              |             |       |
|    | share the name; not counted before 2026-12-06.     |        |         |       |              |             |       |
|    | ClassText writes a bound twin since 2026-12-07,    |        |         |       |              |             |       |
|    | in the class files since that night; the one left  |        |         |       |              |             |       |
|    | is kept by hand (isAnyOfType)                      |        |         |       |              |             |       |
|    | Total                                              |    394 |   6,772 | 7,166 |        1,658 |       9,241 |       |

Row 14 (QBindable) is done by hand; its count above is what the
sorter still finds by its words (none). Row 24 did not grow: the
sorter was given a wider rule on 2026-12-03 (a '&&' anywhere in the
type, as inside a list); the count of 2026-12-02 sorted by today's
sorter gives 90 (28 public), so the row went 90 -> 65. Row 12: 49 public sort
as iterators and 25 more (reverse iterators and key-value ranges
whose stubs now give Python's way) sort as unsorted; since
2026-12-06 the 43 iterator operators with no stub (see the Log) are
in it too, so the sorter prints 81 public, the row 106. Rows 12, 27
and 30 hold 198 items the 2026-12-02 columns never counted, rows 31
and 32 another 231 (row 31 was a mistake, see the Log of
2026-12-07). After batch 4, and again after the finishing class run of
2026-12-07, the sorter leaves 34 public items unsorted;
they are counted by hand in the rows they belong to: 24 reverse
iterators, ranges and QFuture's iterators in row 12, 4 functions Qt
declares and defines nowhere in row 5, 3 QFuture function templates
over a callable in row 6, QFuture's takeResult and unwrap in row 28,
one odd case in row 27. Not measured, so in no row: two class files of
QtDataVisualization (BarRenderItem, BarRenderSliceItem, private) raise
TypeError at import (see the Log).

## Left out on the four systems (scrolls, 2026-12-08)

What Summon left out of the target files, read from the scrolls of the
full four horsemen run 47950941158 (0c5a4b39d, the finishing class run
of 2026-12-07). Linux, macOS and Intel Mac green, Windows red. Target
files built: Linux 147, macOS 144, Intel Mac 144, Windows 144 (the run
before, 47707590728: 147, 145, 145, 145). Not built: QtWidgets on macOS
and Intel Mac, QtNetwork on Windows (S10, S11, S12); Windows' bridges'
tests then failed, for want of QtNetwork. Rituals left out: Linux 128,
macOS 110, Intel Mac 110, Windows 321 (before: 128, 111, 111, 111);
the rituals of a target file not built are not counted in it. QtCoap,
QtMqtt and QtOpcUa are built on none of the four (no Qt there has
them), so their ritual files are still never compiled. 'part' in a
column: the whole target file of a part was not built there. Counted
apart from the table above, which counts stubs.

| #  | Left out                                         | Linux | macOS | Intel | Windows | State |
|----|--------------------------------------------------|------:|------:|------:|--------:|-------|
| S1 | Method lists of private classes: Qt's library    |   120 |   103 |   103 |      96 | accepted |
|    | exports no 'staticMetaObject'; the first object  |       |       |       |         |       |
|    | gives the list instead (cycle 0)                 |       |       |       |         |       |
| S2 | QPulseAudioDevices.findAudioInputs and           |     - |     - |     - |       - | gone  |
|    | findAudioOutputs (QtMultimedia)                  |       |       |       |         |       |
| S3 | ritual_take_QAxFactory (QtAxServer)              |     - |     - |     - |       - | gone  |
| S4 | Copied code, inline copies after the whole .cpp  |     - |     - |     - |       - | gone  |
|    | copied by hand                                   |       |       |       |         |       |
| S5 | Copied code the compiler refuses (qCbrt,         |     - |     - |     - |       - | gone  |
|    | loadRulesFromFile, q_jp_unicode_conv, ...)       |       |       |       |         |       |
| S6 | The tooling did not keep code taken out of a     |     - |     - |     - |       - | gone  |
|    | ritual file by hand                              |       |       |       |         |       |
| S7 | Functions Qt declares and defines nowhere:       |     7 |     7 |     7 |       7 | accepted |
|    | QQuickTimeLine::sync, QQmlJS::                   |       |       |       |         |       |
|    | LoggerCategoryPrivate == and !=,                 |       |       |       |         |       |
|    | QWindowSystemInterface::handleExtendedKeyEvent   |       |       |       |         |       |
|    | (QInputDevice), QDesignerWidgetItem::            |       |       |       |         |       |
|    | subjectToStretch, ToolBarEventFilter::           |       |       |       |         |       |
|    | withinHandleArea, QQmlSignalNames::              |       |       |       |         |       |
|    | changedHandlerNameToPropertyName(QUtf8StringView)|       |       |       |         |       |
|    | (the seventh, left out since 2026-12-05 and      |       |       |       |         |       |
|    | missed then)                                     |       |       |       |         |       |
| S8 | Rituals RetakeExpert added on 2026-12-06 without |     - |     - |     - |       - | gone  |
|    | the copy of Qt's code they need (Qt's library    |       |       |       |         |       |
|    | does not offer it): QQStyleKitDelegateContainer  |       |       |       |         |       |
|    | delegateStyle and updateImplicitSize,            |       |       |       |         |       |
|    | RenderWidgetHostViewQtDelegateQuickAccessible::  |       |       |       |         |       |
|    | viewAccessible                                   |       |       |       |         |       |
| S9 | ritual_method_list_QBluezConst, written by hand  |     - |     - |     - |       - | gone  |
|    | on 2026-12-06 (QtBluetooth's                     |       |       |       |         |       |
|    | cute_namespace_meta_objects): its header is on   |       |       |       |         |       |
|    | Linux alone, and no library of Qt offers the     |       |       |       |         |       |
|    | meta-object even there; taken out                |       |       |       |         |       |
| S10| QtNetwork's whole target file (Windows):         |     - |     - |     - |   part  | fixed by hand |
|    | q_network_interface_manager.cpp held two lines   |       |       |       |         | 2026-12-08, |
|    | of Qt's code CopyExpert took along with          |       |       |       |         | waits for the |
|    | postProcess, 'QT_IMPL_METATYPE_EXTERN', defining |       |       |       |         | four horsemen |
|    | what Qt's library exports; lld-link refused the  |       |       |       |         |       |
|    | second copy once ritual_meta_type_               |       |       |       |         |       |
|    | QNetworkInterface used Qt's. Lines taken out     |       |       |       |         |       |
| S11| MetaTypeExpert's ritual_meta_type_X needing what |     - |  part |  part |     218 | fenced by hand |
|    | Qt's library there does not export: copies and   |       |       |       |         | 2026-12-08, |
|    | moves of Qt3DRender's GenericState (22 files),   |       |       |       |         | waits for the |
|    | of QtDesigner's MetaEnum (5),                    |       |       |       |         | four horsemen |
|    | QAbstractScrollAreaPrivate (QTableWidgetPrivate);|       |       |       |         |       |
|    | the linker names no ritual, so Summon left each  |       |       |       |         |       |
|    | file out whole (218 rituals), and on macOS the   |       |       |       |         |       |
|    | whole of QtWidgets (S12). Each such ritual is in |       |       |       |         |       |
|    | '#if !defined(Q_OS_WIN)' now, QTableWidget-      |       |       |       |         |       |
|    | Private's also '!defined(Q_OS_DARWIN)'; its      |       |       |       |         |       |
|    | sigil stays                                      |       |       |       |         |       |
| S12| Summon gave up a whole target file where the     |     - |     1 |     1 |       1 | fixed |
|    | linker named the object file on a line Summon    |       |       |       |         | 2026-12-08, |
|    | did not read: lld-link's '>>> defined at x.o',   |       |       |       |         | waits for the |
|    | Apple's 'ld' naming the object file alone        |       |       |       |         | four horsemen |
|    | (Exorcist.readLinkerRefusal reads both now)      |       |       |       |         |       |
| S13| ritual_own_..._QRhiGles2::beginOffscreenFrame    |     1 |     - |     - |       - | open  |
|    | (QtGui, the words of 2026-12-07): Linux's QtGui  |       |       |       |         |       |
|    | does not export it                               |       |       |       |         |       |

Also on macOS and Intel Mac, nothing left out by it: QtBluetooth's
common header and one include of q_bluetooth_service_info.cpp
(qbluetoothserviceinfo_p.h, which includes 'darwin/btraii_p.h', a header
Qt does not install) are dropped; the file compiles without it.

## One example of each (public)

1. `void QCanvasCustomBrush::detach()`
2. `void QCborStreamReader::preparse()`
3. `QVector<float> QMorphingAnimation::getWeights(int)`
4. `void QAbstractAspect::scheduleSingleShotJob(const QAspectJobPtr &)`
5. `QGeometryFactoryPtr QGeometryView::geometryFactory() const`
6. `QAbstractAspect::registerBackendType`
7. `void QCoapMessage::setType(const Type &)`
8. `QMatrix3x3 QAbstractSpriteSheet::textureTransform() const`
9. `QAbstractTextureImage::QAbstractTextureImage(QNode *parent)`
10. `Qt3DInput::QMouseEvent::QMouseEvent(const ::QMouseEvent &)`
11. `QCborSimpleType QCborStreamReader::toSimpleType() const`,
    `QFile::Permissions QFileInfo::permissions() const`
12. `const_reverse_iterator QAnimationClipData::crbegin() const`
13. `QQmlListProperty<QObject> QAbstractSeries::seriesChildren()`
14. `QBindable<int> QAbstractAnimation::bindableCurrentLoop() const`
15. `std::string QByteArray::toStdString() const`
16. `int QCommonListViewBase::verticalScrollToValue(int,
    QListView::ScrollHint, bool, bool, const QRect &, const QRect &)`
17. `void QProcess::setChildProcessModifier(const std::function<void ()> &)`
18. `QPair<qreal, qreal> QXYSeries::bestFitLineEquation(bool &ok) const`
19. `uchar *QFileDevice::map(qint64, qint64, MemoryMapFlags)`
20. `int &QPoint::rx()`
21. `QSpan<const QRect> QRegion::rects() const`
22. `VkResult QPlatformVulkanInstance::errorCode() const`
23. `void QAbstractConcatenable::convertFromAscii(char, QChar *&out)`
24. `void QNativeIpcKey::move_internal(QNativeIpcKey &&)`
25. `wl_display *QWaylandApplication::display() const`
26. `QtGui/_q_t_f_t_vector_.py` (QT_FT_Vector_), `QtTaskTree` classes
27. `QBitArray QBitArray::inverted_inplace()` (only on a value about to be
    thrown away), `QMessageLogger::noDebug(const char *, ...)`
28. `QFuture<QStringList> QHelpEngineCore::requestIndex(const QString &)`
29. `QDBusReply<QString> QDBusConnectionInterface::serviceOwner(...)`

## Known limits of the sorting (check before working a gap category)

- The gap categories are a first pass by the words of the reasons and the
  types. Before a gap category is worked, its items are looked at and the
  real cause named (his rule: say WHAT the problem is, and if it is
  one of our own assumptions, change that).
- Gap category 7 holds some enums and flags the generator fails to name, as
  `QCoapMessage::Type` and `QChartView::RubberBands`: they belong to
  gap category 11 once checked.
- Gap category 16: the class file does not say why a function Qt calls is left
  out; the generator's `_planCallback` knows. To be asked of it.
- Gap categories 12 and 14 have a Python way already (iterating a class with
  'at' and 'size'; a property's getter and setter); whether they stay
  stubs is his call.
- Gap categories 1, 2, 5 are mostly private classes: code Qt keeps in its
  libraries without a name. The road is copying from Qt's source
  (CopyExpert), his rule "supply virtuals, never drop".

## The procedure

Set up 2026-12-02 on his word: "stop everything, and begin setting up a
systematic procedure for fixing the remaining items".

Work goes in CYCLES. One cycle takes several gap categories from open to done.
Nothing runs on gcloud outside the gcloud step of a cycle, and no
cycle starts before the one before it is committed.

### 1. Triage (here, no gcloud, once for all gap categories, then kept current)

For every gap category of the table, written into the "Triage" section below:

- the real cause, in Python terms, from looking at its items (not from
  the words of the reasons alone);
- the fix, one of: RITUALGENERATOR (named by its expert, as
  CuteClassExpert), CLASSGENERATOR (ClassGenerator or ClassText), HAND (fewer
  than about 100 items: by hand, recorded in by_hand.txt), DECISION
  (his: a design question, written as one question with the options),
  NONE (stays a stub, with why);
- its samples: a few classes whose items it fixes, to check it by.

The DECISION questions go to him together, in one message.

### 2. Plan a cycle (here)

He picks the gap categories of the next cycle from the triaged ones. The cycle is
written in the "Cycles" section below: number, gap categories, what is expected
to change, before it starts.

### 3. Fix (here, no gcloud)

The fixes of the cycle's gap categories are made in bin/dev_tooling and by hand.
Each is checked here on one core where it can be (unit tests, the
cute tests, a check script in tmp/keep/example).

### 4. The gcloud step (one per cycle, announced to him first)

Announced in the chat and to him by name: "cycle N on gcloud: samples,
class run, build, checks, about 2 hours". In this order, each stopping
the cycle when it fails:

1. samples: the sample classes of each gap category written with the new
   tooling (smoke runs, minutes), their items checked gone;
2. the full class run with retake (about 65 minutes);
3. every module imported (2 minutes);
4. the Linux build of every part (15 to 35 minutes);
5. the checks: cute tests, hand check, example checks, and each
   check script of the cycle (as dbus_check.py).

Then everything is brought back and the VM stopped. A failure is fixed
here and the gcloud step run again from where it failed.

### 5. Close the cycle

- measure again (the two commands above), write the new numbers into
  the table and the State of each gap category;
- a line in the Log: the cycle, its gap categories, before and after;
- the commit message, for him to commit;
- after his commit: he dispatches the four horsemen once, for the
  cycle; their scrolls are read before the next cycle's gcloud step.

### Rules kept from before

- Say what a problem is in Python terms, and where it is one of our
  own assumptions, change that.
- Quick checks here on one core; compiles, summons, class runs on
  gcloud only in step 4.

## Triage

- Gap category 4, smart pointers (his go 2026-12-06; 575 items by
  the sorter of today, 79 public). In Python every name already is
  what a smart pointer is in C++ (his own words: "in Python we have
  only pointers"), so a smart pointer to an object of a cute class is
  the cute object itself. Real causes, in groups:
  (a) QSharedPointer / std::shared_ptr / QWeakPointer / std::unique_ptr
      / QPointer to a class with a cute class, also under a second name
      (Qt3D's QAspectJobPtr, QTextureImageDataPtr): HeldValueExpert held
      them whole, and FunctionPlan had nothing for a held value. Fix:
      RITUALGENERATOR (new SmartPointerExpert, 2026-12-06) with
      CLASSGENERATOR (FunctionPlan._planSmart/_planGivenSmart, ClassText)
      and the runtime (CuteMixin._cuteShared, _sharedOf, _cuteTaken):
      a shared pointer given is the object, which holds a copy of the
      pointer as long as it lives; taken, the copy it holds is passed,
      or for an object Python owns alone a first one is made, which
      takes it over; a unique pointer given by value hands its object
      to Python, taken hands it to Qt. Most of the 575 (QQmlJSScope's
      ConstPtr, QQmlDataBlob::Ptr: QDeferredSharedPointer,
      QQmlRefPointer) are other smart pointers of Qt's own and private:
      not yet.
  (b) Qt's pointers to its own data ('data_ptr()', 'd()':
      QArrayDataPointer, QSharedDataPointer,
      QExplicitlySharedDataPointer, about 15 public): NONE, the
      inside of a class, nothing for Python.
  (c) A pointer to an object it may not change
      ('QSharedPointer<const QQmlJSScope>'), lists and maps of smart
      pointers, a unique pointer with its own deleter: not yet.
- Gap category 12, C++ iterators (his pick 2026-12-05; 194 items in
  stubs_detail_20261204c.tsv, 150 public, 21 public classes). Real
  causes, in three groups:
  (a) about 85: the iterator HAS a cute class already, with rituals
      built on all four systems (QCborMap.Iterator and .ConstIterator,
      QCborArray's, QAssociativeConstIterator, QSequentialIterator,
      QtMetaContainerPrivate's, QDirListing.const_iterator,
      QDomNodeList.It, ...), and the functions giving it have rituals
      too (QCborMap begin/end/find/insert/erase). The stub comes from
      FunctionPlan: it looks up the second name the class gives the
      iterator ('QCborMap::iterator' is 'typedef Iterator iterator',
      'QAssociativeIterable::const_iterator' a 'using') without
      following it to the class, and then refuses everything named
      '...iterator' (_findHeldReason). So QCborMap.insert(key, value)
      is a stub only because it gives back an iterator. Done by hand in
      the public files (2026-12-05). The cause, found with clang's own
      record: 'typedef Iterator iterator' is recorded as 'Iterator' alone,
      as written, so the second name led to no class. Fixed in the
      tooling 2026-12-05 (his order): RitualGenerator._findInScope looks
      the type up from inside the scope of the second name, innermost
      first, as C++ does; takes effect at the next class run. Not
      covered: QAssociativeIterable's and QSequentialIterable's
      const_iterator are QTaggedIterator<...>, a class template, and
      QDirListing::const_iterator cannot be copied (done by hand).
  (b) about 60: rbegin/rend/crbegin/crend and the iterators of text
      and bytes: 'std::reverse_iterator<...>' or a plain pointer
      ('QString::iterator' is 'QChar *'). No C++ class to give a cute
      class. DECISION: give each class '__reversed__' (and '__iter__'
      where missing) and keep the functions as stubs saying so, or make
      cute classes of std::reverse_iterator specializations.
  (c) 16: key_value_iterator and asKeyValueRange (QKeyValueIterator<>,
      QtPrivate::QKeyValueRange<>, class templates): same DECISION as
      (b), the Python way being pairs of key and value.
  (d) about 30, private (QV4, QmlIR::PoolList, std::vector and
      QMultiHash iterators of private classes, sortedInsertionIterator):
      NONE for now.

## Cycles

- Cycle 0 (begun before the procedure, NOT VERIFIED, unstaged): gap
  category 16 part and the D-Bus findings. Option A ('qt_metacall'
  alone) was replaced the same day, on his go "Do Qt's own route", by
  one extra method list for each Python class: the Cute++ class of
  every QObject (2,089 ritual files, CuteClassExpert.writeClassMeta,
  put in by tmp/keep/finish/gen/class_meta.py) answers 'metaObject()'
  with the list of its Python class and emits a signal of it called by
  index; the hand ritual file cute_slot_object makes the lists
  (ritual_cute_class_meta) and hands them over
  (ritual_cute_set_class_meta); MetaCute makes the list AS THE CLASS
  IS MADE (Signal.settleClass), a subclass's on its parent's, as moc
  does, on Qt's method list from a new ritual of each QObject,
  ritual_method_list_X (CuteClassExpert.planMethodList; 2,088 files
  given it by tmp/keep/finish/gen/method_list.py). The per-object
  CuteDynamicMetaObject is gone. Check: tests/test_cute_signal.py
  (test_one_list_for_each_class) and tmp/keep/example/dbus_check.py
  (before: 10 of 13; 2b expected to pass after; 2a, a Python method as
  a D-Bus slot, still fails: slots are not in the lists yet). Nothing
  built yet: needs the gcloud step of cycle 1.

- Cycle 1, gap category 3, part (his order 2026-12-02 "start with
  fucking QSet then"; NOT BUILT, unstaged): QSet<T> as a kind of list.
  RitualGenerator: ListExpert knows 'QSet<...>' (container 'QSet', tag
  'QSet_<T>', rituals 'ritual_qset_ROLE_T': make, add (insert), size,
  at (std::next), drop; RitualFileExpert includes qset.h). ClassGenerator
  and ClassText name it 'QSet[T]', 'QSet[str]', 'QSet[int]' and write
  'QSet.createKind' at the end of the element's class file. By hand:
  QtCore/_q_set.py (cute QSet: len, for, in, insert; made of a set,
  frozenset, list or tuple), q_set_of_numbers.cpp and q_set_of_text.cpp
  (by_hand.txt), tests/test_cute_q_set.py (8 tests, made-up rituals, OK
  here on one core). 75 stub lines name a QSet; most elements are cute
  classes, text or numbers. Needs: a RitualGenerator + ClassGenerator
  run, then build and tests, in the cycle's gcloud step.

- Cycle 1, gap category 3, the 328 functions Qt calls with a list
  (his "go" 2026-12-02; NOT BUILT, unstaged): a Python override may now
  take and give a list or set. ListExpert.handOver/handBack (by the
  address of the C++ list; a list given by reference, as 'const
  QStringList &', is still refused); ClassGenerator.findHandedWhere
  writes where the kind is ('QList|QtCore:QUrl', 'QList|text',
  'QSet|number:quint32'); CuteMixin._findListKind, _cuteOfHanded and
  _handBack take 'list', and a list, tuple, set or frozenset of Python
  is taken back too. Test: test_lists_handed_over_and_back (47 of 47
  CuteMixin + QSet tests OK here on one core). Of the 328: 243 pass a
  list by value or const & and close where the kind exists and nothing
  else blocks; 33 are maps (MapExpert has no handOver yet), 12 a list
  to fill (non-const &), 2 give a list by reference, 21+ misfiled
  QByteArray. Needs the generator run of the cycle's gcloud step.

- Cycle 1, more (his "more more more!" 2026-12-02; NOT BUILT, unstaged;
  the generator parts need the cycle's gcloud run to be seen at all):
  - Maps handed to and from a Python override (33 of gap category 3):
    MapExpert.handOver/handBack, ClassGenerator._findMapWhere
    ('QMap|str|QtCore:QVariant'), CuteMixin._findMapKind; a dict is
    taken back too. Test test_maps_handed_over_and_back.
  - A list, set or map Qt takes to change ('QStringList &result'):
    FunctionPlan._planFilled, kind 'filled': passed by its C++ list,
    given back after the result as Qt left it (as 'QString &' is), so
    a list of Python works too. Was "names 'QStringList', which has no
    cute class yet" (the reason was wrong).
  - Gap category 11, enums at the top of a part, inside no class or
    namespace (48 enums, ~130 items: QtMsgType, QCborTag, QDtlsError,
    QSSG*): new TopEnumGenerator writes PART/_top_enums.py, which
    PackageGenerator lists ('from cutienator.QtCore import QtMsgType',
    as PySide6); CuteName.findEnumEntry/findWhere name them.
  - Names a class has from a base, as 'QFile::FileTime' for Qt's
    'QFileDevice::FileTime' (~19 items):
    RitualGenerator._followAliases asks _findInheritedName.

## Log

- 2026-12-08 afternoon, the public-only course carried out (his
  decision of the morning; his answers of the day: rewrite hand work
  leaning on private API on public API, "agreed"; QMetaSequence::Iterable
  and QMetaAssociation::Iterable with their iterators count as public,
  "Include those particular objects"). Tooling: those six classes
  public; private data members closed (FieldExpert) with their Field and
  accessors (ClassGenerator); names looked up in the class's scopes first
  (RitualGenerator._findClosedClass: 'State' of QValidator::validate is
  QValidator::State; 41 public functions had been closed wrongly, as
  QIcon.addFile and QAbstractItemView.state); a private override of a
  public or protected base virtual stays open (QAbstractListModel's
  columnCount and parent, QHttpServer's handleRequest: every list model
  had turned abstract); ctypes brought in for a 'const char *' data
  member; list aliases looked up in the class's scopes
  (QComponentVector). Hand work: dropped where Qt has a public way
  (fastTryLock*, QGraphsTheme's QML lists, setTextureFunctions,
  QAbstractFormBuilder's DomProperty members); rewritten on Qt's public
  templates with a C++ lambda (QMetaObject.invokeMethod with a function,
  QHttpServer's handlers and its rule's constructors, QAbstractOAuth2.
  setNetworkRequestModifier, QGrpcInterceptorChain.add and set by
  CuteInterceptorOf<Mask>); Qt's public ordering constants as class
  values; QLatin1Char on unicode(); QTimer.singleShot with Qt's inline
  timer-type rule. Class run 6 on gcheap (~/cutienator-pub6): Summon
  73/73, nothing left out; 2,126 modules import; suite 1,284 tests,
  11 errors after the last mends, each waiting on his call; 146 tests
  of private API to archive/tests. Archived: 6,985 class files and
  8,277 ritual files; 2,343 and 2,293 stay. Open for him: tmp/keep/public_only/
  kept_on_private_20261208.md (members kept by hand on private API, the
  public functions whose hand code calls private helpers, and 54 ritual
  files that still need a private header, most for Qt's private feature
  switches or code copied from Qt's source).

- 2026-12-08, the four horsemen run 47971961116 on 4e4a99c79 (the
  mends below): every target file built again, Linux 147, macOS 145,
  Windows 145; left out Linux 128, macOS 110, Windows 110, the only one
  new S13. So S10, S11 and S12 hold. Intel Mac lost its runner 49
  minutes into the compile ("lost communication with the server"); he
  started it again, and the second try went through: 145 of 145 built,
  110 left out, the same rituals as macOS, the bridges' 45 tests OK.
  Every ritual left out, on all four systems (128, 110, 110, 110),
  lies in a ritual file the public-only course moves to archive/. Then his decision of the same
  day: the rituals
  concern Qt's public content only (private/, qpa/, rhi/, ssg/, spi/
  out; private access only case by case, as Signal/Slot), which pauses
  this ledger; see tmp/keep/public_only/look_first_20261208.md.

- 2026-12-08, the scrolls of the full four horsemen run 47950941158
  (0c5a4b39d) read: Linux, macOS, Intel Mac green, Windows red. Three
  target files not built, each for one ritual file: QtNetwork on
  Windows (S10: copied Qt lines defining what Qt6Network.dll exports),
  QtWidgets on macOS and Intel Mac (S11: ritual_meta_type_
  QTableWidgetPrivate needs QAbstractScrollAreaPrivate, which macOS's
  QtWidgets does not export). On Windows 28 ritual files left out whole
  (218 rituals) for their ritual_meta_type_X (S11). Summon gave up the
  two parts because it did not read the linker's line naming the object
  file (S12). Mended, not yet on the four systems: the two lines out of
  q_network_interface_manager.cpp; the 28 rituals fenced off where
  refused ('#if !defined(Q_OS_WIN)', QTableWidgetPrivate's also not on
  macOS), checked here for QtNetwork and QTableWidgetPrivate with
  clang's MSVC target and lld-link against Qt's Windows kit (the other
  27 are of parts the kit here lacks); Exorcist.readLinkerRefusal reads
  lld-link's 'defined at' and Apple's object file alone (two tests).
  29 lines in by_hand.txt. S9 gone on all four. New: S13 on Linux.

- 2026-12-07, evening and night, ONE finishing class run bringing in
  the day's tooling (his order: the words by hand, the tooling, then
  one class run, "we gotta get more done per class run"): the bound
  twins of ClassText (181 names; a static signature a bound one of the
  name already takes gets none, so QMetaType.create(int) has no twin);
  the words for functions Qt calls itself ('memory', 'chars', 'bytes'
  with 'length', 'buffer', 'number given back', in the one shape his
  "One shape" asked: a program writes them as Python calls them), by
  RitualGenerator's CuteClassExpert and type experts and ClassText, with
  RetakeExpert now putting the Cute++ class into the 261 shipped ritual
  files that lacked it; ClassGenerator keeping every line written by
  hand (the heading says what; a meeting of hand work and new output is
  logged, the hand wins; a real class file is never replaced by a
  stand-in); the move onto worktoy 1.3.0.dev5's WAIT (MetaCute.WAIT,
  late-name tables in each part's __init__.py, CuteSpace's own waiting
  removed; abstract overloads at a class made later are now enforced);
  and a rule in Ugly ('standOn') so a C++ iterator is always removed
  before the iterable it reads, which a collector crash showed.
  The run: 8,813 classes, 25 stand-ins (as before), 121 meetings, 698
  lines of ClassGenerator's own text written differently and none of
  hand work lost (before the mend a class run lost 7,399 lines in 426
  files); RetakeExpert changed 6,936 ritual files. Mended by hand
  after it: 13 ritual files whose MetaTypeExpert ritual the linker
  refused (Qt exports what QMetaType::fromType needs of those classes
  nowhere; Summon then dropped the file whole), two class files where
  two abstract overloads became one signature (QGStreamerInterface,
  QSSGSceneDesc::PropertyCall), QtCore's package (the collator classes
  gcheap's readings lack).
  Checked on gcheap: Summon 147 of 147 target files, 132 rituals left
  out as before; every part imports (the two old QtDataVisualization
  modules aside); suite 1,425 tests, OK, 105 skipped. Target files
  brought home (the old ones in tmp/scratch/targets_before_class_run).
  Not checked: QtCoap, QtMqtt, QtOpcUa (gcheap's Qt lacks them; their
  changed ritual files are compiled first by the four horsemen).
  Public, before -> after: static through an object 96 -> 1; abstract
  classes 67 -> 48; functions Qt calls itself (cause not recorded,
  raw memory, numbers by reference, native handles, pointers to
  pointers) 112 -> 29. Total 7,543 -> 7,166 (597 -> 394 public; the
  tree before the run measures 593 public by the mended sorter, which
  no longer counts QByteArray as a list).

- 2026-12-07, batch 4 (his word after a compaction: "Please continue
  with more agents"): 346 public items in 184 class files, 28 groups
  sharing no file, a writer and then a reviewer each, all on Opus (56
  agents, 11.6 million tokens, 1 hour 40 minutes). Public, before ->
  after: conversion operators (30) 43 -> 2, as 'int(a)', 'bytes(a)',
  'str(a)', 'B(a)' and B taking an A (its '__implicit_from__');
  QtTaskTree's '!', '&&', '||' as '~a', 'a & b', 'a | b'; leans on
  what is not exported (1) 19 -> 1 and not exported (5) 66 -> 52, the
  code copied from Qt's source by hand; lists and maps not made (3) 92
  -> 29, among them seven new specializations by hand; enums with no
  class (11) 24 -> 0; the compiler refuses (10) 18 -> 14; QQmlListProperty
  (13) 16 -> 0, QMatrix3x3 (8) 11 -> 1 and QFuture (28) 3 -> 2, the
  three written whole by hand as cute classes (QtQml/_q_qml_list_
  property.py, QtGui/_q_matrix3x3.py, QtCore/_q_future.py); smart
  pointers (4) 21 -> 19. Row 31 was NEVER a gap: the group writing it
  found that the door of CuteSpace (DoorNumber, 2026-11-18) hands a
  member of Qt::ItemDataRole or a join of Qt::AlignmentFlag over as its
  number, and did so when I counted the row on 2026-12-06; my count was
  wrong. The agents wrote the enum forms out all the same (they show in
  the docstrings, and QtPdf refuses a member of another enum); the
  measure counts the row no more.
  What stays (66 after review, reasons in
  tmp/keep/gaps/outside_findings_20261207b.json, with the 120 findings
  outside the groups' files, NOT fixed): functions Qt declares and
  defines nowhere (QRangeModelImplBase's 31 quasi-virtual functions,
  the QNX devices of QtRemoteObjects, QWaylandOutput's
  physicalSizeFollowsSize, Qt3DCore::QGeometryView's geometry factory,
  ...); Qt's own d pointers (data_ptr, d_func), as the ledger's ruling
  (b) says; classes that live only inside a plugin or
  libQt6DesignerComponents (the six stand-ins, QDesignerComponents);
  QJSList, protobuf messages, QtTaskTree's Storage.
  207 by_hand lines merged; 25 test files tests/test_ledger_by_hand_*.py.
  Checked on gcheap: Summon of every part, 147 of 147, 132 left out as
  before (none of the new rituals); suite 1,440 tests, 108 skipped, after
  four old tests were mended by hand: three expected QFuture's stubs to
  stay, and one counted a call Python's garbage collector made meanwhile.
  Target files brought home.
  The same day, beside the batch, on his go: ClassGenerator's ClassText
  writes a bound twin for a static overload (row 32; the measure counts a
  name only while a static signature has no bound one: 181 names today,
  96 public, 180 of them get a twin at the next class run), with eight
  lines in CuteSpace that let a bound and a static function share a
  signature naming a late class, as worktoy lets them; and the words for
  functions Qt calls itself that hand over memory, numbers by pointer and
  native handles (QIODevice, QAbstractNativeEventFilter done whole; in
  tmp/scratch/virt, not yet in the tree, waiting for his answer on the
  shape).
  Total 7,789 -> 7,543 (831 -> 597 public).

- 2026-12-07, the scrolls of the full four horsemen run 47707590728
  (db62a2bfa, his commit of the evening) read: all four green, every
  target file built. Left out: Linux 128, macOS 111, Intel Mac 111,
  Windows 111. The three rituals of S8 are back in. The include lines
  without the version work on all four systems (8,300 ritual files),
  and the rituals written by hand for the Function Templates built
  everywhere, but one: ritual_method_list_QBluezConst (S9, mine of
  2026-12-06), taken out by hand. Not in that commit, so not yet on the
  four systems: the 343 stubs of the night batch (about 257 rituals).

- 2026-12-07, night, fourteen rows at once (his word "do more rituals!
  More agents (on opus tho), let's go!"): 343 public stubs in 160 class
  files, 33 groups sharing no file, a writer and then a reviewer each,
  all on Opus (66 agents, 12.4 million tokens, 2 hours 13 minutes).
  Public, before -> after: callbacks 44 -> 3; std types 28 -> 2; pairs
  and tuples 27 -> 3; values moved in 23 -> 4; QSpan 19 -> 0; numbers
  by reference 31 -> 20; pointers to pointers 15 -> 4; raw memory 33 ->
  31; smart pointers 35 -> 21; Vulkan 45 -> 7; native handles 21 -> 19;
  the compiler refuses 32 -> 18; Qt's code does not compile copied 80
  -> 2; odd cases 12 -> 5. (What is left in the rows of numbers, raw
  memory and native handles is mostly functions Qt calls itself, which
  are no stubs and were not in the batch.) Row 32 grew by one name.
  The rules, told to him with the result: a callable is any Python
  callable, kept as long as Qt may call it; std::string is bytes, the
  wide strings str, vectors and spans lists, optional None or the
  value, pairs and tuples tuples, durations timedelta; a value moved in
  is copied and Python keeps its own; a number Qt writes comes back
  after the result as a tuple; a reference into an object is a ctypes
  number at that address; a smart pointer is the cute object; a Vulkan
  or native handle is its whole number; a ritual the compiler refused,
  or code of Qt that did not compile copied, is written by hand so
  that it compiles on all four systems.
  About 257 rituals by hand in 117 ritual files, 33 test files
  (tests/test_stubs_by_hand_*.py). The reviewers repaired 148 findings;
  25 stubs stay with their reasons, and 111 findings outside the
  groups' files are kept, NOT fixed, in
  tmp/keep/gaps/outside_findings_20261207.json.
  Checked on gcheap: Summon of every part, 147 of 147, none of the new
  rituals left out (132 as before); suite 1,208 tests, all pass, 80
  skipped; each of the 33 new test files alone passes. Here, on the
  target files brought home: 1,208, the one known D-Bus failure, 163
  skipped. Found on the way: the first application a whole run makes
  is a QCoreApplication (an old test), so tests that need a
  QGuiApplication or a QApplication cannot run in the whole suite; two
  of the new ones ended the run (Qt aborts). Mended by hand: 16 of the
  new test files now skip as a whole there, and run alone.
  Total 8,094 -> 7,789 (831 public).

- 2026-12-06 night, row 6, the rest of the public Function Templates:
  123 of the 136 by hand, in 72 class files (his wish the same evening:
  "I just kind of want to reach complete coverage from the rituals, so
  we can move on to the next phase", so no longer one kind to a
  message). Twelve groups sharing no file, a writer and then a reviewer
  each. The first run was on Fable and was stopped at his word (90% of
  his Fable limit) when 7 writers had finished; the 5 others and all 12
  reviewers ran on Opus. The rules, one for each kind met: a type in
  angle brackets is an argument after the values
  ('app.nativeInterface(QNativeInterface.QX11Application)'); a type
  taken from an argument is that of the value; a callable is any Python
  callable, kept alive as long as Qt may call it, its exception never
  lost; 'Args...' is '*args'; an array size is the length of the Python
  value; a helper ('...Impl', '..._helper') is written on the road of
  its public function; a template over a type with no cute form stays
  a stub. Left, 13: over QFuture (QFutureInterfaceBase.get,
  UnwrapHandler.unwrapImpl, one form of QHttpServer.responseImpl),
  QJSList (3), QGenericMatrix (QMatrix4x4.toGenericMatrix), QtTaskTree's
  Storage and QCustomTask (4), protobuf message classes (3).
  About 57 rituals by hand in 30 ritual files, 12 test files
  (tests/test_function_templates_rest_*.py). The reviewers repaired 62
  findings and named 62 more outside their files: kept in
  tmp/keep/gaps/outside_findings_20261206.json, NOT fixed, not counted.
  Checked on gcheap: Summon of every part, 147 of 147, none of the new
  rituals left out (132 left out in all: 121 method lists, 11 the
  linker refused); suite 1,038 tests, all pass, 62 skipped. Here, on
  the target files brought home from gcheap: 1,038, the one known D-Bus
  failure, 110 skipped.
  Row 6: 136 -> 13 public; rows 4, 7 and 10 lost 1, 2 and 2 on the way.
  Total 8,222 -> 8,094 (1,136 public).

- 2026-12-06 evening, row 6, the third kind of Function Templates: a
  type taken from the arguments, 37 of the 41 public by hand (his word
  for agents: one workflow, five writers each followed by a fresh
  reviewer that repairs; 4.1 million tokens, 71 minutes). The rule: the
  type is that of the value passed ('toScriptValue(5)' is
  'toScriptValue<int>(5)'); cutienator's sized numbers say width and
  sign; a type C++ writes in angle brackets is an argument after the
  values ('coerceValue(date, str)'); what Qt's enable_if refuses,
  Python refuses before C++. By group:
  - values of any type, 9: QJSEngine toScriptValue, toManagedValue,
    toPrimitiveValue, coerceValue; QDebug toString, toBytes;
    QModelRoleData setData; ResultStoreBase moveResult;
    QMediaCaptureSession setObject (by Qt's own setter of the class).
  - whole numbers, 9: QTypeRevision fromVersion, fromMajorVersion,
    fromMinorVersion, fromEncodedVersion, isValidSegment; QString arg
    for whole numbers; QRandomGenerator fillRange (both forms);
    QAnyStringView encodeType; QQuick3DExtensionHelpers isNull.
  - durations, 6: QMutex and QRecursiveMutex try_lock_for and
    try_lock_until, QSemaphore try_acquire_for and try_acquire_until:
    datetime.timedelta and datetime.datetime, through QDeadlineTimer.
  - QRhi ranges, 7: a pair of iterators is one iterable; the forms
    taking a list in braces came with them (row 15: 35 -> 28 public).
  - Qt's inner ones, 6 of 10: QJsonObject insertAt, QMetaType
    registerMutableView, QVariant canGetTypeFromVariant,
    EnableInternalData internalData, QRhiShaderResourceBinding
    serializeLayoutDescription, QWindowSystemInterfacePrivate
    toNativeTouchPoints.
  Left as stubs, 4: QFutureInterfaceBase::get (no cute QFuture, row
  28); QJSListForInIterator::init, QJSListForOfIterator::hasNext and
  next (no cute QJSList, which stands on QQmlListProperty, row 13).
  16 rituals by hand in 10 ritual files, 24 class files, 5 test files
  (tests/test_function_templates_{any_value, whole_numbers, durations,
  rhi_ranges, internals}.py, 40 tests). The reviewers repaired 49
  findings, among them a crash in ResultStoreBase.clear of QObject
  results and one in QString.arg with a base of 0 or 1.
  Checked on gcheap, which he made 32 cores this day ("You can use
  gcheap"): Summon of every part from the ritual files of the day, 147
  of 147 target files in 6 minutes, then of the five parts touched;
  every new ritual compiled and linked; suite 829 tests, all pass, 48
  skipped. Left out there: 121 method lists (S1) and 13 the linker
  refused (S7's 7, and 6 not seen on GitHub's Linux: QDecompressHelper
  4, QQmlJS::LoggerCategoryPrivate 2; cause not looked at yet).
  Row 6: 173 -> 136 public. Total 8,266 -> 8,222.
  Found by the reviewers, outside their files, NOT fixed, not counted
  in any row:
  - A cute object makes its C++ object at its first use, and nothing
    guards two threads doing that first use together: two C++ QMutex
    behind one cute QMutex (probe: 174 of 3000 with the switch interval
    at a microsecond). In cute/, one place.
  - A whole number too large for the C++ type is cut without a word:
    'QTimer.setInterval(2 ** 40)' sets 0, 'QPoint(2 ** 31, 0).x()' is
    -2147483648. Every cute function taking an int.
  - QMetaType.fromType and registerConverter (kind 2) refuse the sized
    numbers ("'quint32' has no QMetaType"); QVariant.fromValue refuses
    None and a member of an enum, which C++ takes.
  - QSemaphore.tryAcquire(n, timedelta), Qt's third template of that
    class, has no stub and no form; QString.arg's templates for a
    float and for text stay stubs inside the overloaded name.
  - ClassGenerator._keepByHand finds the place for a helper kept by
    hand by the first '  #  Python API' banner, which may be that of a
    class written inside the class (QRandomGenerator's '_findUIntRow');
    it carries few import lines; and a class run writes the class
    docstring anew, so the hand edits of "What exists" and "What to
    expect" of the hand batches go unless the files are put back whole
    after the run, as after the earlier finishing class runs.

- 2026-12-06, row 6, the second kind of the Function Templates talk: a
  type chosen at the call, all 23 public (his go, "yes go ahead", and
  for the expert "You pick a name for the expert and send it!"). In
  Python the type is an argument ('fromType<QColor>()' is
  'fromType(QColor)'). Nearly all stood on the QMetaType of a class,
  which Qt finds by name only once something registered it (QFileInfo,
  QList<int>, Qt::AlignmentFlag were unknown here; QVariant of a
  QFileInfo raised, a gap of the QVariant work of the morning).
  RitualGenerator: MetaTypeExpert (new) writes 'ritual_meta_type_<Class>'
  (QMetaType::fromType<T>()) for every class that is no QObject, and the
  meta-object ritual 'ritual_method_list_<Class>' for a class Qt marks
  Q_GADGET; ListExpert and MapExpert write 'meta_type' and
  'meta_sequence'/'meta_association' rituals for each specialization;
  ProbeExpert takes meta type rituals out first where the compiler
  blames no ritual; qmetatype.h is included where they stand. Sample
  runs on gcheap (QFileInfo, QLocale, QTimer, QColor, QUrl,
  QCameraPermission, QPaintDevice, QVariant, QEasingCurve; QObjectPrivate,
  QPlatformWindow, QPlatformTheme, QAbstractItemModelPrivate,
  QRhiBuffer): written as planned, the include lines without the
  version. By hand: the 23 cute functions (15 class files), the rituals
  of the hand list files, the namespaces' meta-objects
  (cute_namespace_meta_objects, 7 parts), registerConverter's converter,
  the result store's, QWaylandWindow's surface roles, QJSPrimitiveValue's
  20 operator rituals. Checked here against the Qt of this machine with
  the new rituals compiled into a side library: 54 of 54 calls.
  Tests: tests/test_function_templates_type_at_call.py (12, 7 skipped
  until the target files have the new rituals); suite 777, 1 failure
  (test_cute_d_bus_receiver, as before). Row 6: 196 -> 173 public.
  Total 8,289 -> 8,266.

- 2026-12-06, his go "Fix the RitualGenerator" (for Qt 6.12.1 and
  later patch releases): ritual files name the header files Qt keeps
  apart without the version, as Qt's own files do
  ('<QtCore/private/qobject_p.h>', not
  '<QtCore/6.12.0/QtCore/private/qobject_p.h>'); Summon already looks
  in the folder of the version it builds against. RitualGenerator:
  HeaderReader.dropVersion and isApartName (new); RitualFileExpert (the
  private list of the part, every include line, the lines kept out of
  the common header), ConditionExpert, RetakeExpert, RitualTester. The
  shipped ritual files, by hand ones and the 20 .mm included, rewritten
  by HeaderReader.dropVersion: 8,300 files, 20,753 lines, comments
  untouched. Checked here against the Linux kit: 19 files open the very
  same header files before and after (private, qpa, rhi, ssg,
  __has_include); the new test of lines kept apart agrees with the old
  on all 8,180 distinct include lines of the parts the kit has. Not run
  yet: a sample run (gcheap) and the four horsemen.

- 2026-12-06, the scrolls of the full four horsemen run 47644432407
  (d69e48741) read: every target file built on the four systems, all
  green. Rituals left out: Linux 233 -> 130, the other three 252 -> 113;
  S2 to S6 gone (no copied code dropped any more). Left: S1 (accepted),
  S7 now 7 (QQmlSignalNames::changedHandlerNameToPropertyName(
  QUtf8StringView), left out since 2026-12-05, was missed), and S8 (new,
  3 on each system): rituals RetakeExpert added in d69e48741 without the
  copy of Qt's code (QQStyleKitDelegateContainer delegateStyle and
  updateImplicitSize; RenderWidgetHostViewQtDelegateQuickAccessible::
  viewAccessible). Fixed by hand (by_hand.txt): the code copied from
  Qt's source (StyleKit compiled here against the Linux kit; WebEngine
  from qtwebengine-everywhere-src-6.12.0-beta2, checked by the four
  horsemen only). The smart-pointer helper rituals and the 1,017 ritual
  files RetakeExpert changed: nothing else left out. The 147 Linux
  target files brought home (the old ones in
  tmp/scratch/targets_before_20261206); suite 765, 1 failure
  (test_cute_d_bus_receiver, as before). The 2 handleTouchEvent rituals
  of dc7aa3d6f are not in them (after d69e48741).

- 2026-12-06, row 6, the first kind of the Function Templates talk:
  templates whose every parameter has a default are ordinary functions
  in practice; C++ calls them without '<>', and Python now does (his
  go, and "keep support for the deprecated function"). By hand:
  QWindowSystemInterface's 19 names (25 functions, handleCloseEvent,
  handleMouseEvent, ...), each calling the instance with DefaultDelivery
  (23 rituals were written by hand on 2026-11-25 with the Synchronous
  and Asynchronous ones, the 2 of handleTouchEvent added now, syntax
  checked here against the Linux kit), and QShortcut.parentWidget
  (deprecated by Qt, kept). Checked here offscreen against the target
  files of 2026-12-04: 27 calls, Qt delivered the key and mouse events;
  handleTouchEvent waits for the four horsemen. The other 19 such
  templates are private (QV4, QQmlDataBlob, ...). Row 6: 216 -> 196
  public. Tests: tests/test_qtgui_window_system_interface.py (4); suite
  765, 1 failure (test_cute_d_bus_receiver, as before). Total 8,309 ->
  8,289.

- 2026-12-06, after the Function Templates talk, his go "Implement
  QVariant by hand exactly this way": QVariant's templates fromValue and
  value written by hand on Qt's own run-time core, no new ritual (in by
  the QMetaType of the value's class, out as it is or converted by
  Qt's QVariant::convert, raising where Qt cannot), and
  QVariant.__cast_as__, so a value is taken wherever Qt takes a
  QVariant, as C++ takes it by 'operator QVariant()' of its class; a
  Python override may give the value itself (CuteMixin._handBack).
  Fixed on the way: CuteValue.toVariant asked Qt for the type by name
  before the value's part was open (Qt knows 'QColor' only once QtGui
  is). Row 6: 218 -> 216 public; row 30: 144 -> 78 (the 66 'operator
  QVariant()' covered; categoryOfOperator no longer counts them).
  Tests: tests/test_qtcore_q_variant_value.py (7), test_cute_cute_mixin
  test_values_handed_back_by_their_cast; suite 761, 1 failure
  (test_cute_d_bus_receiver, as before). Total 8,377 -> 8,309.

- 2026-12-06, the rest of what this session found, put in the table:
  row 31 (an enum where Qt takes 'int', 52: 'int role' of data/setData/
  setSortRole/setFilterRole of the models and items, 'int alignment' of
  setTextAlignment, QGroupBox, QSplashScreen; counting bytes, as
  QOpenGLPixelTransferOptions::setAlignment, left out). Comparing works
  ('role == Qt.ItemDataRole.DisplayRole'); only passing is refused.
  Row 32 (179 names with static and bound overloads, as QObject.connect,
  QString.compare, QFileInfo.exists, QDate.isValid): worktoy builds the
  static overloads into the dispatcher of the class only, where a bound
  overload shares the name; a worktoy rule, so the road goes through
  WorkToy. S7: the 6 rituals of functions Qt declares and defines
  nowhere, left out on all four systems by the short scrolls of
  2026-12-05 (known since 2026-12-05, in the Log then, not in that
  table). Not measured: 'BarRenderItemArray' (Qt's QList<QList<
  BarRenderItem>>) is made in _bar_render_item.py, but no file makes
  QList<BarRenderItem> (Qt's BarRenderItemRow), so that file and
  _bar_render_slice_item.py raise 'Qt has no list of BarRenderItem'
  at import (private, QtDataVisualization; as before the finishing
  class run). Total 8,146 -> 8,377 (public 1,285 -> 1,419).

- 2026-12-06, operators the class headings leave out with no stub
  ("an operator Python has no name for", 379 items) are counted now,
  found by CutiePy (ProjectFilesModel.data builds 'QVariant(QMetaType(
  QColor), address)' because 'QVariant(color)' is refused). They were
  never counted: count_stubs.py counts stubs, and these have none.
  gap_categories.py reads them (a fourth kind of item,
  categoryOfOperator); 198 are gaps:
  - row 30 (new), 144: 141 conversion operators (66 'operator
    QVariant()' of QColor, QFont, QBrush, QPen, QIcon, ...; 'operator
    int()' 6; 'operator QPointF()' 5) and 3 'operator!()' of a class
    with no '__bool__' (QPixmap: 'not pixmap' is always False in Python,
    where C++ asks isNull).
  - row 12, +43: steps and reads (++, --, *, ->) of iterators Python
    cannot walk otherwise: QTreeWidgetItemIterator, QTextBlock.iterator,
    QTextFrame.iterator, QDirListing.const_iterator, QSequential/
    QAssociative(Const)Iterator and the QtMetaContainerPrivate ones. The
    begin() and end() made real by hand on 2026-12-05 (QDirListing,
    QSequentialIterable, QAssociativeIterable, QtMetaContainerPrivate
    Sequence and Association) give an iterator Python can neither step
    nor read.
  - row 27, +8: QtTaskTree's '!', '&&', '||' (they make a Group; Python
    lets no class take 'not', 'and', 'or'), and compound assignments of
    a class with no Python method for them.
  - 181 not gaps: comparisons with nullptr, '==' written as
    operatorEqualsImpl where '__eq__' exists, '+=' and '++' where '__add__'
    exists, iterator steps of containers with '__iter__' (QJsonArray,
    QCborMap, ...), '->' of classes holding data, 'new', 'delete',
    '<<' of nullptr.
  Total 7,951 -> 8,146 (public 1,139 -> 1,285). 'operator bool()' is
  bound already ('__bool__').
- 2026-12-06, also found by CutiePy, not an item and so not in the
  table: an enum is refused where Qt takes 'int' (QTreeWidgetItem.setData
  with Qt.ItemDataRole.UserRole as the role), though C++ converts an
  unscoped enum to int by itself; CutiePy writes '.value'. The cute enums
  do not record whether Qt's enum is scoped (C++ converts only an
  unscoped one).

- 2026-12-06, gap category 4 (smart pointers) and the tooling fix
  RitualGenerator._findInScope, by the finishing class run on gcheap
  (85 min, 20 workers, tmp/keep/finish/gen/run_fin.sh): 8,813 classes,
  33 stand-ins (16 raised, all known: QDirListing for a heading of
  mine, fixed in the repository; the 8 QT_FT_*; 7 of
  kept_from_before.txt); RetakeExpert changed 1,017 ritual files, none
  raised. New: SmartPointerExpert, FunctionPlan._planSmart and
  _planGivenSmart, ClassText, CuteMixin _cuteShared, _sharedOf,
  _cuteTaken (3 tests). 171 ritual files got the rituals of the copies
  Python holds, 201 class files use them. The 98 class files kept by
  hand and the 16 of kept_from_before.txt were kept as the repository
  had them, and QtCore's package too (its hand exports). Samples
  checked on gcheap first: QFileDialogOptions.create/clone,
  QPlatformFileDialogHelper.options/setOptions, QGrpcClientBase
  call/streams/channel/attachChannel, Qt3D's texture data and aspect
  jobs, QFormDataBuilder.buildMultiPart. Every module imports (8,972;
  2 of QtDataVisualization raise as before the run). Suite here 753, 1
  failure (test_cute_d_bus_receiver, as before). Count
  (stubs_detail_20261206.tsv): 7,951 items, 1,139 public (was 8,198 /
  1,191); smart pointers 612 -> 395 (83 -> 36 public). Not built here:
  the four horsemen are the check of the ritual files.

- 2026-12-06: (1) Text Qt keeps the address of, not a copy: a cute
  object now keeps the bytes the rituals making its C++ object were
  handed, as long as it lives (Rituals.keepBytesIn, CuteMixin.
  _createUglySide). QLatin1String('delta') held other bytes before.
  Constructors of some 40 class files hand such bytes; Qt keeps the
  address in QLatin1String, QLoggingCategory, QMessageLogger,
  QMessageLogContext, QHashedCStringRef, QGenericArgument and the
  QSSGShaderKey classes. Not covered: a copy of such an object made in
  C++ outlives the bytes when the first cute object goes first; a
  function (not a constructor) after which Qt keeps the address.
  (2) RitualGenerator._findInScope checked on gcheap over all 148
  parts: 222 second names now lead to a type (213 to a class with a
  cute class, among them the iterators of QCborMap, QCborArray,
  QDomNodeList, QJsonArray's and QJsonObject's capitalized names, and
  many of QV4's private 'SuperClass' names; also enums, as
  QLocale::Territory, QMessageBox::Button). Sample written there:
  QCborMap 15 -> 5 stubs (the key-value ones left), QCborArray 7 -> 0,
  QDomNodeList 10 -> 4 (the reverse ones left). The rest shows at the
  next class run. (3) Row 6 renamed "Function Templates" (his word).
  Suite here 750, 1 failure (test_cute_d_bus_receiver, as before).

- 2026-12-05, short four horsemen of 521fee706 (20261205-1737): all
  green, target files Linux 19, macOS and Intel Mac 20, Windows 21 (of
  21), the bridges' tests 185 OK on each, Linux's real D-Bus programs
  27 of 27. The two WebEngine rituals that ask the compiler now build on
  every system. Left out besides the method lists of private classes
  (S1): only the 5 known gaps. Why the version check had failed
  (horsemen/webengine.txt): Qt WebEngine 6.12.0's own version header
  says 'QTWEBENGINECORE_VERSION 0x0601200' (and the same for Quick),
  the minor 12 written in decimal digits into a hexadecimal number, so
  it compares above any QT_VERSION_CHECK of Qt 6; never trust that
  macro. The deleted overload of runJavaScript was QJSValue's
  constructor from a pointer.

- 2026-12-05, gap category 12 (C++ iterators), by hand (his pick; his
  decision: Python's way where C++ has no class). A workflow, one fixer
  and one skeptical verifier per class file, none refuted; 21 class
  files edited, each in by_hand.txt. Made real (group a of the
  Triage): begin/end/find/insert/erase and their const forms of
  QCborMap, QCborArray, QAssociativeIterable, QSequentialIterable,
  QtMetaContainerPrivate::Association and ::Sequence, QDirListing,
  QVersionNumber, QDomNodeList, each giving the cute iterator class
  that was there already (QDirListing.const_iterator given its
  destructor ritual as '__delete_ritual__'). Added '__reversed__' to
  QByteArray, QByteArrayView, QString, QStringView, QLatin1String,
  QStringRef, QVersionNumber, QDomNodeList, XmlStringRef; '__iter__'
  to QVersionNumber, XmlStringRef, and (keys, as CuteMap) QCborMap and
  QJsonObject. rbegin and the like stay stubs saying Python's way. No
  dunder where the class has no function giving one element by its
  place: QRegion, QAnimationClipData, QChannel, QChannelComponent (they
  need a ritual for that; their stubs say so). QAssociativeIterator::
  value gives QVariantRef<>, not an iterator: misfiled, left. Checked
  here on one core: QCborMap insert, find, a walk from begin() to end()
  with erase, QVersionNumber list and reversed. Count
  (stubs_detail_20261205.tsv): 8,198 items, 1,191 public (was 8,280 /
  1,273); the iterators 150 -> 74 public (49 sort as iterators, 25
  stubs giving Python's way sort as unsorted). Seen on the way, not
  fixed: QLatin1String('delta') made from Python text holds garbage
  (toString() gives other bytes), a fault of the text handed over.

- 2026-12-05, scrolls of the four horsemen of 9219a7960 (20261205-0741):
  all green, every target file built (Linux 147, macOS, Intel Mac and
  Windows 145), the bridges' tests 45 OK on each, Linux's real D-Bus
  programs 27 of 27. Left out besides the method lists of private
  classes (S1): rituals and copied code in 35 ritual files, 23 of them
  new with the finishing class run. All 35 looked at by hand (a
  workflow: one fixer and one skeptical verifier per file; none
  refuted), 33 edited, each in by_hand.txt: copies RetakeExpert or an
  earlier run put in twice (QQC2::QCommonStyle, QQuickStyleItem,
  QQuickStyleItemScrollViewCorner, QWinOverlappedIoNotifier,
  QJpUnicodeConv), copied code wrapped in a system condition Qt's source
  has not (qCbrt of BezierEvaluator and FCurve, loadRulesFromFile,
  FDot16FixedDiv, qSafeFloatToQScFixed), code of functions Qt does not
  export copied (QDockAreaLayoutItem's copy constructor, which made the
  whole of q_dock_area_layout fail to link; localPort/peerPort of
  QBluetoothSocketPrivateBluezDBus; QUtf8::compareUtf8;
  QQmlValueTypeProvider's populate/createValueType), types spelled for
  every system (Sphere's Vector3D, QProcessEnvironmentPrivate::Map,
  QT_DIRENT), and rituals of functions a system lacks put under Qt's own
  condition (QMutexPrivate wait/wakeUp without futex, QUuid's quint128,
  QBluetoothServiceInfoPrivate on macOS, QWebEngine 6.12's missing
  printToPdfImpl). Known gaps kept, each a function Qt declares and
  defines nowhere: QQmlJS::LoggerCategoryPrivate ==/!=, QQuickTimeLine::
  sync, QWindowSystemInterface::handleExtendedKeyEvent(QInputDevice),
  QDesignerWidgetItem::subjectToStretch, ToolBarEventFilter::
  withinHandleArea; QQuickGraphsItem::calculateLabelRotation(float)
  dropped again. RetakeExpert no longer appends plain rituals to a file
  edited by hand (it had put that one back). Checked here: the 12 of
  QtCore, QtGui and QtWidgets compile for Linux and for Windows.

- 2026-12-04, gap category 3 (lists, maps, sets), the finishing class
  run on gcheap (96 min, 20 workers; tmp/keep/finish/gen/finish_run.py
  with RitualGenerator.retake). RitualGenerator: ListExpert takes
  QVector<T> and number aliases, lists of lists (QList<QList<X>>, as
  QBarDataArray; QList<QStringList> by hand in QtCore); MapExpert takes
  keys and values of any crossing and QMultiMap/QMultiHash (maps of text
  and numbers by hand in QtCore); RetakeExpert appends EVERY ritual the
  shipped file lacks (3,941 added, 1,433 files changed, 268 of them
  edited by hand: appended only). Every ritual is run from its part
  (Rituals.call is gone), which ends the name collisions between parts;
  the code names say 'specialization'. Run: 8,813 classes, 38
  stand-ins (21 raised: 6 of the cycle, fixed and written again with
  the 7 classes naming them; 15 as before: 8 QT_FT_*, 7 of
  kept_from_before.txt). The 89 Python files of by_hand.txt and the
  files of kept_from_before.txt were kept as the repository had them.
  Summon of every part on gcheap: 132 target files (15 parts need
  system libraries gcheap lacks: libpulse, libwayland-server, libnspr4,
  libpcsclite); left out: 137 method lists of private classes (S1), 4
  new rituals the compiler refuses (Qt3DRender::Render::Sphere takes
  Qt3D's own vector, not QVector3D; QFileSystemMetaData::
  fillFromDirEnt), and QtCore's time zone and collator files for want
  of ICU's headers on gcheap. Suite on gcheap 748 OK; here 748, 1 fail
  (test_cute_d_bus_receiver, as before the cycle). End to end on
  gcheap: 5 of 5 map calls, 5 of 5 list calls (QBarDataProxy.addRows of
  lists of Python; Qt's proxy needs its series first). Count
  (stubs_detail_20261204c.tsv): 8,280 items, 1,273 public, 7,007
  private (was 8,438 / 1,353); lists, maps, sets 167 -> 92 public, 528
  -> 376 in all. The hand files keep their stubs of the category until
  done by hand.

- 2026-12-04, gap category 14 QBindable DONE, by hand (his pick): the
  hand class QtCore/_q_bindable.py, QBindable on QUntypedBindable, made
  of a QObject and a property (QMetaProperty::bindable): value and
  setValue in the getter's types (numbers, text, enums and flags,
  QObjects, value classes, durations as a number), setBinding of a
  function of Python as a real Qt binding (a BindingFunctionVTable of
  ctypes functions; its reads of other bindable properties are the
  dependencies), setBinding of a taken binding. QUntypedBindable's
  templates onValueChanged, subscribe, addNotifier give the hand class
  QPropertyChangeHandler (a C++ QPropertyObserver calling the function).
  The 169 'bindable...' stubs of 67 class files give a QBindable
  (one-off script, each file in by_hand.txt). Checked here on one core:
  tests/test_q_bindable.py (7 tests) and QtCore, QtGui, QtNetwork,
  QtDBus by hand. Count (stubs_detail_20261204b.tsv): 8,438 items, 1,353
  public, 7,085 private (was 8,610 / 1,447): -172. Six QML binding items
  stay, under 'not exported' and smart pointers.

- 2026-12-04, D-Bus DONE: the short four horsemen of b8e474e0c and
  after all green on Linux, macOS, Intel Mac and Windows. Count today
  (tmp/keep/stubs/stubs_detail_20261204.tsv): 8,610 items, 1,447 public,
  7,163 private (cycle 1 left 8,602; +8 from new hand classes' stubs
  counted, none of D-Bus). Next: back to the table, one cause at a time.

- 2026-12-04, the short run of a5c61cc43: Linux and macOS green.
  Intel Mac: registering 'org.mpris.MediaPlayer2.cute<pid>' on the
  carrier failed: the path of a local socket is at most 104 bytes on
  macOS, and Qt puts it in the long $TMPDIR. The carrier's servers are
  now files of '/tmp/cutienator-dbus-USER' (0700), a name too long
  hashed with its name in 'HASH.service' beside it
  (DBusCarrier.serverFolder/serverNameOf); named pipes on Windows as
  before. Windows: all new tests green; test_occult_rituals compiled its
  made-up library with '-fPIC', which the target of Windows refuses, and
  exported nothing: fixed in the test.

- 2026-12-04, his "1 through 4" of what was left of D-Bus: (1) Property
  takes 'notify', as Qt's NOTIFY: a property changing with no setter
  called sends PropertiesChanged as its signal is emitted. (2) Where no
  D-Bus runs the names of the carrier's services are found (local
  servers: named pipes on Windows, files of Qt's temporary folder
  elsewhere, each probed): DBusNames, ListNames/NameOwnerChanged of the
  bus translator, 'interface()' gives CarrierBusInterface (Qt gives
  None), QDBusServiceWatcher's signals emitted. (3) callWithCallback by
  hand: the method named as text needs no @Slot, a function works,
  error method gets QDBusError. (4) Inhibit: ScreenSaver Inhibit and
  UnInhibit, org.freedesktop.PowerManagement (new translator), login1
  Inhibit giving a file closed to release (Inhibitions:
  SetThreadExecutionState on Windows, IOKit assertions on macOS).
  Tests: d_bus_serving_check 27 of 27 here, test_d_bus_bridge +2,
  test_d_bus_translators +1 (system means on Windows/macOS),
  test_cute_property +1. Windows/macOS untested until a run.

- 2026-12-04, his "finish dbus", items 1-4 (his order): (1) QDBusContext
  for slots of Python: who called, sendErrorReply, delayed replies, on
  D-Bus and over the carrier (DBusCall; hand QDBusContext, QDBusMessage
  replies, QDBusConnection.send); it crashed before. (2) Adaptors:
  QDBusAbstractAdaptor of Python, of a plain QObject too, with
  ExportAdaptors, signals relayed. (3) call/asyncCall(method, args...)
  with plain values (hand QDBusAbstractInterface, DBusRemote). (4)
  Translators send signals now (DBusTranslator); new: login1 sleep and
  shutdown, ScreenSaver lock (SessionEvents: hidden window on Windows,
  NSWorkspace on macOS), MPRIS of the system's players (MediaSessions:
  media sessions of Windows, Music and Spotify on macOS), the bus
  listing names (BusTranslator), a player of Python shown by the system
  (NowPlayingPublisher: Windows' media controls, macOS Now Playing).
  Tests: d_bus_serving_check (21 of 21 here), test_d_bus_bridge (+3),
  test_d_bus_translators (system means only on Windows and macOS); the
  extra 'native' and both workflows install the new packages.
  Found on the way: an exception raised in a slot while no loop of Qt
  ran (Python itself called into Qt) told Qt to quit, and Qt then ended
  every loop started later at once (QEventLoop.exec gave -1): only
  with a loop running is it told now (Rituals.keepException,
  _loopRuns), test_an_exception_with_no_loop_running.

- 2026-12-03 night, his word "add them": the scrolls of the full run
  (47139951222, 4118ef883) read: every target file on all four, all
  tests green (D-Bus where none runs 25 OK each, real programs 33 of 33
  on Linux). What Summon left out goes in the new table 'Left out on
  the four systems' (S1-S6); reader in the scratchpad, the zips in
  tmp/scrolls-*.zip.

- 2026-12-03, first short four-horsemen run of 32dffb470: macOS and
  Intel Mac pass every step. Windows: QtCore's target file was not
  linked: the regeneration of 2d927b7ef had put back copied code the
  hand had taken out of the three ritual files of the Windows file
  watcher (by_hand.txt 1110-1112), and lld-link refused the inline
  copies beside the one definition (ELF lets it pass, so Linux and
  macOS did not show it). Taken out again, checked with the Windows
  headers here. The regeneration does not keep code taken out by
  hand: open in the tooling. Linux: playerctl 15 of 15; notify-send
  0.8.8 there takes the service for one without actions though gdbus
  and dbus-monitor show it right; a recording of the bus is added.

- 2026-12-03, his wish (real programs in the tests): tests/
  d_bus_apps_check.py, run by tests.test_d_bus_apps and on Linux by a
  new step of both four-horsemen workflows (apt: dbus, libnotify-bin,
  playerctl). 'notify-send' talks to a notification service of Python:
  16 of 16 here (hints a{sv} with a byte, uint32 in and out, actions,
  ActionInvoked and NotificationClosed back). 'playerctl' against an
  MPRIS player of Python (two interfaces at one path, Metadata a{sv}
  with int64 and object path, volume set, seek): not installed here,
  first run on GitHub. Two gaps it hit, fixed: QTimer.singleShot took
  no Python function (Qt's functor templates, now by hand, four
  forms); a QCoreApplication no name held was removed by Python, and
  the next loop crashed (now kept as PySide6 keeps it; CuteMixin).

- 2026-12-03, his rule: PyObjC or PyWinRT missing fails only where used.
  cutienator.native.NativeLibrary.load brings in their modules at use
  and raises NotImplementedError naming the package; NativeWindow and
  the Windows toast use it, and the translator lets it through, not
  wrapped. Checked here, where neither is installed: cutienator, native
  and QtDBus load; test_native.test_library_missing. Then his "they have
  to be optional": pyproject.toml has them only as the extra 'native'
  ('pip install cutienator[native]'); his "drop them then": not in
  requirements.txt either; the workflows' test step tries to install
  them and warns on the run's page when pip cannot.

- 2026-12-03, his "Implement this please! Include testing this on
  windows and macOS as part of the four horsemen workflow": D-Bus code
  runs unchanged where no D-Bus runs. A QDBusConnection that is not
  connected: registerService, registerObject, connect and QDBusInterface
  go to the CARRIER (QtDBus/_d_bus_carrier.py: one QLocalServer per
  service and user, messages of _d_bus_wire.py, JSON with each value's
  D-Bus signature), for programs of cutienator; a service of the desktop
  goes to its TRANSLATOR (_d_bus_translators.py): notifications
  (_notifications_translator.py: a toast through PyWinRT on Windows,
  osascript on macOS). The exporter's logic is one core on plain values
  ('serveCall') under D-Bus and the carrier; DBusFault, DBusTyped,
  SignalEmitter new. Dependencies: winrt-Windows.UI.Notifications and
  winrt-Windows.Data.Xml.Dom on Windows. Both four-horsemen workflows
  build QtCore, QtNetwork and QtDBus and run test_native, test_d_bus_wire,
  test_d_bus_types, test_d_bus_bridge (a second program as service) and
  test_cute_qobject_removal; the step's result goes on the run's page.
  BUG FOUND AND FIXED: every QObject built on a value class with a
  destructor ritual (26 QIODevices: QFile, QBuffer, QProcess, sockets;
  8 more in QML/Quick) was destroyed twice when Python let go of it:
  crash at the next round of Qt's loop. CuteMixin gives a QObject no
  destructor ritual (Qt alone removes it); _cuteOwning refuses QObjects.
  gcloud: suite 708 OK, dbus_check 65/65, bridge tests pass; here too.
  Not yet: MPRIS and system events translators; the workflows not run.

- 2026-12-03, his "implement 1" (the systems' own libraries through
  PyObjC on macOS and PyWinRT on Windows): pyproject.toml and
  requirements.txt depend on pyobjc-core (macOS) and winrt-runtime
  (Windows), Python 3.9 or newer; new package cutienator.native:
  MainThread (a call from any thread runs in Qt's loop's thread, queued
  through a connection tied to the QCoreApplication), NativeTasks
  (awaits PyWinRT's operations beside Qt's loop: 'later', 'wait'),
  NativeValue (cutienator values as plain Python), NativeWindow (NSView
  or HWND of a widget). tests/test_native.py: 4 pass here, the one for
  the libraries runs on macOS and Windows only (release workflows).
  GAP FOUND: the cute QObject.moveToThread cannot be called: Qt 6.12
  declares it 'moveToThread(QThread*, Qt::Disambiguated_t =
  Qt::Disambiguated)' (QT6_DECL_NEW_OVERLOAD_TAIL); ClassGenerator made
  the tag a required argument of a WAIT type that never settles, so no
  signature is left. FINISHED BY HAND the same day (his rule: generated
  classes are finished by hand): QObject.moveToThread(thread), and
  QThread.wait() with Qt's default (wait for ever), which was missing
  too; test_native moves an object to a thread and back; a rerun keeps
  both (all 13 hand-kept files checked).

- 2026-12-03, his go "3,1,2,5,4", the rest of D-Bus: (3) QDBusInterface
  reads what the other program offers itself (QtDBus/_d_bus_remote.py,
  DBusRemote: 'Introspect' parsed, DBusTypes.hintOf of each signature),
  so every method can be called, structs included, arguments in exact
  types; (1) 'player.Volume = 0.5' sets a property of the other program
  (hand __setattr__), read-only raises AttributeError; (2)
  'method.later(callback, *args, failed=...)' (QtDBus/_d_bus_method.py,
  asyncCall and QDBusPendingCallWatcher); (5) 'ExportChildObjects': named
  children of an object of a program at the paths below (virtual object
  with SubPath), signals from their paths; (4) open files ('h',
  QDBusUnixFileDescriptor): given as a file of Python or a descriptor,
  taken as a new descriptor Python owns (hand file cute_d_bus_value).
  gcloud: QtDBus built, dbus_check 65 of 65 (part 12 with a second
  program, dbus_fd_client.py), suite 694 OK; target file brought home,
  65 of 65 here.

- 2026-12-03, his go: an object of a program with no class info 'D-Bus
  Interface' offers the interface Qt would name
  (DBusExporter.interfaceOf, a copy of qDBusInterfaceFromMetaObject of
  qdbusmisc.cpp, which Qt's library does not offer): the application's
  name and domain the other way round, then the class,
  'com.example.notes.Notes'; 'local.' without a name. Test
  test_d_bus_exporter; dbus_check part 9, 47/47 here.

- 2026-12-03, his "allow class HelloDesktop(**{...})": the keywords of
  a cute class statement are its class infos (MetaCute._findClassInfo,
  all but worktoy's own: '_...' and 'trustMeBro'), set before the
  method list is made, one pass; a value not text raises TypeException.
  Before, such keywords were swallowed silently by worktoy's _Chill.
  dbus_check's Notes uses it: 45/45 here.

- 2026-12-03, his design: class infos live in MetaCute,
  'setClassInfo' (joins, makes the method list again) and
  'getClassInfo' (the MRO's, own last); '@ClassInfo' (dict, '**' or
  keywords, as PySide6) only calls 'setClassInfo'. Slot tests and
  dbus_check 45/45 here; the full suite not run again (Python only).

- 2026-12-03, his "Let's do 1 to 3" (a program as a desktop service):
  an object of a program put on the bus by 'registerObject' is served
  by QtDBus/_d_bus_exporter.py (DBusExporter on QDBusVirtualObject;
  registerObject/unregisterObject kept by hand), typed by its hints
  (QtDBus/_d_bus_types.py): (1) sized numbers, cute 'quint32' and
  kin (cute/_cute_number.py, _sized_numbers.py); (2) 'Property'
  (cute/_property.py, as PySide6), Get/Set/GetAll and PropertiesChanged
  sent on each set; (3) structs ('Tuple[...]'), object paths, dicts of
  any key, several values back. Values are written by their signature
  (hand file QtDBus cute_d_bus_value: a meta-type made per signature,
  QDBusArgument's public writer). Several objects at one path, one
  interface each (MPRIS). gcloud: QtDBus built, dbus_check 45 of 45,
  suite 691 OK; target file brought home, the same passes here.

- 2026-12-03, his go on four D-Bus items: (1) a '@Slot' gives its value
  back by its return hint (QMetaMethodBuilder return type; Python puts
  the value in args[0], ritual_cute_slot_give); a wrong value raises
  TypeError here and the caller gets a D-Bus error (cuteMetaInvoke gives
  the place, QtDBus answers InternalError). (2) Signals and slots take
  bytes, lists and dicts (cute.CuteValue: 'List[str]' as QStringList,
  'List[int]' as QList<qlonglong>, list as QVariantList, dict as
  QVariantMap); what D-Bus packs comes plain (hand file QtDBus
  cute_d_bus_value). (3) QDBusInterface: methods and properties of the
  other program as attributes ('dbus.ListNames()'), kept by hand; an
  int is made the 'uint' a method takes. (4) '@ClassInfo' (as PySide6)
  names the D-Bus interface; signals of a Python object put on the bus
  go out. ClassGenerator keeps several new hand functions in order and
  the 'typing' names they use. gcloud: QtCore and QtDBus built, suite
  682 OK, dbus_check 31 of 31; the two target files brought home, the
  same passes here.

- 2026-12-03: the target files brought home (his standing order: after
  every gcloud summon, unasked). The stray QtGrpc in every target file
  FIXED at its cause: Qt's QtCore calls zlib ('uncompress'); under
  '--as-needed' the linker let go of zlib and took it from the copy of
  zlib inside the kit's QtGrpc. 'System.getKeptLibraries' (Linux: zlib
  between '--no-as-needed' and '--as-needed', before the Qt shared
  objects) in Summon.getLinkCommand; test in test_occult_summon. Relinked
  on gcloud (final7, 23 s): only QtGrpc and QtGrpcQuick name QtGrpc,
  suite 675 OK, dbus_check 18/18. Here: 118 of 151 load (the rest are
  parts of Qt not installed here), signal/slot tests and dbus_check pass
  on one core. Old ones kept in tmp/scratch/old_target_files_20261203.

- 2026-12-03, his "ok I accept!": slots of Python classes. 'Slot'
  (cute/_slot.py) marks a method, '@Slot' (types from the hints) or
  '@Slot(str)' (as PySide6; hints must agree), or each form of its
  '@overload' records. MetaCute puts them in the extra method list of
  the class after its signals (Signal._findClassList, codes '2'/'1' to
  ritual_cute_class_meta). The Cute++ class of every QObject hands each
  call of a method of an extra method list to cuteMetaInvoke of the hand
  file cute_slot_object, handed to it with the list
  (CuteClassExpert.writeClassMeta; 2,085 shipped files patched by
  tmp/keep/finish/gen/class_meta2.py): a signal is emitted, a slot goes
  to Python (Signal._callClassSlot), which calls the method of that
  name. Signal.connect still takes any function as before. Checked on
  gcloud: build 151 of 151 (left out exactly as final5), suite 674 OK
  (39 skipped), dbus_check 18 of 18 (another program calls a '@Slot'
  of a Python object put on the bus; an unmarked method is not there).
  bin/check_summon.py now builds the parts side by side (it built them
  one by one, each waiting on its precompiled header on one core).

- 2026-12-03, his "Fine fucking implement it": a D-Bus signal reaches a
  plain method of Python. QDBusConnection.connect and disconnect are
  kept by hand: a slot named as text ('1onChanged(QString)') and a
  function given as one (new overloads, as PyQt5 has) go through a
  DBusReceiver (QtDBus/_d_bus_receiver.py, Python only, no C++): a
  QObject whose one signal 'delivered(QDBusMessage)' Qt is given, which
  QtDBus hands any D-Bus signal. Types from the text, else the hints,
  checked at connect and on each signal (TypeError, where Qt drops it).
  ClassGenerator keeps several hand functions of one name an empty line
  apart, and a 'collections.abc' import. dbus_check 15 of 15 on gcloud,
  suite 669 OK (39 skipped). Slots in the method lists NOT built.

- 2026-12-02 late, his "ad 1 fix it, ad 2 avoid the staticMetaObject,
  ad 4 [decide]": (1) retake.py never writes a ritual file the compiler
  refuses (refusedBy: with copied code, then without, else the shipped
  file stays, 'did': 'kept'), and gives a file edited by hand no copied
  code; the 20 classes redone: 10 take their new rituals, 2 kept
  (QQmlValueTypeProxyBinding, QQmlListModelWorkerAgent::Sync: their
  Cute++ constructor). (2) qt_metacall names no staticMetaObject (a
  list Python made has no static_metacall; class_meta2.py, 2,085
  files); where Qt hides the method list of a class, its first object
  gives it (ritual_cute_meta_of back; Signal fallback). (4) QDBusReply
  (gap category 29, 10 public): hand cute class QtDBus/_q_d_bus_reply.py
  (value() RAISES for a failed call: my decision, he could not judge
  it), hand ritual file QtDBusRituals/cute_d_bus_reply, the ten
  functions kept by hand in _q_d_bus_connection_interface.py. Build
  151/151 (17 min); left out: the 124 method-list rituals (first
  object gives those lists now), and QRasterPaintEnginePrivate's file
  WHOLE (link: ~QRasterizerPrivate; HEAD versions of its files, so
  probably the part's common header; OPEN). Suite 663 OK on gcloud.
  dbus_check 11 of 13 (was 10): 2b a D-Bus signal reaches a Python
  signal (qt_metacall works), 3 QDBusReply serviceOwner; 2 (a Python
  method as the slot) waits for slots in the method lists (his signals
  design). Brought back; VM stopped. Reports in tmp/keep/finish/
  (final5_report.txt, final4b_report.txt).

- 2026-12-02 evening, CYCLE 1 RUN (gcloud fingen/final4, his "send it
  on gcloud"): 9,241 -> 8,602 items (public 1,658 -> 1,457, private
  7,583 -> 7,145). Gap category 3: 941 -> 569; 11: 206 -> 67; 9
  (abstract): 223 -> 136; 16: 81 -> 76. 8,942 modules import (0 fail);
  32 stand-ins. Six classes newly raised and were fixed in
  CuteClassExpert and redone (only_run): 'final' qt_metacall
  (QRemoteObjectSourceBase family: isMetaCallFinal), two QObject bases
  or a 'metaObject' data member (QSoundEffectPrivateSynchronous:
  isMetaObjectAmbiguous, also no method-list ritual), override types
  spelled in full (_spellFor) and overrides naming a class the tree
  does not know left out (_namesUnknownClass). retake.py: '<' -> '<='
  (constructors were dropped), appends list/set/map/method-list
  rituals. Linux build 151/151 target files; left out: 124
  ritual_method_list_X (staticMetaObject not exported for private
  classes; fails only when used) and 3 qt_metacall overrides
  (QDeclarativePlace*Model, same cause). 20 ritual files retake broke
  (copied code: lcAIV, redefinitions, incomplete types) kept as
  shipped, list fingen/regress4.txt on gcloud (QListViewPrivate,
  QTreeViewPrivate, QTableWidgetPrivate, QUtf8, QMutexPrivate,
  QLibraryPrivate, QTextHtmlParser, QSerialPortPrivate,
  QCborContainerPrivate, QRasterizer, QRasterPaintEnginePrivate, ...):
  their few new rituals fail when used; retake's bringCopies is the
  suspect. Suite on gcloud: 660 OK (39 skipped) after two test fixes
  (a Python int signal is 'qlonglong'; a bad signal type is refused by
  the class statement). Brought back into src/ (class files minus the
  9 of kept_from_before.txt, ritual files); libraries NOT brought back
  (Grpc NEEDED issue), so local tests run on stale libraries. Open:
  qt_metacall could tell its own list without staticMetaObject; the 20
  files; QDBusReply (29) waits on his answer about value().

- 2026-12-02: baseline measured, 9,241 items (1,658 public, 7,583
  private). Before it the same day: abstract methods with worktoy's
  `@abstract`, references Qt changes (QValidator.validate), CuteJoin,
  the full class run; public stubs went 1,416 -> 1,381.
