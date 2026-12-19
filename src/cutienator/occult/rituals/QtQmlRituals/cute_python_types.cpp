//  Written by hand on 2026-12-16, whole, and kept by hand; see
//  bin/dev_tooling/by_hand.txt. Classes of Python as types of QML (the
//  ledger's P128), for 'qmlRegisterType' and its like, which are templates
//  of C++ taking a class of C++.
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
#include <atomic>
#include <functional>
#include <mutex>

//  The type of C++ a class of Python would have, were it one: 'Page *' for
//  its objects, and 'QQmlListProperty<Page>' for a list of them. Each is
//  that of QObject in everything but its name and its method list, as a
//  pointer is a pointer. Qt keeps the address of one for good.
struct CutePythonMetaType : QtPrivate::QMetaTypeInterface {
  const QMetaObject *cuteMeta;
};

static const QMetaObject *cuteMetaOf(
    const QtPrivate::QMetaTypeInterface *face) {
  return static_cast<const CutePythonMetaType *>(face)->cuteMeta;
}

static QMetaType cuteTypeLike(const QMetaType &model, const QByteArray &name,
                              const QMetaObject *meta) {
  const QtPrivate::QMetaTypeInterface *like = model.iface();
  //  The text is kept for good, as the type is.
  const QByteArray *kept = new QByteArray(name);
  return QMetaType(new CutePythonMetaType{
      {like->revision, like->alignment, like->size, like->flags, 0,
       meta ? &cuteMetaOf : like->metaObjectFn, kept->constData(),
       like->defaultCtr, like->copyCtr, like->moveCtr, like->dtor,
       like->equals, like->lessThan, like->debugStream, like->dataStreamOut,
       like->dataStreamIn, like->legacyRegisterOp},
      meta});
}

//  The two types of a class of Python, by its method list: the same ones
//  where it is registered under a second name.
struct CutePythonPair {
  QMetaType object;
  QMetaType list;
};

static CutePythonPair cutePairOf(const QMetaObject *meta) {
  static std::mutex guard;
  static QHash<const QMetaObject *, CutePythonPair> pairs;
  const std::lock_guard<std::mutex> locked(guard);
  const auto found = pairs.constFind(meta);
  if (found != pairs.constEnd())
    return *found;
  //  Qt takes two types of one name for the same: the number parts two
  //  classes of one name.
  const QByteArray name = QByteArray(meta->className()) + "_"
                          + QByteArray::number(pairs.size() + 1);
  const CutePythonPair made{
      cuteTypeLike(QMetaType::fromType<QObject *>(), name + "*", meta),
      cuteTypeLike(QMetaType::fromType<QQmlListProperty<QObject>>(),
                   "QQmlListProperty<" + name + ">", nullptr)};
  pairs.insert(meta, made);
  return made;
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

//  What 'ritual_cute_place_...' is handed: the function having QML let go
//  of an object as it goes.
extern "C" Q_DECL_EXPORT
void *ritual_cute_qml_element_end() {
  void (*end)(QObject *) = &QQmlPrivate::qdeclarativeelement_destructor;
  return reinterpret_cast<void *>(end);
}

//  What Qt keeps for a class of Python it makes objects of.
struct CutePythonMaker {
  int key;
  QObject *(*place)(void *memory, void *end);
};

static void cuteMakeInto(void *memory, void *userdata) {
  const CutePythonMaker *maker =
      static_cast<const CutePythonMaker *>(userdata);
  const CutePythonCreate create = cutePythonCreate.load();
  if (!create || !create(memory, maker->key))
    maker->place(memory, ritual_cute_qml_element_end());
}

//  Has a class of Python be a type of QML, as 'qmlRegisterType<T>' does for
//  one of C++: 'meta' is its method list, 'key' its number in Python,
//  'place' the ritual 'ritual_cute_place_...' of its Cute++ class, 'size'
//  and 'status' what 'ritual_cute_placed_size_...' gives. With no 'place',
//  as 'qmlRegisterUncreatableType<T>': QML knows the type, and says
//  'reason' to who would make one. Gives its number, or -1.
extern "C" Q_DECL_EXPORT
int ritual_cute_register_python_type(
    const QMetaObject *meta,
    int key,
    void *place,
    int size,
    int status,
    const char *uri,
    int versionMajor,
    int versionMinor,
    const char *qmlName,
    const QString *reason) {
  const CutePythonPair pair = cutePairOf(meta);
  CutePythonMaker *maker = nullptr;
  if (place) {
    maker = new CutePythonMaker{
        key, reinterpret_cast<QObject *(*)(void *, void *)>(place)};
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

      nullptr,
      nullptr,

      status,
      -1,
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

//  Has the one object of a class of Python be a singleton of QML: the one
//  at 'instance', as 'qmlRegisterSingletonInstance<T>' does, or, with none,
//  the one Python makes for each engine, as 'qmlRegisterSingletonType<T>'
//  does. Gives its number, or -1.
extern "C" Q_DECL_EXPORT
int ritual_cute_register_python_singleton(
    const QMetaObject *meta,
    int key,
    QObject *instance,
    const char *uri,
    int versionMajor,
    int versionMinor,
    const char *qmlName) {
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
      cutePairOf(meta).object,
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
//  Python by its method list, made and told to Qt now where it was not:
//  a class may use it before the class it holds is registered.
extern "C" Q_DECL_EXPORT
int ritual_cute_python_list_type(const QMetaObject *meta) {
  return cutePairOf(meta).list.id();
}

//  Gives the number of Qt's own type 'QQmlListProperty<QObject>', told to
//  Qt by its name now: QML looks the type of a property up by its name,
//  and Qt tells none of its lists by name before something asks its
//  number (2026-12-19, the ledger's P130).
extern "C" Q_DECL_EXPORT
int ritual_cute_object_list_type() {
  return QMetaType::fromType<QQmlListProperty<QObject>>().id();
}
