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
#include <QtCore/6.12.0/QtCore/private/qobject_p.h>
#include <QtCore/6.12.0/QtCore/private/qmetaobjectbuilder_p.h>
#include <cstdlib>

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

//  The meta-object of one object of a class of Python that declares
//  signals: the meta-object of its C++ class with those signals added,
//  as Qt's QMetaObjectBuilder makes one. Installed on the object's
//  private data, where 'metaObject()' of every class of Qt looks first
//  (moc writes 'QObject::d_ptr->metaObject ? dynamicMetaObject() :
//  &staticMetaObject'), as QML does for the objects it makes. Qt calls
//  'metaCall' for every call through the meta-object of the object; a
//  call of one of the added signals emits it, and every other call goes
//  to the object's own 'qt_metacall'. Qt deletes it with the object.
class CuteDynamicMetaObject : public QAbstractDynamicMetaObject {
public:
  CuteDynamicMetaObject(const QMetaObject *superClass,
                        const QByteArray &className,
                        const QList<QByteArray> &signatures) {
    QMetaObjectBuilder builder;
    builder.setClassName(className);
    builder.setSuperClass(superClass);
    builder.setFlags(DynamicMetaObject);
    for (const QByteArray &signature : signatures)
      builder.addSignal(signature);
    cuteBuilt = builder.toMetaObject();
    d = cuteBuilt->d;
  }

  ~CuteDynamicMetaObject() override {
    //  QMetaObjectBuilder::toMetaObject makes it in one block by malloc.
    std::free(cuteBuilt);
  }

  int metaCall(QObject *object, QMetaObject::Call call, int index,
               void **argv) override {
    const int offset = methodOffset();
    if (call == QMetaObject::InvokeMetaMethod && index >= offset) {
      QMetaObject::activate(object, this, index - offset, argv);
      return -1;
    }
    return object->qt_metacall(call, index, argv);
  }

  QMetaObject *cuteBuilt;
};

//  Adds signals to one object: the class name of the Python class and
//  the normalized signature of each signal, one to a line, as
//  "derp(int,QString)". Gives the method index of the first of them, or
//  -1 when the object has a meta-object of its own already (one made by
//  QML, or one added before), which is left as it is.
extern "C" Q_DECL_EXPORT
int ritual_cute_add_signals(
    QObject *object,
    const char *className,
    const char *signatures) {
  QObjectPrivate *data = QObjectPrivate::get(object);
  if (data->metaObject)
    return -1;
  QList<QByteArray> list;
  for (const QByteArray &line : QByteArray(signatures).split('\n')) {
    if (!line.isEmpty())
      list.append(line);
  }
  CuteDynamicMetaObject *meta = new CuteDynamicMetaObject(
      object->metaObject(), QByteArray(className), list);
  data->metaObject = meta;
  return meta->methodOffset();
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
