//  Written by hand on 2026-11-30: the link from a signal of Qt to a
//  function of Python, and the signals a class of Python declares, for
//  'cute.Signal'. Kept as it is when the generator runs again.
//
//  'CuteSlotObject' is a slot object of Qt, as Qt makes one of a lambda
//  given to 'QObject::connect': Qt keeps it with the connection, calls it
//  with the arguments of each emission, and destroys it when the
//  connection goes, which is when it is disconnected, or the sender or
//  the context object is destroyed. Calling it calls a function of C
//  that 'Rituals.createCall' made of a Python function, with a key
//  telling Python which connection it is and the arguments as Qt hands
//  them: 'args[0]' the place of a return value, 'args[i]' the address of
//  argument i. Destroying it calls another such function with the key,
//  so Python lets go of what it kept for the connection.
//
//  The connection is made by 'QMetaObject::connectImpl', which Qt
//  declares private; the rituals are built with '-fno-access-control'.
#include <QtCore/qglobal.h>
#include <QtCore/qobject.h>
#include <QtCore/qobjectdefs.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qmetatype.h>
#include <QtCore/qstring.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qlist.h>
#include <QtCore/6.12.0/QtCore/private/qmetaobjectbuilder_p.h>

//  The function Python gives for a call: the key, and Qt's arguments.
typedef void (*CuteSlotCall)(void *key, void **args);
//  The function Python gives for the end of a connection: the key.
typedef void (*CuteSlotDrop)(void *key);

class CuteSlotObject : public QtPrivate::QSlotObjectBase {
public:
  CuteSlotObject(CuteSlotCall call, CuteSlotDrop drop, void *key)
      : QtPrivate::QSlotObjectBase(&CuteSlotObject::impl),
        cuteCall(call), cuteDrop(drop), cuteKey(key) {}

  CuteSlotCall cuteCall;
  CuteSlotDrop cuteDrop;
  void *cuteKey;

#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
  static void impl(int which, QtPrivate::QSlotObjectBase *base,
                   QObject *receiver, void **args, bool *ret) {
#else
  static void impl(QtPrivate::QSlotObjectBase *base, QObject *receiver,
                   void **args, int which, bool *ret) {
#endif
    Q_UNUSED(receiver);
    CuteSlotObject *self = static_cast<CuteSlotObject *>(base);
    switch (which) {
    case Destroy:
      self->cuteDrop(self->cuteKey);
      delete self;
      break;
    case Call:
      self->cuteCall(self->cuteKey, args);
      break;
    case Compare:
      //  Qt compares slot objects only for a disconnect naming a
      //  function pointer, which Python never makes.
      if (ret)
        *ret = false;
      break;
    default:
      break;
    }
  }
};

//  Connects the signal of the sender at a method index of its
//  meta-object to a CuteSlotObject, with the context object deciding the
//  thread of the call and ending the connection when it is destroyed.
//  Gives a new QMetaObject::Connection, false when Qt refused; the slot
//  object is then destroyed already, and 'drop' was called.
extern "C" Q_DECL_EXPORT
QMetaObject::Connection *ritual_cute_connect_slot(
    const QObject *sender,
    int signalIndex,
    const QObject *context,
    void *call,
    void *drop,
    void *key,
    int type) {
  const QMetaMethod signal = sender->metaObject()->method(signalIndex);
  CuteSlotObject *slot = new CuteSlotObject(
      reinterpret_cast<CuteSlotCall>(call),
      reinterpret_cast<CuteSlotDrop>(drop), key);
  return new QMetaObject::Connection(QMetaObject::connectImpl(
      sender, signal, context, nullptr, slot,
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
//  class it is built on, 'superClass', with the signals the class of
//  Python adds, as Qt's QMetaObjectBuilder makes one: its class name
//  and the normalized signature of each signal, one to a line, as
//  "derp(int,QString)". One for each class of Python, kept as long as
//  the program runs, as moc's are. Its object hands it to Qt from
//  'metaObject()' of its Cute++ class, which emits a signal of it
//  called by its index; see 'ritual_cute_set_class_meta'.
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_cute_class_meta(
    const QMetaObject *superClass,
    const char *className,
    const char *signatures) {
  QMetaObjectBuilder builder;
  builder.setClassName(QByteArray(className));
  builder.setSuperClass(superClass);
  for (const QByteArray &line : QByteArray(signatures).split('\n')) {
    if (!line.isEmpty())
      builder.addSignal(line);
  }
  return builder.toMetaObject();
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
//  through 'qt_metacall' with a call kind Qt never makes, which the
//  Cute++ class of every QObject of Qt takes (the index -0x43757465 is
//  'Cute' in ASCII). Gives false when the object is no Cute++ object,
//  as one Qt made itself, whose 'qt_metacall' gives the index back.
extern "C" Q_DECL_EXPORT
bool ritual_cute_set_class_meta(QObject *object, const QMetaObject *meta) {
  void *argv[] = {const_cast<QMetaObject *>(meta)};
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
