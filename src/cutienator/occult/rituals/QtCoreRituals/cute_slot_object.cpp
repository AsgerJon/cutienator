//  Written by hand on 2026-11-30: the link from a signal of Qt to a
//  function of Python, and the signals and slots a class of Python
//  declares, for 'cute.Signal' and 'cute.Slot' (the slots on
//  2026-12-03). Kept as it is when the generator runs again.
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
//  public does it).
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
#include <array>
#include <cstddef>
#include <memory>
#include <utility>

//  The function Python gives for a call: the key, and Qt's arguments.
typedef void (*CuteSlotCall)(void *key, void **args);
//  The function Python gives for the end of a connection: the key.
typedef void (*CuteSlotDrop)(void *key);

//  What a connection keeps for Python: the two functions and the key.
//  Python is told the connection ended when this goes, which is when Qt
//  destroys the functor holding the last reference to it: the
//  connection ended, or Qt refused it.
struct CuteSlotKeep {
  CuteSlotCall cuteCall;
  CuteSlotDrop cuteDrop;
  void *cuteKey;
  ~CuteSlotKeep() { cuteDrop(cuteKey); }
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
//  its meta-type, as 'new T(value)' would; the caller owns it.
extern "C" Q_DECL_EXPORT
void *ritual_cute_slot_copy(void **args, int i, int typeId) {
  return QMetaType(typeId).create(args[i]);
}

//  The extra method list of a class of Python: the method list of the
//  class it is built on, 'superClass', with the signals and slots the
//  class of Python adds, as Qt's QMetaObjectBuilder makes one: its class
//  name and one line for each method, its normalized signature after
//  its code as Qt's SIGNAL and SLOT write it: "2derp(int)" for a
//  signal, "1onChanged(QString)" for a slot, and for a slot giving a
//  value the name of its type after a tab, "1volume()\tqlonglong". A
//  line "c" names a class info, as Q_CLASSINFO does, its value after a
//  tab: "cD-Bus Interface\torg.example.Player". The signals come first,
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
  QMetaObjectBuilder builder;
  builder.setClassName(QByteArray(className));
  builder.setSuperClass(superClass);
  for (const QByteArray &line : QByteArray(signatures).split('\n')) {
    const qsizetype tab = line.indexOf('\t');
    const QByteArray head = tab < 0 ? line : line.left(tab);
    const QByteArray tail = tab < 0 ? QByteArray() : line.mid(tab + 1);
    if (head.startsWith('2')) {
      builder.addSignal(head.mid(1));
    } else if (head.startsWith('1')) {
      QMetaMethodBuilder slot = builder.addSlot(head.mid(1));
      if (!tail.isEmpty())
        slot.setReturnType(tail);
    } else if (head.startsWith('c')) {
      builder.addClassInfo(head.mid(1), tail);
    }
  }
  return builder.toMetaObject();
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
static CuteClassSlotCall cuteClassSlotCall = nullptr;

//  Sets the function Python gives for a call of a slot of a class of
//  Python.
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
  if (!cuteClassSlotCall)
    return place;
  return cuteClassSlotCall(object, meta, place, args) ? place : -1;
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
extern "C" Q_DECL_EXPORT
QVariant *ritual_cute_variant_of(int typeId, const void *value) {
  return new QVariant(QMetaType(typeId), value);
}

//  Gives the number of the meta-type of a name, as "QList<qlonglong>";
//  0 for a name Qt does not know.
extern "C" Q_DECL_EXPORT
int ritual_cute_type_id(const char *name) {
  return QMetaType::fromName(name).id();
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

//  Emits the signal at a method index of the object's meta-object, with
//  the arguments as Qt hands them: 'argv[0]' no return value, 'argv[i]'
//  the address of argument i.
extern "C" Q_DECL_EXPORT
void ritual_cute_emit(QObject *object, int methodIndex, void **argv) {
  QMetaObject::metacall(object, QMetaObject::InvokeMetaMethod, methodIndex,
                        argv);
}

//  Gives a new QString of the bytes of UTF-8 text, for an argument.
extern "C" Q_DECL_EXPORT
QString *ritual_cute_text_new(const char *text) {
  return new QString(QString::fromUtf8(text));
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
