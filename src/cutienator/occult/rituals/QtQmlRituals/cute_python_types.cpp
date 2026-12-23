//  Written by hand on 2026-12-16, whole, and kept by hand; see
//  bin/dev_tooling/by_hand.txt; by hand on 2026-12-22 (the ledger's P210)
//  the parts of a class built on QQmlParserStatus or QQmlPropertyValueSource
//  beside its class of Qt, and attached objects; by hand on 2026-12-23 what
//  QML reads and writes past an object (P253) and the types of what a
//  property holds (P254). Classes of Python as types
//  of QML (the ledger's P128), for 'qmlRegisterType' and its like, which are
//  templates of C++ taking a class of C++.
//
//  What those templates do is fill a struct of 'QQmlPrivate' of Qt's public
//  header 'qqmlprivate.h' with what is known of the class, and hand it to
//  'QQmlPrivate::qmlregister'. A class of Python is known while the program
//  runs alone: its method list, made by 'ritual_cute_class_meta', and the
//  Cute++ class its objects are of. So the struct is filled here, as his
//  word of 2026-12-16 allows for this purpose and no other.
#include <QtCore/qglobal.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qhash.h>
#include <QtCore/qmetatype.h>
#include <QtCore/qobject.h>
#include <QtCore/qstring.h>
#include <QtQml/qjsengine.h>
#include <QtQml/qqml.h>
#include <QtQml/qqmlengine.h>
#include <QtQml/qqmllist.h>
#include <QtQml/qqmlparserstatus.h>
#include <QtQml/qqmlproperty.h>
#include <QtQml/qqmlpropertyvaluesource.h>
#include <QtQml/private/qqmlmetatype_p.h>
#include <QtQml/private/qqmlpropertycache_p.h>
#include <array>
#include <atomic>
#include <cstddef>
#include <functional>
#include <mutex>
#include <new>
#include <utility>

//  The two types of C++ a class of Python would have, were it one: 'Page *'
//  for its objects, which 'ritual_cute_object_type' of QtCore makes, handed
//  over by its number, as a property of a program that holds one is of it
//  too (by hand on 2026-12-23, the ledger's P254); and 'QQmlListProperty
//  <Page>' for a list of them, that of QObject in all but its name. Qt keeps
//  the address of one for good. The same ones where the class is registered
//  under a second name.
struct CutePythonPair {
  QMetaType object;
  QMetaType list;
};

static CutePythonPair cutePairOf(int objectType) {
  static std::mutex guard;
  static QHash<int, CutePythonPair> pairs;
  const std::lock_guard<std::mutex> locked(guard);
  const auto found = pairs.constFind(objectType);
  if (found != pairs.constEnd())
    return *found;
  const QMetaType object(objectType);
  QByteArray name(object.name());
  name.chop(1);
  //  The text is kept for good, as the type is.
  const QByteArray *kept =
      new QByteArray("QQmlListProperty<" + name + ">");
  const QtPrivate::QMetaTypeInterface *like =
      QMetaType::fromType<QQmlListProperty<QObject>>().iface();
  const CutePythonPair made{
      object, QMetaType(new QtPrivate::QMetaTypeInterface{
                  like->revision, like->alignment, like->size, like->flags,
                  0, like->metaObjectFn, kept->constData(),
                  like->defaultCtr, like->copyCtr, like->moveCtr,
                  like->dtor, like->equals, like->lessThan,
                  like->debugStream, like->dataStreamOut,
                  like->dataStreamIn, like->legacyRegisterOp})};
  pairs.insert(objectType, made);
  return made;
}

//  What QML knows of a class, by its method list, made now where it is not
//  yet. QML has one for the whole program, and drops one nobody uses: kept
//  here, so that what is written into it stays. Qt has no public way to it.
//  Written by hand on 2026-12-23 (the ledger's P253).
static QQmlPropertyCache *cuteCacheOf(const QMetaObject *meta) {
  static std::mutex guard;
  static auto *kept =
      new QHash<const QMetaObject *, QQmlPropertyCache::ConstPtr>;
  const QQmlPropertyCache::ConstPtr cache =
      QQmlMetaType::propertyCache(meta, QTypeRevision());
  const std::lock_guard<std::mutex> locked(guard);
  kept->insert(meta, cache);
  return const_cast<QQmlPropertyCache *>(cache.data());
}

//  Has a class of Python that is a type of QML offer all its class of Qt has.
//  QML takes the version of the module of a type for that of the class it is
//  built on, and hides what a later Qt added to it, unless the program names
//  the version of each class of Qt below it too ('qmlRegisterRevision', which
//  takes classes of C++): 'activeFocusOnTab: true' was an error for an item
//  of a program, and 'item.mapToGlobal(0, 0)' no function. Written by hand on
//  2026-12-23 (the ledger's P255).
static void cuteOfferAll(const QMetaObject *meta) {
  QQmlPropertyCache *cache = cuteCacheOf(meta);
  if (!cache)
    return;
  int level = 0;
  for (const QMetaObject *each = meta; each; each = each->superClass())
    cache->setAllowedRevision(level++, QTypeRevision::fromVersion(254, 254));
}

//  The function Python gives for making an object: it makes one of the
//  class the number 'key' stands for, its C++ object at 'memory' by the
//  ritual 'ritual_cute_place_...' of its Cute++ class, and gives whether a
//  C++ object is there. With none, as Python ends, or where Python gave
//  none, as its '__init__' raised before, one no class of Python stands
//  for is made: QML uses what is there either way.
typedef bool (*CutePythonCreate)(void *memory, int key);
static std::atomic<CutePythonCreate> cutePythonCreate{nullptr};

//  The function Python gives for making the one object of a singleton, for
//  an engine: its address, or nothing where it made none.
typedef QObject *(*CutePythonProvide)(int key, QQmlEngine *engine);
static std::atomic<CutePythonProvide> cutePythonProvide{nullptr};

//  The function Python gives for making the value of a singleton that is a
//  value of JavaScript, for an engine: the address of a QJSValue Python
//  holds until it is copied, or nothing where it made none.
typedef const QJSValue *(*CutePythonValue)(int key, QQmlEngine *engine);
static std::atomic<CutePythonValue> cutePythonValue{nullptr};

//  Sets the three functions Python gives.
extern "C" Q_DECL_EXPORT
void ritual_cute_set_python_types(
    void *create,
    void *provide,
    void *value) {
  cutePythonCreate = reinterpret_cast<CutePythonCreate>(create);
  cutePythonProvide = reinterpret_cast<CutePythonProvide>(provide);
  cutePythonValue = reinterpret_cast<CutePythonValue>(value);
}

//  The functions Python gives for a class built on QObject and beside it on
//  QQmlParserStatus or QQmlPropertyValueSource: those the class of Python
//  writes, as 'CuteMixin._getTakenCall' makes them for every function Qt
//  calls itself. Each is handed the address of the QObject, and the place to
//  write 1 into for a call taken.
typedef void (*CutePartCall)(const void *object, int *taken);
typedef void (*CuteTargetCall)(const void *object, const void *target,
                               int *taken);

//  What Qt keeps for a class of Python it makes objects of: 'status' and
//  'source' are how far behind the beginning of the object the two parts
//  below lie, -1 where the class has none.
struct CutePythonMaker {
  int key;
  QObject *(*place)(void *memory, void *end);
  int status;
  int source;
  CutePartCall classBegin;
  CutePartCall componentComplete;
  CuteTargetCall setTarget;
};

//  The QQmlParserStatus and the QQmlPropertyValueSource of an object QML
//  makes of a class of Python (2026-12-22, the ledger's P210). In C++ each
//  is a part of the object, and QML finds it by how far behind the beginning
//  of the object it lies. The Cute++ classes a type of QML may be built on
//  have none, so each is made behind the object, in the same memory QML
//  reserved, and goes with it. 'cuteObject' is nothing where no object of
//  Python stands there, as its '__init__' raised before; it calls nothing
//  then, nor does it once Python has ended.
class CuteStatusPart final : public QQmlParserStatus {
public:
  CuteStatusPart(QObject *object, const CutePythonMaker *maker)
      : cuteObject(object), cuteMaker(maker) {}

  void classBegin() override { cuteTell(cuteMaker->classBegin); }

  void componentComplete() override {
    cuteTell(cuteMaker->componentComplete);
  }

private:
  void cuteTell(CutePartCall call) const {
    int taken = 0;
    if (cuteObject && cutePythonCreate.load())
      call(cuteObject, &taken);
  }

  QObject *cuteObject;
  const CutePythonMaker *cuteMaker;
};

class CuteSourcePart final : public QQmlPropertyValueSource {
public:
  CuteSourcePart(QObject *object, const CutePythonMaker *maker)
      : cuteObject(object), cuteMaker(maker) {}

  void setTarget(const QQmlProperty &target) override {
    int taken = 0;
    if (cuteObject && cutePythonCreate.load())
      cuteMaker->setTarget(cuteObject, &target, &taken);
  }

private:
  QObject *cuteObject;
  const CutePythonMaker *cuteMaker;
};

//  The objects with such parts, each with what Qt keeps for its class. Never
//  removed itself, as an object may go after everything else of the program.
static std::mutex cutePartsGuard;
static QHash<const QObject *, const CutePythonMaker *> &cutePartsOf() {
  static auto *held = new QHash<const QObject *, const CutePythonMaker *>;
  return *held;
}

//  How a Cute++ object QML made goes: QML lets go of it first, and then its
//  parts go, before the object itself does, as in C++.
static void cuteElementEnd(QObject *object) {
  QQmlPrivate::qdeclarativeelement_destructor(object);
  const CutePythonMaker *maker = nullptr;
  {
    const std::lock_guard<std::mutex> locked(cutePartsGuard);
    maker = cutePartsOf().take(object);
  }
  if (!maker)
    return;
  char *memory = reinterpret_cast<char *>(object);
  if (maker->source >= 0)
    std::launder(reinterpret_cast<CuteSourcePart *>(memory + maker->source))
        ->~CuteSourcePart();
  if (maker->status >= 0)
    std::launder(reinterpret_cast<CuteStatusPart *>(memory + maker->status))
        ->~CuteStatusPart();
}

//  The attached objects of classes of Python, as 'Host.level: 5' in QML sets
//  a property of the one of 'Host' (2026-12-22, the ledger's P210). QML asks
//  for one by a function of C++ of the class alone, taking the object it is
//  for, and tells the attached objects of one object apart by it. A class of
//  Python has no such function, so there is a row of them here, each asking
//  Python by its place in the row: 'key' is the number of the function
//  'qmlAttachedProperties' in Python, which gives the address of the
//  attached object, or nothing where it made none.
typedef QObject *(*CutePythonAttach)(int key, QObject *object);
static std::atomic<CutePythonAttach> cutePythonAttach{nullptr};

template <int Key>
static QObject *cuteAttachedOf(QObject *object) {
  const CutePythonAttach make = cutePythonAttach.load();
  return make ? make(Key, object) : nullptr;
}

//  How many functions 'qmlAttachedProperties' a program may have.
constexpr int cuteAttachedMost = 1024;

template <int... Keys>
static constexpr std::array<QQmlAttachedPropertiesFunc, sizeof...(Keys)>
cuteAttachedRow(std::integer_sequence<int, Keys...>) {
  return {{&cuteAttachedOf<Keys>...}};
}

static QQmlAttachedPropertiesFunc cuteAttachedAt(int key) {
  static constexpr std::array<QQmlAttachedPropertiesFunc, cuteAttachedMost>
      row = cuteAttachedRow(
          std::make_integer_sequence<int, cuteAttachedMost>());
  return key >= 0 && key < cuteAttachedMost ? row[key] : nullptr;
}

//  Sets the function Python gives for attached objects, None as Python ends,
//  and gives how many functions 'qmlAttachedProperties' there may be.
extern "C" Q_DECL_EXPORT
int ritual_cute_set_python_attach(void *attach) {
  cutePythonAttach = reinterpret_cast<CutePythonAttach>(attach);
  return cuteAttachedMost;
}

//  Gives the attached object of 'object' the function of the number 'key'
//  makes, the one QML uses, made now where there is none and 'create' says
//  so; else nothing.
extern "C" Q_DECL_EXPORT
QObject *ritual_cute_python_attached_of(
    QObject *object,
    int key,
    bool create) {
  return qmlAttachedPropertiesObject(object, cuteAttachedAt(key), create);
}

//  Says whether 'deleteLater' was called for an object, which Qt then
//  removes when it next goes through its events: an attached object QML
//  would go on using. Qt notes it in the QObjectData of its public header
//  'qobject.h', which a class built on QObject reaches.
struct CuteObjectReach : QObject {
  static bool goesLater(const QObject *object) {
    return (object->*(&CuteObjectReach::d_ptr))->deleteLaterCalled;
  }
};

extern "C" Q_DECL_EXPORT
bool ritual_cute_goes_later(const QObject *object) {
  return CuteObjectReach::goesLater(object);
}

//  What 'ritual_cute_place_...' is handed: the function having QML let go
//  of an object as it goes.
extern "C" Q_DECL_EXPORT
void *ritual_cute_qml_element_end() {
  return reinterpret_cast<void *>(&cuteElementEnd);
}

static void cuteMakeInto(void *memory, void *userdata) {
  const CutePythonMaker *maker =
      static_cast<const CutePythonMaker *>(userdata);
  const CutePythonCreate create = cutePythonCreate.load();
  const bool made = create && create(memory, maker->key);
  if (!made)
    maker->place(memory, ritual_cute_qml_element_end());
  if (maker->status < 0 && maker->source < 0)
    return;
  //  The object begins where its memory does: QML takes it so as well.
  QObject *object = static_cast<QObject *>(memory);
  QObject *told = made ? object : nullptr;
  char *begin = static_cast<char *>(memory);
  if (maker->status >= 0)
    new (begin + maker->status) CuteStatusPart(told, maker);
  if (maker->source >= 0)
    new (begin + maker->source) CuteSourcePart(told, maker);
  const std::lock_guard<std::mutex> locked(cutePartsGuard);
  cutePartsOf().insert(object, maker);
}

//  Reserves room for a part behind 'size' bytes: gives where it begins, and
//  adds it to 'size', which stays such that anything may lie behind it.
template <typename Part>
static int cuteReserve(int &size) {
  constexpr int most = static_cast<int>(alignof(std::max_align_t));
  const int place = (size + most - 1) / most * most;
  size = place
         + (static_cast<int>(sizeof(Part)) + most - 1) / most * most;
  return place;
}

//  Has a class of Python be a type of QML, as 'qmlRegisterType<T>' does for
//  one of C++: 'meta' is its method list, 'objectType' the number of the
//  type of its objects, 'key' its number in Python,
//  'place' the ritual 'ritual_cute_place_...' of its Cute++ class, 'size'
//  and 'status' what 'ritual_cute_placed_size_...' gives. 'classBegin' and
//  'componentComplete' are the functions Python gives where the class is
//  built on QQmlParserStatus beside its class of Qt, 'setTarget' the one
//  where it is on QQmlPropertyValueSource, and nothing else. 'attachedKey'
//  is the number of its function 'qmlAttachedProperties', -1 where it has
//  none, and 'attachedMeta' the method list of the class of its attached
//  objects. With no 'place', as 'qmlRegisterUncreatableType<T>': QML knows
//  the type, and says 'reason' to who would make one. Gives its number, or
//  -1.
extern "C" Q_DECL_EXPORT
int ritual_cute_register_python_type(
    const QMetaObject *meta,
    int objectType,
    int key,
    void *place,
    int size,
    int status,
    void *classBegin,
    void *componentComplete,
    void *setTarget,
    int attachedKey,
    const QMetaObject *attachedMeta,
    const char *uri,
    int versionMajor,
    int versionMinor,
    const char *qmlName,
    const QString *reason) {
  const CutePythonPair pair = cutePairOf(objectType);
  cuteOfferAll(meta);
  const bool hasStatus = classBegin && componentComplete;
  if (hasStatus)
    status = cuteReserve<CuteStatusPart>(size);
  const int source = setTarget ? cuteReserve<CuteSourcePart>(size) : -1;
  CutePythonMaker *maker = nullptr;
  if (place) {
    maker = new CutePythonMaker{
        key,
        reinterpret_cast<QObject *(*)(void *, void *)>(place),
        hasStatus ? status : -1,
        source,
        reinterpret_cast<CutePartCall>(classBegin),
        reinterpret_cast<CutePartCall>(componentComplete),
        reinterpret_cast<CuteTargetCall>(setTarget)};
  }
  QQmlPrivate::RegisterType type = {
      QQmlPrivate::RegisterType::CurrentVersion,
      pair.object,
      pair.list,
      place ? size : 0,
      place ? &cuteMakeInto : nullptr,
      maker,
      *reason,
      nullptr,

      uri,
      QTypeRevision::fromVersion(versionMajor, versionMinor),
      qmlName,
      meta,

      cuteAttachedAt(attachedKey),
      attachedMeta,

      status,
      source,
      -1,

      nullptr,
      nullptr,

      nullptr,
      QTypeRevision::zero(),
      -1,
      QQmlPrivate::ValueTypeCreationMethod::None,
  };
  return QQmlPrivate::qmlregister(QQmlPrivate::TypeRegistration, &type);
}

//  Has QML know a class a property of a program holds, by its method list and
//  the number of the type of its objects, where it does not yet: as
//  'qmlRegisterAnonymousType' does, a type with no name, of which QML makes no
//  object. Without it QML refuses 'host: Boy {}' for a property that holds a
//  Person, where Boy is a type of QML and Person, which it is built on, is
//  none ("unknown type"). A type registered later for the class takes its
//  place. It is in a module of its own: in that of the program Qt would take
//  its version for that of the class, and hide what a later Qt added to it.
//  Written by hand on 2026-12-23 (the ledger's P254).
extern "C" Q_DECL_EXPORT
void ritual_cute_qml_held_type(const QMetaObject *meta, int objectType) {
  const CutePythonPair pair = cutePairOf(objectType);
  if (QQmlMetaType::qmlType(pair.object).isValid())
    return;
  //  A class of Python has no function of moc; that of a class of Qt is what
  //  every type of Qt goes by too, and stays as it is.
  if (!meta->d.static_metacall)
    cuteOfferAll(meta);
  const QTypeRevision latest = QTypeRevision::fromVersion(254, 254);
  QQmlPrivate::RegisterType type = {
      QQmlPrivate::RegisterType::CurrentVersion,
      pair.object,
      pair.list,
      0,
      nullptr,
      nullptr,
      QString(),
      nullptr,

      "cutienator.held",
      latest,
      nullptr,
      meta,

      nullptr,
      nullptr,

      -1,
      -1,
      -1,

      nullptr,
      nullptr,

      nullptr,
      latest,
      -1,
      QQmlPrivate::ValueTypeCreationMethod::None,
  };
  QQmlPrivate::qmlregister(QQmlPrivate::TypeRegistration, &type);
}

//  Has the one object of a class of Python be a singleton of QML: the one
//  at 'instance', as 'qmlRegisterSingletonInstance<T>' does, or, with none,
//  the one Python makes for each engine, as 'qmlRegisterSingletonType<T>'
//  does. Gives its number, or -1.
extern "C" Q_DECL_EXPORT
int ritual_cute_register_python_singleton(
    const QMetaObject *meta,
    int objectType,
    int key,
    QObject *instance,
    const char *uri,
    int versionMajor,
    int versionMinor,
    const char *qmlName) {
  cuteOfferAll(meta);
  std::function<QObject *(QQmlEngine *, QJSEngine *)> provide;
  if (instance) {
    QQmlPrivate::SingletonInstanceFunctor one;
    one.m_object = instance;
    provide = one;
  } else {
    provide = [key](QQmlEngine *engine, QJSEngine *) -> QObject * {
      const CutePythonProvide make = cutePythonProvide.load();
      return make ? make(key, engine) : nullptr;
    };
  }
  QQmlPrivate::RegisterSingletonType type = {
      0,
      uri,
      QTypeRevision::fromVersion(versionMajor, versionMinor),
      qmlName,
      nullptr,
      provide,
      meta,
      cutePairOf(objectType).object,
      nullptr,
      nullptr,
      QTypeRevision::zero(),
  };
  return QQmlPrivate::qmlregister(QQmlPrivate::SingletonRegistration, &type);
}

//  int qmlRegisterSingletonType(const char *uri, int versionMajor, int
//      versionMinor, const char *typeName,
//      std::function<QJSValue(QQmlEngine *, QJSEngine *)> callback)
extern "C" Q_DECL_EXPORT
int ritual_cute_register_script_singleton(
    int key,
    const char *uri,
    int versionMajor,
    int versionMinor,
    const char *qmlName) {
  return qmlRegisterSingletonType(
      uri, versionMajor, versionMinor, qmlName,
      [key](QQmlEngine *engine, QJSEngine *) -> QJSValue {
        const CutePythonValue make = cutePythonValue.load();
        const QJSValue *made = make ? make(key, engine) : nullptr;
        return made ? *made : QJSValue();
      });
}

//  Lists of objects a class of Python offers QML, as a property of the
//  type 'QQmlListProperty[Page]' (the ledger's P130, written by hand on
//  2026-12-19, on his word of that day). The list is one of Python, which
//  the getter of the property gives; QML reaches it through the struct Qt
//  reads, whose six functions come to the function Python gives: 'asked'
//  says what, 0 to append 'item', 1 to count, 2 for the object at 'index',
//  3 to clear, 4 to replace the one at 'index' by 'item', 5 to remove the
//  last; 'key' names the property in Python, 'object' the object it is of.
//  It gives the count, or the address of the object, and else 0.
typedef qintptr (*CutePythonList)(QObject *object, qintptr key, int asked,
                                  qsizetype index, QObject *item);
static std::atomic<CutePythonList> cutePythonList{nullptr};

//  Sets the function Python gives for its lists; None as Python ends.
extern "C" Q_DECL_EXPORT
void ritual_cute_set_python_list(void *function) {
  cutePythonList = reinterpret_cast<CutePythonList>(function);
}

static qintptr cuteListAsk(QQmlListProperty<QObject> *list, int asked,
                           qsizetype index, QObject *item) {
  const CutePythonList call = cutePythonList.load();
  if (!call)
    return 0;
  return call(list->object, reinterpret_cast<qintptr>(list->data), asked,
              index, item);
}

static void cuteListAppend(QQmlListProperty<QObject> *list, QObject *item) {
  cuteListAsk(list, 0, 0, item);
}

static qsizetype cuteListCount(QQmlListProperty<QObject> *list) {
  return static_cast<qsizetype>(cuteListAsk(list, 1, 0, nullptr));
}

static QObject *cuteListAt(QQmlListProperty<QObject> *list,
                           qsizetype index) {
  return reinterpret_cast<QObject *>(cuteListAsk(list, 2, index, nullptr));
}

static void cuteListClear(QQmlListProperty<QObject> *list) {
  cuteListAsk(list, 3, 0, nullptr);
}

static void cuteListReplace(QQmlListProperty<QObject> *list,
                            qsizetype index, QObject *item) {
  cuteListAsk(list, 4, index, item);
}

static void cuteListRemoveLast(QQmlListProperty<QObject> *list) {
  cuteListAsk(list, 5, 0, nullptr);
}

//  Writes the struct of a list of Python into the place Qt reads a
//  property into: 'object' is the object the property is of, 'key' the
//  number of the property in Python.
extern "C" Q_DECL_EXPORT
void ritual_cute_python_list(void *place, QObject *object, qintptr key) {
  *static_cast<QQmlListProperty<QObject> *>(place) =
      QQmlListProperty<QObject>(
          object, reinterpret_cast<void *>(key), &cuteListAppend,
          &cuteListCount, &cuteListAt, &cuteListClear, &cuteListReplace,
          &cuteListRemoveLast);
}

//  Gives the number of the type 'QQmlListProperty<...>' of a class of
//  Python by that of its objects, made and told to Qt now where it was not:
//  a class may use it before the class it holds is registered.
extern "C" Q_DECL_EXPORT
int ritual_cute_python_list_type(int objectType) {
  return cutePairOf(objectType).list.id();
}

//  Has QML ask an object for the properties a cute class looks at first,
//  'words' as 'ritual_cute_checked_list' of QtCore takes them: one for each
//  property of the class of Qt 'meta' is the method list of. QML keeps the
//  function moc wrote for each class, and reads every property by it, and
//  writes what an animation or the first value of an object gives: all of it
//  past 'qt_metacall', where the Cute++ class asks. Without that function QML
//  goes by 'qt_metacall', for these properties alone. Nor does QML bind to
//  what moc says is bindable then, which would set it past its setter.
//
//  Written by hand on 2026-12-23 (the ledger's P253).
extern "C" Q_DECL_EXPORT
void ritual_cute_qml_by_metacall(const QMetaObject *meta, const char *words,
                                 int count) {
  const QQmlPropertyCache *cache = cuteCacheOf(meta);
  if (!cache)
    return;
  const int most = qMin(count, meta->propertyCount());
  for (int i = 0; i < most; ++i) {
    if (!words[i])
      continue;
    auto *data = const_cast<QQmlPropertyData *>(cache->property(i));
    if (!data || data->coreIndex() != i || data->isFunction() ||
        data->isAlias())
      continue;
    QQmlPropertyData::Flags flags = data->flags();
    flags.setIsBindable(false);
    data->setFlags(flags);
    data->trySetStaticMetaCallFunction(nullptr, 0);
  }
}

//  Gives the number of Qt's own type 'QQmlListProperty<QObject>', told to
//  Qt by its name now: QML looks the type of a property up by its name,
//  and Qt tells none of its lists by name before something asks its
//  number (2026-12-19, the ledger's P130).
extern "C" Q_DECL_EXPORT
int ritual_cute_object_list_type() {
  return QMetaType::fromType<QQmlListProperty<QObject>>().id();
}
