//  Written by hand on 2026-11-30: the link from a signal of Qt to a
//  function of Python, and the signals and slots a class of Python
//  declares, for 'cute.Signal' and 'cute.Slot' (the slots on
//  2026-12-03, the properties of 'cute.Property' on 2026-12-16, the
//  enumerating classes on 2026-12-22, the properties of Qt a cute class
//  looks at first on 2026-12-23). Kept as it is when the generator
//  runs again.
//
//  'CuteSlotFunctor' is a functor handed to Qt's public template
//  'QMetaObject::connect(sender, QMetaMethod signal, context, functor,
//  type)', as a lambda would be (Qt's public API alone, his decision of
//  2026-12-08: until then a slot object of Qt's own, 'QtPrivate::
//  QSlotObjectBase', connected by Qt's private 'QMetaObject::
//  connectImpl'). Qt keeps it with the connection, calls it with the
//  arguments of each emission, and destroys it when the connection goes,
//  which is when it is disconnected, or the sender or the context object
//  is destroyed. Calling it calls a function of C that
//  'Rituals.createCall' made of a Python function, with a key telling
//  Python which connection it is and the arguments as Qt hands them:
//  'args[0]' the place of a return value, never filled, 'args[i]' the
//  address of argument i. Destroying it calls another such function
//  with the key, so Python lets go of what it kept for the connection.
//
//  The extra method lists of the classes of Python are built by Qt's
//  QMetaObjectBuilder, which Qt keeps in a private header: Qt has no
//  public way to make a method list while a program runs (his word of
//  2026-12-08: Signal/Slot may use Qt's private parts where nothing
//  public does it). So is the struct QDynamicMetaObjectData, for the
//  properties of classes of Python and nothing else (his word of
//  2026-12-16, 17:23: "Please implement QDynamicMetaObjectData").
#include <QtCore/qglobal.h>
#include <QtCore/qobject.h>
#include <QtCore/qobjectdefs.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qmetatype.h>
#include <QtCore/qstring.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qlist.h>
#include <QtCore/qvariant.h>
#include <QtCore/private/qmetaobjectbuilder_p.h>
#include <QtCore/private/qobject_p.h>
#include <QtCore/qhash.h>
#include <QtCore/qmutex.h>
#include <QtCore/qpointer.h>
#include <array>
#include <atomic>
#include <cstddef>
#include <cstdlib>
#include <memory>
#include <mutex>
#include <utility>
#include <vector>

//  The function Python gives for a call: the key, and Qt's arguments.
typedef void (*CuteSlotCall)(void *key, void **args);
//  The function Python gives for the end of a connection: the key.
typedef void (*CuteSlotDrop)(void *key);

//  Whether Python has ended: its functions are gone then, and Qt still
//  removes objects, with their connections, as the program goes on to its
//  end. See 'ritual_cute_end_connections'.
static std::atomic<bool> cutePythonOver{false};

//  What a connection keeps for Python: the two functions and the key.
//  Python is told the connection ended when this goes, which is when Qt
//  destroys the functor holding the last reference to it: the
//  connection ended, or Qt refused it.
struct CuteSlotKeep {
  CuteSlotCall cuteCall;
  CuteSlotDrop cuteDrop;
  void *cuteKey;
  ~CuteSlotKeep() {
    if (!cutePythonOver.load())
      cuteDrop(cuteKey);
  }
};

//  An argument as Qt hands it to the functor: its address is all that is
//  taken, never its value, so its type is none of Qt's.
struct CuteSlotArgument {
  char cuteUnused;
};

template <std::size_t>
using CuteSlotPlace = CuteSlotArgument;

//  The functor of a signal of as many arguments as the sequence holds:
//  Qt hands argument i as a reference to the value at 'args[i + 1]', and
//  the functor gives Python those addresses again, after an empty place
//  for a return value.
template <typename Places>
struct CuteSlotFunctor;

template <std::size_t... I>
struct CuteSlotFunctor<std::index_sequence<I...>> {
  std::shared_ptr<CuteSlotKeep> keep;

  void operator()(const CuteSlotPlace<I> &... given) const {
    void *args[] = {
        nullptr,
        const_cast<void *>(static_cast<const void *>(&given))...};
    if (!cutePythonOver.load())
      keep->cuteCall(keep->cuteKey, args);
  }
};

//  A signal of more arguments than this is refused; no signal of Qt
//  comes near it.
constexpr std::size_t cuteSlotMost = 32;

typedef QMetaObject::Connection (*CuteSlotConnect)(
    const QObject *, const QMetaMethod &, const QObject *,
    std::shared_ptr<CuteSlotKeep>, Qt::ConnectionType);

template <std::size_t N>
static QMetaObject::Connection cuteConnectOf(
    const QObject *sender, const QMetaMethod &signal,
    const QObject *context, std::shared_ptr<CuteSlotKeep> keep,
    Qt::ConnectionType type) {
  return QMetaObject::connect(
      sender, signal, context,
      CuteSlotFunctor<std::make_index_sequence<N>>{std::move(keep)}, type);
}

template <std::size_t... N>
static constexpr std::array<CuteSlotConnect, sizeof...(N)>
cuteConnectTable(std::index_sequence<N...>) {
  return {{&cuteConnectOf<N>...}};
}

//  Python ends: no connection calls a function of it any more, nor tells
//  it that it is over.
extern "C" Q_DECL_EXPORT
void ritual_cute_end_connections() {
  cutePythonOver = true;
}

//  Connects the signal of the sender at a method index of its
//  meta-object to a CuteSlotFunctor of as many arguments as the signal
//  has, with the context object deciding the thread of the call and
//  ending the connection when it is destroyed. Gives a new
//  QMetaObject::Connection, false when Qt refused; the functor is then
//  destroyed already, and 'drop' was called. A signal of more than
//  'cuteSlotMost' arguments is refused the same way.
extern "C" Q_DECL_EXPORT
QMetaObject::Connection *ritual_cute_connect_slot(
    const QObject *sender,
    int signalIndex,
    const QObject *context,
    void *call,
    void *drop,
    void *key,
    int type) {
  static constexpr std::array<CuteSlotConnect, cuteSlotMost + 1> table =
      cuteConnectTable(std::make_index_sequence<cuteSlotMost + 1>());
  const QMetaMethod signal = sender->metaObject()->method(signalIndex);
  std::shared_ptr<CuteSlotKeep> keep(new CuteSlotKeep{
      reinterpret_cast<CuteSlotCall>(call),
      reinterpret_cast<CuteSlotDrop>(drop), key});
  const int count = signal.parameterCount();
  if (count < 0 || static_cast<std::size_t>(count) > cuteSlotMost)
    return new QMetaObject::Connection();
  return new QMetaObject::Connection(table[count](
      sender, signal, context, std::move(keep),
      static_cast<Qt::ConnectionType>(type)));
}

//  Gives a copy of the QString at the address of argument i.
extern "C" Q_DECL_EXPORT
QString *ritual_cute_slot_text(void **args, int i) {
  return new QString(*static_cast<const QString *>(args[i]));
}

//  Gives a new copy of the value at the address of argument i, made by
//  its meta-type, as 'new T(value)' would; the caller owns it. What is
//  known of an index is known of its copy (by hand on 2026-12-23, the
//  ledger's P237; see cute_kept_indexes.cpp).
void cuteIndexCopied(const QModelIndex *from, const QModelIndex *to);

extern "C" Q_DECL_EXPORT
void *ritual_cute_slot_copy(void **args, int i, int typeId) {
  void *made = QMetaType(typeId).create(args[i]);
  if (typeId == QMetaType::QModelIndex)
    cuteIndexCopied(static_cast<const QModelIndex *>(args[i]),
                    static_cast<const QModelIndex *>(made));
  return made;
}

//  Adds a property of a class of Python to its extra method list, from
//  its line, parted at the tabs: "p" and its name, its type, a letter for
//  each thing that can be said of it, and the signal telling of its
//  changes: the place of one among the signals of this list, the name of
//  one of a list this one is built on, or nothing. Such a name is noted
//  in 'places', and the place of its text used, once it is known there;
//  Qt then looks the signal up by its name, as it does where moc found
//  the NOTIFY signal of a property in a base class.
static void cuteAddProperty(QMetaObjectBuilder &builder,
                            const QList<QByteArray> &line,
                            QHash<QByteArray, int> &places) {
  const QByteArray said = line.value(2);
  const QByteArray notify = line.value(3);
  bool isPlace = false;
  int signal = notify.toInt(&isPlace);
  if (notify.isEmpty()) {
    signal = -1;
  } else if (!isPlace) {
    //  The text has to be among those of the list: as a class info.
    builder.addClassInfo("Cute Notify", notify);
    const int place = places.value(notify, 0);
    signal = static_cast<int>(IsUnresolvedSignal) | place;
    places.insert(notify, place);
  }
  QMetaPropertyBuilder made =
      builder.addProperty(line.value(0).mid(1), line.value(1), signal);
  made.setReadable(said.contains('r'));
  made.setWritable(said.contains('w'));
  made.setResettable(said.contains('e'));
  made.setDesignable(said.contains('d'));
  made.setScriptable(said.contains('s'));
  made.setStored(said.contains('t'));
  made.setUser(said.contains('u'));
  made.setConstant(said.contains('c'));
  made.setFinal(said.contains('f'));
}

//  Adds an enumerating class written in a class of Python to its extra
//  method list, as moc adds one C++ marks 'Q_ENUM' or 'Q_FLAG', from its
//  line, parted at the tabs: "e" and its name, a letter for each thing said
//  of it ('f' for flags, 's' for one whose names stay inside it, as those of
//  an 'enum class', 'w' for one of 64 bits), and each name with its number,
//  "Two=2", its bits read with no sign (2026-12-22, the ledger's P210).
static void cuteAddEnumerator(QMetaObjectBuilder &builder,
                              const QList<QByteArray> &line) {
  const QByteArray said = line.value(1);
  QMetaEnumBuilder made = builder.addEnumerator(line.value(0).mid(1));
  made.setIsFlag(said.contains('f'));
  made.setIsScoped(said.contains('s'));
  for (qsizetype i = 2; i < line.size(); ++i) {
    const QByteArray &each = line.at(i);
    const qsizetype place = each.lastIndexOf('=');
    const quint64 number = each.mid(place + 1).toULongLong();
    if (said.contains('w'))
      made.addKey(each.left(place), number);
    else
      made.addKey(each.left(place), static_cast<int>(number));
  }
}

//  The place of a text among the texts of a method list, as its
//  properties name them; 0, its class name, for one that is not there.
static int cutePlaceOfText(const QMetaObject *meta, const QByteArray &text) {
  const uint *table = meta->d.stringdata;
  const char *texts = reinterpret_cast<const char *>(table);
  const uint count = table[0] / (2 * sizeof(uint));
  for (uint i = 0; i < count; ++i) {
    if (QByteArrayView(texts + table[2 * i], table[2 * i + 1]) == text)
      return static_cast<int>(i);
  }
  return 0;
}

//  Gives the text of a class info as Python wrote it on one line: a line
//  break as a backslash and an 'n', a backslash as two (2026-12-20, the
//  ledger's P58).
static QByteArray cuteInfoText(const QByteArray &written) {
  QByteArray text;
  text.reserve(written.size());
  for (qsizetype i = 0; i < written.size(); ++i) {
    char each = written.at(i);
    if (each == '\\' && i + 1 < written.size()) {
      each = written.at(++i);
      if (each == 'n')
        each = '\n';
    }
    text.append(each);
  }
  return text;
}

//  Makes the method list 'ritual_cute_class_meta' gives.
static QMetaObject *cuteMakeClassMeta(const QMetaObject *superClass,
                                      const char *className,
                                      const char *signatures,
                                      QHash<QByteArray, int> &places) {
  QMetaObjectBuilder builder;
  builder.setClassName(QByteArray(className));
  builder.setSuperClass(superClass);
  for (const QByteArray &line : QByteArray(signatures).split('\n')) {
    const qsizetype tab = line.indexOf('\t');
    const QByteArray head = tab < 0 ? line : line.left(tab);
    const QByteArray tail = tab < 0 ? QByteArray() : line.mid(tab + 1);
    if (head.startsWith('2')) {
      QMetaMethodBuilder signal = builder.addSignal(head.mid(1));
      //  The names of its arguments, as 'Signal(int, arguments=[...])'
      //  gives them (2026-12-19, the ledger's P130).
      if (!tail.isEmpty())
        signal.setParameterNames(tail.split(','));
    } else if (head.startsWith('1')) {
      QMetaMethodBuilder slot = builder.addSlot(head.mid(1));
      if (!tail.isEmpty())
        slot.setReturnType(tail);
    } else if (head.startsWith('c')) {
      builder.addClassInfo(head.mid(1), cuteInfoText(tail));
    } else if (head.startsWith('p')) {
      cuteAddProperty(builder, line.split('\t'), places);
    } else if (head.startsWith('e')) {
      cuteAddEnumerator(builder, line.split('\t'));
    }
  }
  return builder.toMetaObject();
}

//  The extra method list of a class of Python: the method list of the
//  class it is built on, 'superClass', with the signals and slots the
//  class of Python adds, as Qt's QMetaObjectBuilder makes one: its class
//  name and one line for each method, its normalized signature after
//  its code as Qt's SIGNAL and SLOT write it: "2derp(int)" for a
//  signal, with the names of its arguments after a tab where it has them,
//  "2turned(int)\tnumber", "1onChanged(QString)" for a slot, and for a
//  slot giving a value the name of its type after a tab,
//  "1volume()\tqlonglong". A
//  line "c" names a class info, as Q_CLASSINFO does, its value after a
//  tab: "cD-Bus Interface\torg.example.Player". A line "p" names a
//  property; see 'cuteAddProperty'; a line "e" names an enumerating class;
//  see 'cuteAddEnumerator'. The signals come first,
//  as moc orders them: Qt takes the place of a signal among the methods
//  of its list for its place among the signals. One for each class of
//  Python, kept as long as the program runs, as moc's are. Its object
//  hands it to Qt from 'metaObject()' of its Cute++ class, which hands
//  every call of a method of it to 'cuteMetaInvoke'; see
//  'ritual_cute_set_class_meta'.
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_cute_class_meta(
    const QMetaObject *superClass,
    const char *className,
    const char *signatures) {
  //  The lists of numbers a signal or slot of Python takes, which Qt
  //  knows by name only once they are registered.
  qRegisterMetaType<QList<qlonglong>>();
  qRegisterMetaType<QList<double>>();
  QHash<QByteArray, int> places;
  QMetaObject *meta =
      cuteMakeClassMeta(superClass, className, signatures, places);
  if (places.isEmpty())
    return meta;
  //  A signal of a list this one is built on is told by the place of its
  //  name among the texts of this list, known once the list is made: it
  //  is made again with the places, its texts in the same order.
  for (auto it = places.begin(); it != places.end(); ++it)
    it.value() = cutePlaceOfText(meta, it.key());
  std::free(meta);
  return cuteMakeClassMeta(superClass, className, signatures, places);
}

//  Gives the place of the first property of an extra method list whose
//  signal Qt does not find, or finds with other arguments than none or
//  the value; -1 where there is none.
extern "C" Q_DECL_EXPORT
int ritual_cute_unnotified_property(const QMetaObject *meta) {
  for (int i = meta->propertyOffset(); i < meta->propertyCount(); ++i) {
    const QMetaProperty property = meta->property(i);
    if (property.hasNotifySignal() && property.notifySignalIndex() < 0)
      return i - meta->propertyOffset();
  }
  return -1;
}

//  The function Python gives for a call of a slot of a class of Python:
//  the object, the extra method list the slot is in, its place among
//  the methods of that list, and Qt's arguments ('args[0]' the place of
//  a return value, 'args[i]' the address of argument i). Python calls
//  the method of the object by its name, puts what it gives in
//  'args[0]', see 'ritual_cute_slot_give', and gives 0, or 1 when the
//  method raised. Set once; see 'ritual_cute_set_slot_call'.
typedef int (*CuteClassSlotCall)(QObject *object, const QMetaObject *meta,
                                 int place, void **args);
static std::atomic<CuteClassSlotCall> cuteClassSlotCall{nullptr};

//  Sets the function Python gives for a call of a slot of a class of
//  Python; with none, as Python ends, a slot is not called any more.
extern "C" Q_DECL_EXPORT
void ritual_cute_set_slot_call(void *call) {
  cuteClassSlotCall = reinterpret_cast<CuteClassSlotCall>(call);
}

//  Runs a method of an extra method list, called by its place among the
//  methods of the list 'meta', for the Cute++ class of every QObject of
//  Qt, which hands it each call Qt makes of such a method, by number:
//  a signal is emitted, as moc's code for a signal does; a slot is
//  handed to Python. Gives -1, the call taken, as moc's 'qt_metacall'
//  does for a method of its own; for a slot that raised in Python, the
//  place, so the caller sees the call failed, as QtDBus does, which
//  then answers the other program with an error.
static int cuteMetaInvoke(QObject *object, const QMetaObject *meta,
                          int place, void **args) {
  const QMetaMethod method = meta->method(meta->methodOffset() + place);
  if (method.methodType() == QMetaMethod::Signal) {
    QMetaObject::activate(object, meta, place, args);
    return -1;
  }
  const CuteClassSlotCall call = cuteClassSlotCall.load();
  if (!call)
    return place;
  return call(object, meta, place, args) ? place : -1;
}

//  The function Python gives for the properties of a class of Python: the
//  object, the extra method list the property is in, its place among the
//  properties of that list, what Qt asks for (0 its value, 1 to set it, 2
//  to reset it), and Qt's arguments: 'args[0]' the value, to be read or
//  to be written in place. Set once; see 'ritual_cute_set_property_call'.
typedef void (*CuteClassPropertyCall)(QObject *object,
                                      const QMetaObject *meta, int place,
                                      int asked, void **args);
static std::atomic<CuteClassPropertyCall> cuteClassPropertyCall{nullptr};

//  Sets the function Python gives for the properties of a class of
//  Python; with none, as Python ends, Qt reads each as an empty value.
extern "C" Q_DECL_EXPORT
void ritual_cute_set_property_call(void *call) {
  cuteClassPropertyCall = reinterpret_cast<CuteClassPropertyCall>(call);
}

//  Reads, sets or resets a property of an extra method list: called by the
//  Cute++ classes a type of QML may be built on, and by 'CuteObjectMeta' for
//  every other. 'meta' is the list of the class of the object, 'index' the
//  property's among all of them. Gives whether it is one of a class of
//  Python: every other goes on to Qt.
static bool cuteMetaProperty(QObject *object, const QMetaObject *meta,
                             QMetaObject::Call kind, int index,
                             void **args) {
  int asked = 0;
  if (kind == QMetaObject::WriteProperty)
    asked = 1;
  else if (kind == QMetaObject::ResetProperty)
    asked = 2;
  else if (kind != QMetaObject::ReadProperty)
    return false;
  if (index >= meta->propertyCount())
    return false;
  while (meta && index < meta->propertyOffset())
    meta = meta->superClass();
  if (!meta || meta->d.static_metacall)
    return false;
  if (const CuteClassPropertyCall call = cuteClassPropertyCall.load())
    call(object, meta, index - meta->propertyOffset(), asked, args);
  return true;
}

//  Puts what a slot of Python gives where Qt asked for it, 'args[0]',
//  a value of the meta-type 'typeId' Qt made there, replaced by a copy
//  of the value at 'value'. Nothing when Qt asked for none.
extern "C" Q_DECL_EXPORT
void ritual_cute_slot_give(void **args, int typeId, const void *value) {
  if (!args[0])
    return;
  const QMetaType type(typeId);
  type.destruct(args[0]);
  type.construct(args[0], value);
}

//  Gives a new QVariant holding a copy of the value at 'value', of the
//  meta-type 'typeId', as Python makes one of a number, a list or a
//  value of a class of Qt.
//
//  Of the address of a QObject it notes the object, so that Python can ask
//  later whether that is there still: a QVariant holds the bare address (by
//  hand on 2026-12-23, the ledger's P235). One entry for each address.
static QBasicMutex cuteHeldMutex;
static QHash<const void *, QPointer<QObject>> &cuteHeldObjects() {
  static auto *objects = new QHash<const void *, QPointer<QObject>>;
  return *objects;
}

//  See cute_kept_indexes.cpp (by hand on 2026-12-23, the ledger's P237).
void cuteIndexPacked(const QModelIndex *index);

extern "C" Q_DECL_EXPORT
QVariant *ritual_cute_variant_of(int typeId, const void *value) {
  const QMetaType type(typeId);
  if (value && type.flags().testFlag(QMetaType::PointerToQObject)) {
    if (QObject *object = *static_cast<QObject *const *>(value)) {
      const QMutexLocker locker(&cuteHeldMutex);
      cuteHeldObjects().insert(object, QPointer<QObject>(object));
    }
  }
  if (value && typeId == QMetaType::QModelIndex)
    cuteIndexPacked(static_cast<const QModelIndex *>(value));
  return new QVariant(type, value);
}

//  Whether the QObject at an address was noted above and is gone. Only for an
//  address no cute object stands for: another object may be there since.
extern "C" Q_DECL_EXPORT
bool ritual_cute_held_object_went(const void *address) {
  const QMutexLocker locker(&cuteHeldMutex);
  const auto found = cuteHeldObjects().constFind(address);
  return found != cuteHeldObjects().constEnd() && found->isNull();
}

//  Gives the number of the meta-type of a name, as "QList<qlonglong>";
//  0 for a name Qt does not know.
extern "C" Q_DECL_EXPORT
int ritual_cute_type_id(const char *name) {
  return QMetaType::fromName(name).id();
}

//  Gives the number of the meta-type of the address of an object of a class,
//  by its name, as "QTreeWidgetItem*", which a signal of a program hands
//  over. Qt knows one only where C++ code asked for it: one it does not know
//  is made here, as the compiler makes each, by that of a 'void *'. It is
//  there for good. Written by hand on 2026-12-23 (the ledger's P225).
extern "C" Q_DECL_EXPORT
int ritual_cute_pointer_type(const char *name) {
  if (const int known = QMetaType::fromName(name).id())
    return known;
  const QtPrivate::QMetaTypeInterface *like =
      QMetaType::fromType<void *>().iface();
  const QByteArray *kept = new QByteArray(name);
  return QMetaType(new QtPrivate::QMetaTypeInterface{
      like->revision, like->alignment, like->size, like->flags, 0,
      like->metaObjectFn, kept->constData(), like->defaultCtr, like->copyCtr,
      like->moveCtr, like->dtor, like->equals, like->lessThan,
      like->debugStream, like->dataStreamOut, like->dataStreamIn,
      like->legacyRegisterOp}).id();
}

//  The type of a property of a program that holds an object, as '@Property
//  (Shoe)': 'Shoe *', which C++ has of each class by itself. It is that of
//  'QObject *' in all but its name and the method list it tells, by which QML
//  knows what 'shoe.size: 12' sets, and refuses an object of another class.
//  Written by hand on 2026-12-23 (the ledger's P254).
struct CuteObjectType : QtPrivate::QMetaTypeInterface {
  std::atomic<const QMetaObject *> cuteMeta;
};

static const QMetaObject *cuteObjectTypeMeta(
    const QtPrivate::QMetaTypeInterface *face) {
  return static_cast<const CuteObjectType *>(face)->cuteMeta.load();
}

static QBasicMutex cuteObjectTypesMutex;
static QHash<int, CuteObjectType *> &cuteObjectTypes() {
  static auto *types = new QHash<int, CuteObjectType *>;
  return *types;
}

//  Gives the number of the meta-type of the address of an object of a class
//  built on QObject, 'meta' its method list. Of a class of Qt, by the name C++
//  has for it, "QTimer*": the one Qt knows, or else one made here, which Qt
//  takes for its own from then on, as it takes two types of one name for the
//  same. Of a class of a program, 'own', by its name and a number, "Shoe_1*",
//  which parts two classes of one name. It is there for good.
extern "C" Q_DECL_EXPORT
int ritual_cute_object_type(const char *name, const QMetaObject *meta,
                            bool own) {
  if (!own) {
    if (const int known = QMetaType::fromName(name).id())
      return known;
  }
  const QMutexLocker locker(&cuteObjectTypesMutex);
  static int count = 0;
  const QByteArray *kept = new QByteArray(
      own ? QByteArray(name) + "_" + QByteArray::number(++count) + "*"
          : QByteArray(name));
  const QtPrivate::QMetaTypeInterface *like =
      QMetaType::fromType<QObject *>().iface();
  auto *made = new CuteObjectType{
      {like->revision, like->alignment, like->size, like->flags, 0,
       &cuteObjectTypeMeta, kept->constData(), like->defaultCtr,
       like->copyCtr, like->moveCtr, like->dtor, like->equals,
       like->lessThan, like->debugStream, like->dataStreamOut,
       like->dataStreamIn, like->legacyRegisterOp},
      {meta}};
  const int id = QMetaType(made).id();
  cuteObjectTypes().insert(id, made);
  return id;
}

//  Has such a type tell another method list: that of a class of a program
//  which was not made yet as the type was, as of a class with a property that
//  holds one of its own kind.
extern "C" Q_DECL_EXPORT
void ritual_cute_object_type_meta(int typeId, const QMetaObject *meta) {
  const QMutexLocker locker(&cuteObjectTypesMutex);
  if (CuteObjectType *held = cuteObjectTypes().value(typeId, nullptr))
    held->cuteMeta = meta;
}

//  Gives the method list an object tells Qt of now: before it holds an
//  extra method list, that of its class of Qt. Asked only where Qt's
//  library does not offer the 'staticMetaObject' of that class, so the
//  list of a class of Python is built on that of its first object.
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_cute_meta_of(const QObject *object) {
  return object->metaObject();
}

//  Gives the method index of the first method a method list adds to
//  those of the lists it is built on.
extern "C" Q_DECL_EXPORT
int ritual_cute_method_offset(const QMetaObject *meta) {
  return meta->methodOffset();
}

//  Hands the extra method list of its class of Python to an object,
//  with the function running its methods, 'cuteMetaInvoke', through
//  'qt_metacall' with a call kind Qt never makes, which the Cute++ class
//  of every QObject of Qt takes (the index -0x43757465 is 'Cute' in
//  ASCII). The function is handed over, not named, since the Cute++
//  classes stand in the libraries of every part of Qt and this one in
//  that of QtCore. Gives false when the object is no Cute++ object, as
//  one Qt made itself, whose 'qt_metacall' gives the index back.
extern "C" Q_DECL_EXPORT
bool ritual_cute_set_class_meta(QObject *object, const QMetaObject *meta) {
  void *argv[] = {const_cast<QMetaObject *>(meta),
                  reinterpret_cast<void *>(&cuteMetaInvoke)};
  return object->qt_metacall(QMetaObject::CustomCall, -0x43757465,
                             argv) == 1;
}

//  What an object has Qt ask before its own 'qt_metacall', where its class
//  of Python has properties and its Cute++ class does not answer for them:
//  Qt keeps the address of one in 'd_ptr->metaObject' of the object, as of
//  what QML adds to an object it made. It answers for the properties of the
//  list, and hands on everything else, the methods of the list too, to the
//  object as before. One for each method list, kept as long as the program
//  runs, as the list is: an object that goes takes nothing with it.
struct CuteObjectMeta final : QDynamicMetaObjectData {
  const QMetaObject *cuteList;

  explicit CuteObjectMeta(const QMetaObject *list) : cuteList(list) {}

  void objectDestroyed(QObject *) override {}

#if QT_VERSION >= QT_VERSION_CHECK(7, 0, 0)
  const QMetaObject *toDynamicMetaObject(QObject *) const override {
    return cuteList;
  }
#else
  QMetaObject *toDynamicMetaObject(QObject *) override {
    return const_cast<QMetaObject *>(cuteList);
  }
#endif

  int metaCall(QObject *object, QMetaObject::Call kind, int index,
               void **args) override {
    if (cuteMetaProperty(object, cuteList, kind, index, args))
      return -1;
    return object->qt_metacall(kind, index, args);
  }

  static CuteObjectMeta *of(const QMetaObject *list) {
    static std::mutex guard;
    static QHash<const QMetaObject *, CuteObjectMeta *> made;
    const std::lock_guard<std::mutex> locked(guard);
    CuteObjectMeta *&one = made[list];
    if (!one)
      one = new CuteObjectMeta(list);
    return one;
  }
};

//  Has an object answer for the properties of the method list of its class
//  of Python. The Cute++ class of one a type of QML may be built on is
//  handed the function doing it, as 'ritual_cute_set_class_meta' hands it
//  its own (the index is one less), and answers in its 'qt_metacall': what
//  QML puts in front of an object it made asks that alone. Every other is
//  given a CuteObjectMeta. Gives false for an object Qt has given such a
//  thing itself, as each QQmlPropertyMap: that one stays.
extern "C" Q_DECL_EXPORT
bool ritual_cute_set_class_properties(
    QObject *object,
    const QMetaObject *meta) {
  void *argv[] = {reinterpret_cast<void *>(&cuteMetaProperty)};
  if (object->qt_metacall(QMetaObject::CustomCall, -0x43757466, argv) == 1)
    return true;
  QObjectPrivate *data = QObjectPrivate::get(object);
  if (data->metaObject)
    return false;
  data->metaObject = CuteObjectMeta::of(meta);
  return true;
}

//  The properties of a class of Qt whose cute class looks before Qt reads or
//  writes one, as QConeMesh, whose 'setRings' refuses 0 (by hand on
//  2026-12-23, the ledger's P250). By the number a property has among all of
//  the object: 1 to be asked before it is read, 2 before it is written. One
//  for each class of Qt, kept as long as the program runs.
struct CuteCheckedList {
  std::vector<unsigned char> asked;
};

//  The function Python gives for them: the object, the list, the number of
//  the property, what Qt asks for (1 its value, 2 to set it, 3 to reset it),
//  and Qt's arguments. Gives whether the call is done with, so that Qt's own
//  is left out.
typedef int (*CuteCheckedCall)(QObject *object, const CuteCheckedList *list,
                               int index, int asked, void **args);
static std::atomic<CuteCheckedCall> cuteCheckedCall{nullptr};

//  Sets that function; with none, as Python ends, a property that is asked
//  for is neither read nor written any more.
extern "C" Q_DECL_EXPORT
void ritual_cute_set_checked_call(void *call) {
  cuteCheckedCall = reinterpret_cast<CuteCheckedCall>(call);
}

//  Makes such a list of the words Python worked out, one for each property
//  the class has.
extern "C" Q_DECL_EXPORT
const CuteCheckedList *ritual_cute_checked_list(const char *words,
                                                int count) {
  return new CuteCheckedList{
      std::vector<unsigned char>(words, words + count)};
}

//  Puts what the function of a cute class gave for a property where Qt asked
//  for it, as the type the property has. Gives false where it cannot be one.
//  No object leaves what Qt put there, none as well.
extern "C" Q_DECL_EXPORT
bool ritual_cute_checked_give(void **args, int typeId,
                              const QVariant *given) {
  const QMetaType type(typeId);
  if (type == QMetaType::fromType<QVariant>()) {
    *static_cast<QVariant *>(args[0]) = *given;
    return true;
  }
  QVariant value = *given;
  if (!value.isValid() || value.isNull())
    return !value.isValid() || value.metaType() == type ||
        type.flags().testFlag(QMetaType::IsPointer);
  if (value.metaType() != type && !value.convert(type))
    return false;
  type.destruct(args[0]);
  type.construct(args[0], value.constData());
  return true;
}

//  Asks Python about a property before Qt reads, writes or resets it, for
//  the Cute++ class of an object that was handed this function and the list
//  of its class. Every way to a property by its name or number ends in the
//  'qt_metacall' of the object: 'setProperty', a QMetaProperty, a
//  QPropertyAnimation, and what QML assigns. Gives whether it is done with.
static bool cuteCheckedProperty(QObject *object, const void *list,
                                QMetaObject::Call kind, int index,
                                void **args) {
  int asked = 0;
  if (kind == QMetaObject::ReadProperty)
    asked = 1;
  else if (kind == QMetaObject::WriteProperty)
    asked = 2;
  else if (kind == QMetaObject::ResetProperty)
    asked = 3;
  const auto *const checked = static_cast<const CuteCheckedList *>(list);
  if (!asked || index < 0 || size_t(index) >= checked->asked.size() ||
      !(checked->asked[size_t(index)] & (asked == 1 ? 1 : 2)))
    return false;
  const CuteCheckedCall call = cuteCheckedCall.load();
  return !call || call(object, checked, index, asked, args);
}

//  Those lists by the method list of their class of Qt, for the objects Qt
//  made itself, whose 'qt_metacall' asks nobody (by hand on 2026-12-23, the
//  ledger's P253).
static QBasicMutex cuteCheckedMutex;
static QHash<const QMetaObject *, const CuteCheckedList *> &
cuteCheckedClasses() {
  static auto *lists =
      new QHash<const QMetaObject *, const CuteCheckedList *>;
  return *lists;
}

extern "C" Q_DECL_EXPORT
void ritual_cute_note_checked(const QMetaObject *meta,
                              const CuteCheckedList *list) {
  const QMutexLocker locker(&cuteCheckedMutex);
  cuteCheckedClasses().insert(meta, list);
}

//  Writes a property of an object by its name for the Cute++ class of
//  QPropertyAnimation, where the class of the object looks first: Python does
//  it, as in 'cuteCheckedProperty'. Gives false where Qt is to do it.
bool cuteWriteChecked(QObject *object, const QByteArray &name,
                      const QVariant &value) {
  if (!object)
    return false;
  const QMetaObject *meta = object->metaObject();
  const CuteCheckedList *list = nullptr;
  {
    const QMutexLocker locker(&cuteCheckedMutex);
    const auto &lists = cuteCheckedClasses();
    if (lists.isEmpty())
      return false;
    for (const QMetaObject *each = meta; each && !list;
         each = each->superClass())
      list = lists.value(each, nullptr);
  }
  if (!list)
    return false;
  const int index = meta->indexOfProperty(name.constData());
  if (index < 0 || size_t(index) >= list->asked.size() ||
      !(list->asked[size_t(index)] & 2))
    return false;
  const QMetaType type = meta->property(index).metaType();
  QVariant given = value;
  const bool whole = type == QMetaType::fromType<QVariant>();
  if (!whole && given.metaType() != type && !given.convert(type))
    return false;
  int status = -1;
  int flags = 0;
  void *args[] = {whole ? static_cast<void *>(&given) : given.data(), &given,
                  &status, &flags};
  const CuteCheckedCall call = cuteCheckedCall.load();
  return !call || call(object, list, index, 2, args);
}

//  Hands an object that function and the list of its class, by its
//  'qt_metacall', as 'ritual_cute_set_class_meta' does (the index is two
//  less). Gives false for an object whose Cute++ class takes none, and for
//  one Qt made itself.
extern "C" Q_DECL_EXPORT
bool ritual_cute_check_properties(QObject *object,
                                  const CuteCheckedList *list) {
  void *argv[] = {reinterpret_cast<void *>(&cuteCheckedProperty),
                  const_cast<CuteCheckedList *>(list)};
  return object->qt_metacall(QMetaObject::CustomCall, -0x43757467,
                             argv) == 1;
}

//  Emits the signal at a method index of the object's meta-object, with
//  the arguments as Qt hands them: 'argv[0]' no return value, 'argv[i]'
//  the address of argument i.
extern "C" Q_DECL_EXPORT
void ritual_cute_emit(QObject *object, int methodIndex, void **argv) {
  QMetaObject::metacall(object, QMetaObject::InvokeMetaMethod, methodIndex,
                        argv);
}

//  Destroys a value of a meta-type that a ritual here made.
extern "C" Q_DECL_EXPORT
void ritual_cute_value_free(void *value, int typeId) {
  QMetaType(typeId).destroy(value);
}

//  Tells whether a connection is made, as Qt's 'operator bool' of it
//  does: 'isConnected_helper' alone assumes a connection that is not
//  empty, which one Qt refused to make is.
extern "C" Q_DECL_EXPORT
bool ritual_cute_connection_made(const QMetaObject::Connection *connection) {
  return static_cast<bool>(*connection);
}

//  An object of Python a signal or slot of a program hands over as
//  'object', which Qt has no QVariant of (2026-12-20, the ledger's P58,
//  his word of 00:23 for the recommendation): a QVariant of the type
//  'CutePythonObject', which holds the number Python keeps the object
//  under. Every copy Qt makes, as for a queued connection, shares that
//  number, and the last one to go calls the function Python handed over,
//  which lets go of the object; until Python's end, when Python takes the
//  function back.
using CutePythonDrop = void (*)(long long);
static std::atomic<CutePythonDrop> cutePythonDrop{nullptr};

struct CutePythonKey {
  long long key;
  explicit CutePythonKey(long long given) : key(given) {}
  CutePythonKey(const CutePythonKey &) = delete;
  CutePythonKey &operator=(const CutePythonKey &) = delete;
  ~CutePythonKey() {
    const CutePythonDrop drop = cutePythonDrop.load();
    if (drop != nullptr)
      drop(key);
  }
};

//  Two are equal where they share the number, or where Python says so of
//  the objects of both; see 'CuteValue._equalPython' (2026-12-23, the
//  ledger's P228).
using CutePythonEquals = bool (*)(long long, long long);
static std::atomic<CutePythonEquals> cutePythonEquals{nullptr};

struct CutePythonObject {
  std::shared_ptr<CutePythonKey> held;

  friend bool operator==(const CutePythonObject &one,
                         const CutePythonObject &other) {
    if (one.held == other.held)
      return true;
    const CutePythonEquals equals = cutePythonEquals.load();
    return equals != nullptr && one.held && other.held &&
           equals(one.held->key, other.held->key);
  }
};

Q_DECLARE_METATYPE(CutePythonObject)

//  Sets the function the last copy of a QVariant of 'CutePythonObject'
//  calls with its number; none at Python's end.
extern "C" Q_DECL_EXPORT
void ritual_cute_set_python_drop(void *drop) {
  cutePythonDrop.store(reinterpret_cast<CutePythonDrop>(drop));
}

//  Sets the function that compares the objects of Python of two numbers;
//  none at Python's end.
extern "C" Q_DECL_EXPORT
void ritual_cute_set_python_equals(void *equals) {
  cutePythonEquals.store(reinterpret_cast<CutePythonEquals>(equals));
}

//  Gives a new QVariant of 'CutePythonObject' holding the number 'key'.
extern "C" Q_DECL_EXPORT
QVariant *ritual_cute_python_variant(long long key) {
  CutePythonObject held{std::make_shared<CutePythonKey>(key)};
  return new QVariant(QVariant::fromValue(held));
}

//  Gives the number a QVariant of 'CutePythonObject' holds; -1 for any
//  other QVariant.
extern "C" Q_DECL_EXPORT
long long ritual_cute_python_key(const QVariant *variant) {
  if (variant->metaType() != QMetaType::fromType<CutePythonObject>())
    return -1;
  const auto *held =
      static_cast<const CutePythonObject *>(variant->constData());
  return held->held ? held->held->key : -1;
}

//  Gives the number QMetaType gives 'CutePythonObject', which registers
//  it.
extern "C" Q_DECL_EXPORT
int ritual_cute_python_type() {
  return QMetaType::fromType<CutePythonObject>().id();
}
