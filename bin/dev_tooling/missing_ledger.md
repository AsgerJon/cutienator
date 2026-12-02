# The ledger of what cutienator misses

Started 2026-12-02 on his word: "save this as a ledger that will be the
central focus of the next several sessions". Every item cutienator
misses, in one table, one row per cause. Work goes through it one
bucket at a time; each session starts here and ends by writing its
progress below.

## What is counted

An item is one of three things, public or private (a class file whose
heading says "Qt means X to be private" is private):

1. A stubbed function: a staticmethod of a class file that raises
   `NotImplementedError`; its docstring says why. 8,571 on 2026-12-02.
2. A function Qt calls itself that Python cannot take over yet: an
   entry of `__virtual_left_out__` in a class body. 645.
3. A whole class with no cute class, a stand-in (`UnsupportedMeta`).
   25 (counted in classes, not functions).

## How it is measured (here, one core, about a minute)

```sh
cd /home/AsgerJon/PycharmProjects/cutienator
taskset -c 7 python3 bin/dev_tooling/count_stubs.py src/cutienator \
  tmp/keep/stubs/stubs_detail_DATE.tsv
taskset -c 7 python3 bin/dev_tooling/bucket_all.py src/cutienator \
  tmp/keep/stubs/stubs_detail_DATE.tsv tmp/keep/stubs/unsorted_DATE.tsv
```

`bin/dev_tooling/bucket_all.py` sorts by the reason in the docstring
first, then, for a reason that only names a type, by the kind of that
type. The detail of
every stub (which class, which function, its reason) is in the `.tsv`.

## The ledger (baseline 2026-12-02, after the class run of that day)

| #  | Missing                                                    | Public | Private | Total | State |
|----|------------------------------------------------------------|-------:|--------:|------:|-------|
| 1  | Leans on something Qt's library does not export and that  |     19 |   2,799 | 2,818 | open  |
|    | has no code to copy                                        |        |         |       |       |
| 2  | Qt's code does not compile copied out of its .cpp file     |     80 |   1,135 | 1,215 | open  |
| 3  | Lists, maps, sets of kinds not made yet                    |    319 |     622 |   941 | open  |
| 4  | Smart pointers (QSharedPointer, unique_ptr, ...Ptr)        |     84 |     531 |   615 | open  |
| 5  | Not exported by Qt's library, and no code of it can be     |     66 |     527 |   593 | open  |
|    | copied                                                     |        |         |       |       |
| 6  | Template functions: a pattern, no single function          |    221 |     295 |   516 | open  |
| 7  | Other classes with no cute class yet                       |     70 |     263 |   333 | open  |
| 8  | Other templates with no cute class (QMatrix3x3, ...)       |     13 |     248 |   261 | open  |
| 9  | Abstract classes whose abstract methods cannot all be      |    100 |     123 |   223 | open  |
|    | handed over: no constructor                                |        |         |       |       |
| 10 | The compiler refuses the ritual as written                 |     36 |     177 |   213 | open  |
| 11 | Enums with no class to name them, or of a class the        |     61 |     145 |   206 | open  |
|    | generator fails to name                                    |        |         |       |       |
| 12 | C++ iterators                                              |    150 |      48 |   198 | open  |
| 13 | QQmlListProperty                                           |     16 |     161 |   177 | open  |
| 14 | QBindable (bindable properties)                            |     91 |      78 |   169 | open  |
| 15 | Standard-library types (std::string, vector, optional)     |     38 |      93 |   131 | open  |
| 16 | Methods Qt calls that Python cannot take over: cause not   |     27 |      54 |    81 | open  |
|    | recorded                                                   |        |         |       |       |
| 17 | Callbacks (std::function, function types)                  |     47 |      27 |    74 | open  |
| 18 | Pairs and tuples                                           |     27 |      43 |    70 | open  |
| 19 | Raw memory (void *, char *, uchar *)                       |     33 |      30 |    63 | open  |
| 20 | A number by reference or pointer (int &, qreal *)          |     31 |      25 |    56 | open  |
| 21 | QSpan (a view of memory)                                   |     19 |      36 |    55 | open  |
| 22 | Vulkan handles and lists                                   |     45 |       8 |    53 | open  |
| 23 | Pointers to pointers, references to pointers               |     15 |      29 |    44 | open  |
| 24 | Values moved in (&&)                                       |      2 |      34 |    36 | open  |
| 25 | Native handles of the system (EGL, GLX, Wayland, X11,      |     20 |      10 |    30 | open  |
|    | Windows, macOS, Android)                                   |        |         |       |       |
| 26 | Whole classes with no cute class (stand-ins, in classes)   |      6 |      19 |    25 | open  |
| 27 | Single odd cases                                           |      8 |       9 |    17 | open  |
| 28 | Futures (QFuture, QPromise)                                |      4 |      12 |    16 | open  |
| 29 | QDBusReply<T>                                              |     10 |       2 |    12 | open  |
|    | Total                                                      |  1,658 |   7,583 | 9,241 |       |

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

## Known limits of the sorting (check before working a bucket)

- The buckets are a first pass by the words of the reasons and the
  types. Before a bucket is worked, its items are looked at and the
  real cause named (his rule: say WHAT the problem is, and if it is
  one of our own assumptions, change that).
- Row 7 holds some enums and flags the generator fails to name, as
  `QCoapMessage::Type` and `QChartView::RubberBands`: they belong to
  row 11 once checked.
- Row 16: the class file does not say why a function Qt calls is left
  out; the generator's `_planCallback` knows. To be asked of it.
- Rows 12 and 14 have a Python way already (iterating a class with
  'at' and 'size'; a property's getter and setter); whether they stay
  stubs is his call.
- Rows 1, 2, 5 are mostly private classes: code Qt keeps in its
  libraries without a name. The road is copying from Qt's source
  (CopyExpert), his rule "supply virtuals, never drop".

## How the work goes (his rules)

- One bucket at a time, his pick. Say what it is in Python terms first.
- A generator change gets his word (samples first); a change that saves
  fewer than about 100 items is done by hand (by_hand.txt).
- Builds, summons and class runs on gcloud, announced in the chat, the
  VM stopped after; quick checks here on one core.
- After a bucket: measure again with the two commands above, write the
  new numbers into the table (State: done or the count left) and a line
  in the log below.

## Log

- 2026-12-02: baseline measured, 9,241 items (1,658 public, 7,583
  private). Before it the same day: abstract methods with worktoy's
  `@abstract`, references Qt changes (QValidator.validate), CuteJoin,
  the full class run; public stubs went 1,416 -> 1,381.
