//  Written by hand on 2026-12-17 and kept by hand (the ledger's P120): a
//  function of an object of C++ called by its name, with any number of
//  arguments, each of a type known only as the program runs. It is for
//  'QMetaObject.invokeMethod', 'QMetaObject.newInstance',
//  'QMetaMethod.invoke' and 'QMetaMethod.invokeOnGadget', through
//  'NamedCall' of cute/_named_call.py.
//
//  All of it stands on Qt's public templates of those names alone, of Qt
//  6.5. They take an argument as Qt's macro 'Q_ARG' writes it too, as a
//  'QMetaMethodArgument': the type, its name and the address of the value.
//  So Python lays out each value, says its type by the number QMetaType
//  has for it, or by its name where Qt has no number, and the template is
//  run for as many as there are.
//
//  Every ritual here takes three rows, each of 'count + 1' entries: the
//  numbers of the types, their names (no name where the number says it)
//  and the addresses of the values. The first entry of each is the place
//  for what the function gives, with no address where nobody asks.
#include <QtCore/qmetaobject.h>
#include <QtCore/qmetatype.h>
#include <QtCore/qobject.h>
#include <QtCore/qobjectdefs.h>

#include <cstddef>
#include <utility>

namespace {

//  The most arguments a function called by its name may take here. The same
//  number stands in 'NamedCall.__most_arguments__'.
constexpr std::size_t MostArguments = 20;

struct CuteRows {
  int count;
  const int *types;
  const char *const *names;
  void *const *values;

  const QtPrivate::QMetaTypeInterface *typeAt(std::size_t index) const {
    return types[index] ? QMetaType(types[index]).iface() : nullptr;
  }

  QMetaMethodArgument argumentAt(std::size_t index) const {
    return {typeAt(index), names[index], values[index]};
  }

  QTemplatedMetaMethodReturnArgument<void> place() const {
    QTemplatedMetaMethodReturnArgument<void> out = {};
    out.metaType = typeAt(0);
    out.name = names[0];
    out.data = values[0];
    return out;
  }
};

template <typename Call, std::size_t... Index>
auto cuteSpread(const Call &call, const CuteRows &rows,
                std::index_sequence<Index...>) {
  return call(rows.argumentAt(Index + 1)...);
}

//  Runs 'call' with as many arguments as the rows have. The compiler writes
//  one call for each number of them, and the program picks.
template <std::size_t Count = 0, typename Call>
auto cuteCallWith(const Call &call, const CuteRows &rows) {
  if (static_cast<std::size_t>(rows.count) == Count)
    return cuteSpread(call, rows, std::make_index_sequence<Count>{});
  if constexpr (Count < MostArguments)
    return cuteCallWith<Count + 1>(call, rows);
  else
    return decltype(call())();
}

}  // namespace

//  bool QMetaObject::invokeMethod<ReturnArg, Args...>(QObject *obj, const
//      char *member, Qt::ConnectionType c,
//      QTemplatedMetaMethodReturnArgument<ReturnArg> r, Args &&...arguments)
extern "C" Q_DECL_EXPORT
bool ritual_cute_invoke_by_name(
    QObject *obj,
    const char *member,
    int type,
    int count,
    const int *types,
    const char *const *names,
    void *const *values) {
  const CuteRows rows{count, types, names, values};
  return cuteCallWith([&](const auto &...arguments) {
    return QMetaObject::invokeMethod(
        obj, member, static_cast<Qt::ConnectionType>(type), rows.place(),
        arguments...);
  }, rows);
}

//  QObject *QMetaObject::newInstance<Args...>(Args &&...arguments) const
extern "C" Q_DECL_EXPORT
QObject *ritual_cute_new_instance(
    const QMetaObject *self,
    int count,
    const int *types,
    const char *const *names,
    void *const *values) {
  const CuteRows rows{count, types, names, values};
  return cuteCallWith([&](const auto &...arguments) {
    return self->newInstance(arguments...);
  }, rows);
}

//  bool QMetaMethod::invoke<ReturnArg, Args...>(QObject *obj,
//      Qt::ConnectionType c, QTemplatedMetaMethodReturnArgument<ReturnArg>
//      r, Args &&...arguments) const
extern "C" Q_DECL_EXPORT
bool ritual_cute_invoke_method(
    const QMetaMethod *self,
    QObject *obj,
    int type,
    int count,
    const int *types,
    const char *const *names,
    void *const *values) {
  const CuteRows rows{count, types, names, values};
  return cuteCallWith([&](const auto &...arguments) {
    return self->invoke(
        obj, static_cast<Qt::ConnectionType>(type), rows.place(),
        arguments...);
  }, rows);
}

//  bool QMetaMethod::invokeOnGadget<ReturnArg, Args...>(void *gadget,
//      QTemplatedMetaMethodReturnArgument<ReturnArg> r, Args
//      &&...arguments) const
extern "C" Q_DECL_EXPORT
bool ritual_cute_invoke_on_gadget(
    const QMetaMethod *self,
    void *gadget,
    int count,
    const int *types,
    const char *const *names,
    void *const *values) {
  const CuteRows rows{count, types, names, values};
  return cuteCallWith([&](const auto &...arguments) {
    return self->invokeOnGadget(gadget, rows.place(), arguments...);
  }, rows);
}

//  the numbers of the methods of a name taking 'arguments' arguments, in
//      the order 'QMetaObject::invokeMethod' looks at them: those of the
//      class itself, then those of each class it is built on; gives how
//      many there are, and writes as many of them as there is room for
extern "C" Q_DECL_EXPORT
int ritual_cute_meta_object_methods_named(
    const QMetaObject *self,
    const char *name,
    int arguments,
    int *numbers,
    int room) {
  const QByteArray wanted = QByteArray::fromRawData(name, qstrlen(name));
  int found = 0;
  for (; self; self = self->superClass()) {
    const int count = self->methodCount();
    for (int index = self->methodOffset(); index < count; ++index) {
      const QMetaMethod method = self->method(index);
      if (method.parameterCount() != arguments) continue;
      if (method.name() != wanted) continue;
      if (found < room) numbers[found] = index;
      ++found;
    }
  }
  return found;
}

//  a place for what a function gives, of the type of a number of
//      QMetaType, as 'qReturnArg' names one; its name is written too, which
//      'qReturnArg' leaves out, as Python reads the type by it
extern "C" Q_DECL_EXPORT
QMetaMethodReturnArgument *ritual_cute_return_argument(
    int type,
    void *data) {
  const QMetaType held(type);
  return new QMetaMethodReturnArgument{held.iface(), held.name(), data};
}

//  what the C++ object has under a name beyond its cute class: in the
//      classes of its meta-object before the first one 'known' names, as
//      those QML makes for an object it writes into. A line for each method,
//      in the order 'QMetaObject::invokeMethod' looks at them: 's' for a
//      signal, 'f' for a public function, '-' for one that is not, then how
//      many arguments it takes, the signature and the names of the
//      parameters by commas, a tab between them. Where there is no method,
//      'p', a tab and the number of the property of that name; nothing
//      where there is neither. Each property is looked at, as
//      'QMetaObject::indexOfProperty' has a QQmlPropertyMap make the one it
//      is asked for. 'known' has a line break around each name.
extern "C" Q_DECL_EXPORT
QString *ritual_cute_meta_object_beyond(
    const QMetaObject *self,
    const char *known,
    const char *name) {
  const QByteArray wanted = QByteArray::fromRawData(name, qstrlen(name));
  const QByteArray cute = QByteArray::fromRawData(known, qstrlen(known));
  QByteArray found;
  int property = -1;
  for (const QMetaObject *meta = self; meta; meta = meta->superClass()) {
    const QByteArray line = QByteArray("\n") + meta->className() + "\n";
    if (cute.contains(line)) break;
    const int count = meta->methodCount();
    for (int index = meta->methodOffset(); index < count; ++index) {
      const QMetaMethod method = meta->method(index);
      if (method.name() != wanted) continue;
      if (method.methodType() == QMetaMethod::Signal)
        found += 's';
      else
        found += method.access() == QMetaMethod::Public ? 'f' : '-';
      found += '\t' + QByteArray::number(method.parameterCount());
      found += '\t' + method.methodSignature();
      found += '\t' + method.parameterNames().join(',') + '\n';
    }
    const int properties = meta->propertyCount();
    for (int index = meta->propertyOffset();
         property < 0 && index < properties; ++index)
      if (wanted == meta->property(index).name()) property = index;
  }
  if (found.isEmpty() && property >= 0)
    found = "p\t" + QByteArray::number(property);
  return new QString(QString::fromUtf8(found));
}
