//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlWorkerScript/6.12.0/QtQmlWorkerScript/private/qv4serialize_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQmlWorkerScript/private/qtqmlworkerscriptglobal_p.h>
#include <QtQmlWorkerScript/QtQmlWorkerScript>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlWorkerScript/private/qv4serialize_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlWorkerScript/private/qv4serialize_p.h>
#include <QtQml/private/qv4dateobject_p.h>
#include <QtQml/private/qv4objectproto_p.h>
#include <QtQml/private/qv4qobjectwrapper_p.h>
#include <QtQml/private/qv4regexpobject_p.h>
#include <QtQml/private/qv4sequenceobject_p.h>
#include <QtQml/private/qv4value_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/qmlworkerscript/qv4serialize.cpp, line 33, as local:qv4serialize.cpp:WorkerUndefined
enum Type {
    WorkerUndefined,
    WorkerNull,
    WorkerTrue,
    WorkerFalse,
    WorkerString,
    WorkerFunction,
    WorkerArray,
    WorkerObject,
    WorkerInt32,
    WorkerUint32,
    WorkerNumber,
    WorkerDate,
    WorkerRegexp,
    WorkerListModel,
    WorkerUrl,
    WorkerSequence
};

//  from ../qtdeclarative/src/qmlworkerscript/qv4serialize.cpp, line 52, as local:qv4serialize.cpp:valueheader
static inline quint32 valueheader(Type type, quint32 size = 0)
{
    return quint8(type) << 24 | (size & 0xFFFFFF);
}

//  from ../qtdeclarative/src/qmlworkerscript/qv4serialize.cpp, line 57, as local:qv4serialize.cpp:headertype
static inline Type headertype(quint32 header)
{
    return (Type)(header >> 24);
}

//  from ../qtdeclarative/src/qmlworkerscript/qv4serialize.cpp, line 62, as local:qv4serialize.cpp:headersize
static inline quint32 headersize(quint32 header)
{
    return header & 0xFFFFFF;
}

//  from ../qtdeclarative/src/qmlworkerscript/qv4serialize.cpp, line 67, as local:qv4serialize.cpp:push
static inline void push(QByteArray &data, quint32 value)
{
    data.append((const char *)&value, sizeof(quint32));
}

//  from ../qtdeclarative/src/qmlworkerscript/qv4serialize.cpp, line 72, as local:qv4serialize.cpp:push@72
static inline void push(QByteArray &data, double value)
{
    data.append((const char *)&value, sizeof(double));
}

//  from ../qtdeclarative/src/qmlworkerscript/qv4serialize.cpp, line 77, as local:qv4serialize.cpp:push@77
static inline void push(QByteArray &data, void *ptr)
{
    data.append((const char *)&ptr, sizeof(void *));
}

//  from ../qtdeclarative/src/qmlworkerscript/qv4serialize.cpp, line 82, as local:qv4serialize.cpp:reserve
static inline void reserve(QByteArray &data, int extra)
{
    data.reserve(data.size() + extra);
}

//  from ../qtdeclarative/src/qmlworkerscript/qv4serialize.cpp, line 87, as local:qv4serialize.cpp:popUint32
static inline quint32 popUint32(const char *&data)
{
    quint32 rv = *((const quint32 *)data);
    data += sizeof(quint32);
    return rv;
}

//  from ../qtdeclarative/src/qmlworkerscript/qv4serialize.cpp, line 94, as local:qv4serialize.cpp:popDouble
static inline double popDouble(const char *&data)
{
    double rv = *((const double *)data);
    data += sizeof(double);
    return rv;
}

//  from ../qtdeclarative/src/qmlworkerscript/qv4serialize.cpp, line 101, as local:qv4serialize.cpp:popPtr
static inline void *popPtr(const char *&data)
{
    void *rv = *((void *const *)data);
    data += sizeof(void *);
    return rv;
}

//  from ../qtdeclarative/src/qmlworkerscript/qv4serialize.cpp, line 108, as local:qv4serialize.cpp:ALIGN
#define ALIGN(size) (((size) + 3) & ~3)

//  from ../qtdeclarative/src/qmlworkerscript/qv4serialize.cpp, line 109, as local:qv4serialize.cpp:serializeString
static inline void serializeString(QByteArray &data, const QString &str, Type type)
{
    int length = str.size();
    if (length > 0xFFFFFF) {
        push(data, valueheader(WorkerUndefined));
        return;
    }
    int utf16size = ALIGN(length * sizeof(quint16));

    reserve(data, utf16size + sizeof(quint32));
    push(data, valueheader(type, length));

    int offset = data.size();
    data.resize(data.size() + utf16size);
    char *buffer = data.data() + offset;

    memcpy(buffer, str.constData(), length*sizeof(QChar));
}

//  from ../qtdeclarative/src/qmlworkerscript/qv4serialize.cpp, line 265, as local:qv4serialize.cpp:VariantRef
struct VariantRef
{
    VariantRef() : obj(nullptr) {}
    VariantRef(const VariantRef &r) : obj(r.obj) { addref(); }
    VariantRef(QObject *a) : obj(a) { addref(); }
    ~VariantRef() { release(); }

    VariantRef &operator=(const VariantRef &o) {
        o.addref();
        release();
        obj = o.obj;
        return *this;
    }

    void addref() const
    {
        if (obj)
            QMetaObject::invokeMethod(obj, "addref");
    }

    void release() const
    {
        if (obj)
            QMetaObject::invokeMethod(obj, "release");

    }

    QObject *obj;
};

//  from ../qtdeclarative/src/qmlworkerscript/qv4serialize.cpp, line 300, as _ZN3QV49Serialize11deserializeERPKcPNS_15ExecutionEngineE
namespace QV4 {
inline ReturnedValue Serialize::deserialize(const char *&data, ExecutionEngine *engine)
{
    quint32 header = popUint32(data);
    Type type = headertype(header);

    Scope scope(engine);

    switch (type) {
    case WorkerUndefined:
        return QV4::Encode::undefined();
    case WorkerNull:
        return QV4::Encode::null();
    case WorkerTrue:
        return QV4::Encode(true);
    case WorkerFalse:
        return QV4::Encode(false);
    case WorkerString:
    case WorkerUrl:
    {
        quint32 size = headersize(header);
        QString qstr((const QChar *)data, size);
        data += ALIGN(size * sizeof(quint16));
        return  (type == WorkerUrl)
                ? engine->fromVariant(QVariant::fromValue(QUrl(qstr)))
                : Encode(engine->newString(qstr));
    }
    case WorkerFunction:
        Q_ASSERT(!"Unreachable");
        break;
    case WorkerArray:
    {
        quint32 size = headersize(header);
        ScopedArrayObject a(scope, engine->newArrayObject());
        ScopedValue v(scope);
        for (quint32 ii = 0; ii < size; ++ii) {
            v = deserialize(data, engine);
            a->put(ii, v);
        }
        return a.asReturnedValue();
    }
    case WorkerObject:
    {
        quint32 size = headersize(header);
        ScopedObject o(scope, engine->newObject());
        ScopedValue name(scope);
        ScopedString n(scope);
        ScopedValue value(scope);
        for (quint32 ii = 0; ii < size; ++ii) {
            name = deserialize(data, engine);
            value = deserialize(data, engine);
            n = name->asReturnedValue();
            o->put(n, value);
        }
        return o.asReturnedValue();
    }
    case WorkerInt32:
        return QV4::Encode((qint32)popUint32(data));
    case WorkerUint32:
        return QV4::Encode(popUint32(data));
    case WorkerNumber:
        return QV4::Encode(popDouble(data));
    case WorkerDate:
        return QV4::Encode(engine->newDateObject(popDouble(data)));
    case WorkerRegexp:
    {
        quint32 flags = headersize(header);
        quint32 length = popUint32(data);
        QString pattern = QString((const QChar *)data, length - 1);
        data += ALIGN(length * sizeof(quint16));
        return Encode(engine->newRegExpObject(pattern, flags));
    }
    case WorkerListModel:
    {
        QObject *agent = reinterpret_cast<QObject *>(popPtr(data));
        QV4::ScopedValue rv(scope, QV4::QObjectWrapper::wrap(engine, agent));
        // ### Find a better solution then the ugly property
        VariantRef ref(agent);
        QVariant var = QVariant::fromValue(ref);
        QV4::ScopedValue v(scope, scope.engine->fromVariant(var));
        QV4::ScopedString s(scope, engine->newString(QStringLiteral("__qml:hidden:ref")));
        rv->as<Object>()->defineReadonlyProperty(s, v);

        QMetaObject::invokeMethod(agent, "release");
        agent->setProperty("engine", QVariant::fromValue(engine));
        return rv->asReturnedValue();
    }
    case WorkerSequence:
    {
        ScopedValue value(scope);
        quint32 length = headersize(header);
        quint32 seqLength = length - 1;
        value = deserialize(data, engine);
        int sequenceType = value->integerValue();
        ScopedArrayObject array(scope, engine->newArrayObject());
        array->arrayReserve(seqLength);
        for (quint32 ii = 0; ii < seqLength; ++ii) {
            value = deserialize(data, engine);
            array->arrayPut(ii, value);
        }
        array->setArrayLengthUnchecked(seqLength);
        QVariant seqVariant = QV4::SequencePrototype::toVariant(array, QMetaType(sequenceType));
        return QV4::SequencePrototype::fromVariant(engine, seqVariant);
    }
    }
    Q_ASSERT(!"Unreachable");
    return QV4::Encode::undefined();
}
}  // namespace QV4

//  from ../qtdeclarative/src/qmlworkerscript/qv4serialize.cpp, line 415, as _ZN3QV49Serialize11deserializeERK10QByteArrayPNS_15ExecutionEngineE
namespace QV4 {
inline ReturnedValue Serialize::deserialize(const QByteArray &data, ExecutionEngine *engine)
{
    const char *stream = data.constData();
    return deserialize(stream, engine);
}
}  // namespace QV4
//  -----------------------------------------------------------------------

//  QV4::Serialize::~Serialize()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV49SerializeD1Ev(QV4::Serialize *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::Serialize::Serialize()
extern "C" Q_DECL_EXPORT
QV4::Serialize *ritual_ZN3QV49SerializeC1Ev() {
  return new QV4::Serialize();
}

//  QV4::Serialize::Serialize(const QV4::Serialize &other)
extern "C" Q_DECL_EXPORT
QV4::Serialize *ritual_ZN3QV49SerializeC1ERKS0_(
    const QV4::Serialize *other) {
  return new QV4::Serialize(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qbytearray.h>

//  ReturnedValue QV4::Serialize::deserialize(const QByteArray &a0,
//      ExecutionEngine *a1)
extern "C" Q_DECL_EXPORT
QV4::ReturnedValue ritual_ZN3QV49Serialize11deserializeERK10QByteArrayPNS_15ExecutionEngineE(
    const QByteArray *a0,
    QV4::ExecutionEngine *a1) {
  return QV4::Serialize::deserialize(*a0, a1);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::Serialize, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_Serialize() {
  return new QMetaType(QMetaType::fromType<QV4::Serialize>());
}
