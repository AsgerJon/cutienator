//  Written by hand on 2026-11-25 from
//  QtQml/6.12.0/QtQml/private/qv4vtable_p.h, Qt 6.12.0, from Qt's source.
//  Kept as it is when the generator runs again.
//  Nothing is written: 'QV4::VTable' is a struct of function pointers and
//  plain data: Qt declares no function of it that is not a template, and Qt
//  does not export it.
//  The compiler refused the generated file because Qt's header does not
//  stand alone ('ReturnedValue' is declared by qv4staticvalue_p.h, which
//  qv4object_p.h brings in before it); the header is included so.
//  Edited by hand on 2026-11-30 (the hand fix): the rituals the cute class
//  calls that this file lacked are added at its end, under the heading of
//  that day: written by dev_tooling.RitualGenerator, with its probe compiled
//  as the summon compiles the file, which its probe of every part at once
//  refused.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#include <QtQml/private/qv4object_p.h>
#include <QtQml/private/qv4vtable_p.h>

//  Added by dev_tooling.RitualGenerator on 2026-11-30 (the hand fix
//  of the classes its probe refused): the rituals the cute class
//  calls that this file did not have yet.

#include <QtCore/qlist.h>

//  QV4::VTable::VTable(const QV4::VTable &other)
extern "C" Q_DECL_EXPORT
QV4::VTable *ritual_ZN3QV46VTableC1ERKS0_(const QV4::VTable *other) {
  return new QV4::VTable(*other);
}

//  QV4::VTable::~VTable()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV46VTableD1Ev(QV4::VTable *self) {
  delete self;
}

//  reads the data member const VTable *const QV4::VTable::parent
extern "C" Q_DECL_EXPORT
const QV4::VTable *ritual_get_3QV46VTable6parent(QV4::VTable *self) {
  return self->parent;
}

//  reads the data member quint16 QV4::VTable::inlinePropertyOffset
extern "C" Q_DECL_EXPORT
quint16 ritual_get_3QV46VTable20inlinePropertyOffset(QV4::VTable *self) {
  return self->inlinePropertyOffset;
}

//  writes the data member quint16 QV4::VTable::inlinePropertyOffset
extern "C" Q_DECL_EXPORT
void ritual_set_3QV46VTable20inlinePropertyOffset(
    QV4::VTable *self,
    quint16 value) {
  self->inlinePropertyOffset = value;
}

//  reads the data member quint16 QV4::VTable::nInlineProperties
extern "C" Q_DECL_EXPORT
quint16 ritual_get_3QV46VTable17nInlineProperties(QV4::VTable *self) {
  return self->nInlineProperties;
}

//  writes the data member quint16 QV4::VTable::nInlineProperties
extern "C" Q_DECL_EXPORT
void ritual_set_3QV46VTable17nInlineProperties(
    QV4::VTable *self,
    quint16 value) {
  self->nInlineProperties = value;
}

//  reads the data member quint8 QV4::VTable::isExecutionContext
extern "C" Q_DECL_EXPORT
quint8 ritual_get_3QV46VTable18isExecutionContext(QV4::VTable *self) {
  return self->isExecutionContext;
}

//  writes the data member quint8 QV4::VTable::isExecutionContext
extern "C" Q_DECL_EXPORT
void ritual_set_3QV46VTable18isExecutionContext(
    QV4::VTable *self,
    quint8 value) {
  self->isExecutionContext = value;
}

//  reads the data member quint8 QV4::VTable::isString
extern "C" Q_DECL_EXPORT
quint8 ritual_get_3QV46VTable8isString(QV4::VTable *self) {
  return self->isString;
}

//  writes the data member quint8 QV4::VTable::isString
extern "C" Q_DECL_EXPORT
void ritual_set_3QV46VTable8isString(QV4::VTable *self, quint8 value) {
  self->isString = value;
}

//  reads the data member quint8 QV4::VTable::isObject
extern "C" Q_DECL_EXPORT
quint8 ritual_get_3QV46VTable8isObject(QV4::VTable *self) {
  return self->isObject;
}

//  writes the data member quint8 QV4::VTable::isObject
extern "C" Q_DECL_EXPORT
void ritual_set_3QV46VTable8isObject(QV4::VTable *self, quint8 value) {
  self->isObject = value;
}

//  reads the data member quint8 QV4::VTable::isTailCallable
extern "C" Q_DECL_EXPORT
quint8 ritual_get_3QV46VTable14isTailCallable(QV4::VTable *self) {
  return self->isTailCallable;
}

//  writes the data member quint8 QV4::VTable::isTailCallable
extern "C" Q_DECL_EXPORT
void ritual_set_3QV46VTable14isTailCallable(
    QV4::VTable *self,
    quint8 value) {
  self->isTailCallable = value;
}

//  reads the data member quint8 QV4::VTable::isErrorObject
extern "C" Q_DECL_EXPORT
quint8 ritual_get_3QV46VTable13isErrorObject(QV4::VTable *self) {
  return self->isErrorObject;
}

//  writes the data member quint8 QV4::VTable::isErrorObject
extern "C" Q_DECL_EXPORT
void ritual_set_3QV46VTable13isErrorObject(QV4::VTable *self, quint8 value) {
  self->isErrorObject = value;
}

//  reads the data member quint8 QV4::VTable::isArrayData
extern "C" Q_DECL_EXPORT
quint8 ritual_get_3QV46VTable11isArrayData(QV4::VTable *self) {
  return self->isArrayData;
}

//  writes the data member quint8 QV4::VTable::isArrayData
extern "C" Q_DECL_EXPORT
void ritual_set_3QV46VTable11isArrayData(QV4::VTable *self, quint8 value) {
  self->isArrayData = value;
}

//  reads the data member quint8 QV4::VTable::isStringOrSymbol
extern "C" Q_DECL_EXPORT
quint8 ritual_get_3QV46VTable16isStringOrSymbol(QV4::VTable *self) {
  return self->isStringOrSymbol;
}

//  writes the data member quint8 QV4::VTable::isStringOrSymbol
extern "C" Q_DECL_EXPORT
void ritual_set_3QV46VTable16isStringOrSymbol(
    QV4::VTable *self,
    quint8 value) {
  self->isStringOrSymbol = value;
}

//  reads the data member quint8 QV4::VTable::type
extern "C" Q_DECL_EXPORT
quint8 ritual_get_3QV46VTable4type(QV4::VTable *self) {
  return self->type;
}

//  writes the data member quint8 QV4::VTable::type
extern "C" Q_DECL_EXPORT
void ritual_set_3QV46VTable4type(QV4::VTable *self, quint8 value) {
  self->type = value;
}

//  reads the data member const char * QV4::VTable::className
extern "C" Q_DECL_EXPORT
const char *ritual_get_3QV46VTable9className(QV4::VTable *self) {
  return self->className;
}

//  writes the data member const char * QV4::VTable::className
extern "C" Q_DECL_EXPORT
void ritual_set_3QV46VTable9className(QV4::VTable *self, const char *value) {
  self->className = value;
}

//  QList<QV4::VTable>::QList()
extern "C" Q_DECL_EXPORT
QList<QV4::VTable> *ritual_list_make_QV4__VTable() {
  return new QList<QV4::VTable>();
}

//  void QList<QV4::VTable>::append(const QV4::VTable &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QV4__VTable(
    QList<QV4::VTable> *self,
    const QV4::VTable *element) {
  self->append(*element);
}

//  qsizetype QList<QV4::VTable>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QV4__VTable(const QList<QV4::VTable> *self) {
  return self->size();
}

//  const QV4::VTable &QList<QV4::VTable>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QV4::VTable *ritual_list_at_QV4__VTable(
    const QList<QV4::VTable> *self,
    long long index) {
  return new QV4::VTable(self->at(index));
}

//  QList<QV4::VTable>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QV4__VTable(QList<QV4::VTable> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  reads the data member Destroy QV4::VTable::destroy
extern "C" Q_DECL_EXPORT
void *ritual_get_3QV46VTable7destroy(QV4::VTable *self) {
  return reinterpret_cast<void *>(self->destroy);
}

//  writes the data member Destroy QV4::VTable::destroy
extern "C" Q_DECL_EXPORT
void ritual_set_3QV46VTable7destroy(QV4::VTable *self, void *value) {
  self->destroy = reinterpret_cast<QV4::VTable::Destroy>(value);
}

//  reads the data member MarkObjects QV4::VTable::markObjects
extern "C" Q_DECL_EXPORT
void *ritual_get_3QV46VTable11markObjects(QV4::VTable *self) {
  return reinterpret_cast<void *>(self->markObjects);
}

//  writes the data member MarkObjects QV4::VTable::markObjects
extern "C" Q_DECL_EXPORT
void ritual_set_3QV46VTable11markObjects(QV4::VTable *self, void *value) {
  self->markObjects = reinterpret_cast<QV4::VTable::MarkObjects>(value);
}

//  reads the data member IsEqualTo QV4::VTable::isEqualTo
extern "C" Q_DECL_EXPORT
void *ritual_get_3QV46VTable9isEqualTo(QV4::VTable *self) {
  return reinterpret_cast<void *>(self->isEqualTo);
}

//  writes the data member IsEqualTo QV4::VTable::isEqualTo
extern "C" Q_DECL_EXPORT
void ritual_set_3QV46VTable9isEqualTo(QV4::VTable *self, void *value) {
  self->isEqualTo = reinterpret_cast<QV4::VTable::IsEqualTo>(value);
}

//  reads the data member Get QV4::VTable::get
extern "C" Q_DECL_EXPORT
void *ritual_get_3QV46VTable3get(QV4::VTable *self) {
  return reinterpret_cast<void *>(self->get);
}

//  writes the data member Get QV4::VTable::get
extern "C" Q_DECL_EXPORT
void ritual_set_3QV46VTable3get(QV4::VTable *self, void *value) {
  self->get = reinterpret_cast<QV4::VTable::Get>(value);
}

//  reads the data member Put QV4::VTable::put
extern "C" Q_DECL_EXPORT
void *ritual_get_3QV46VTable3put(QV4::VTable *self) {
  return reinterpret_cast<void *>(self->put);
}

//  writes the data member Put QV4::VTable::put
extern "C" Q_DECL_EXPORT
void ritual_set_3QV46VTable3put(QV4::VTable *self, void *value) {
  self->put = reinterpret_cast<QV4::VTable::Put>(value);
}

//  reads the data member DeleteProperty QV4::VTable::deleteProperty
extern "C" Q_DECL_EXPORT
void *ritual_get_3QV46VTable14deleteProperty(QV4::VTable *self) {
  return reinterpret_cast<void *>(self->deleteProperty);
}

//  writes the data member DeleteProperty QV4::VTable::deleteProperty
extern "C" Q_DECL_EXPORT
void ritual_set_3QV46VTable14deleteProperty(QV4::VTable *self, void *value) {
  self->deleteProperty = reinterpret_cast<QV4::VTable::DeleteProperty>(value);
}

//  reads the data member HasProperty QV4::VTable::hasProperty
extern "C" Q_DECL_EXPORT
void *ritual_get_3QV46VTable11hasProperty(QV4::VTable *self) {
  return reinterpret_cast<void *>(self->hasProperty);
}

//  writes the data member HasProperty QV4::VTable::hasProperty
extern "C" Q_DECL_EXPORT
void ritual_set_3QV46VTable11hasProperty(QV4::VTable *self, void *value) {
  self->hasProperty = reinterpret_cast<QV4::VTable::HasProperty>(value);
}

//  reads the data member GetOwnProperty QV4::VTable::getOwnProperty
extern "C" Q_DECL_EXPORT
void *ritual_get_3QV46VTable14getOwnProperty(QV4::VTable *self) {
  return reinterpret_cast<void *>(self->getOwnProperty);
}

//  writes the data member GetOwnProperty QV4::VTable::getOwnProperty
extern "C" Q_DECL_EXPORT
void ritual_set_3QV46VTable14getOwnProperty(QV4::VTable *self, void *value) {
  self->getOwnProperty = reinterpret_cast<QV4::VTable::GetOwnProperty>(value);
}

//  reads the data member DefineOwnProperty QV4::VTable::defineOwnProperty
extern "C" Q_DECL_EXPORT
void *ritual_get_3QV46VTable17defineOwnProperty(QV4::VTable *self) {
  return reinterpret_cast<void *>(self->defineOwnProperty);
}

//  writes the data member DefineOwnProperty QV4::VTable::defineOwnProperty
extern "C" Q_DECL_EXPORT
void ritual_set_3QV46VTable17defineOwnProperty(
    QV4::VTable *self,
    void *value) {
  self->defineOwnProperty = reinterpret_cast<QV4::VTable::DefineOwnProperty>(value);
}

//  reads the data member IsExtensible QV4::VTable::isExtensible
extern "C" Q_DECL_EXPORT
void *ritual_get_3QV46VTable12isExtensible(QV4::VTable *self) {
  return reinterpret_cast<void *>(self->isExtensible);
}

//  writes the data member IsExtensible QV4::VTable::isExtensible
extern "C" Q_DECL_EXPORT
void ritual_set_3QV46VTable12isExtensible(QV4::VTable *self, void *value) {
  self->isExtensible = reinterpret_cast<QV4::VTable::IsExtensible>(value);
}

//  reads the data member PreventExtensions QV4::VTable::preventExtensions
extern "C" Q_DECL_EXPORT
void *ritual_get_3QV46VTable17preventExtensions(QV4::VTable *self) {
  return reinterpret_cast<void *>(self->preventExtensions);
}

//  writes the data member PreventExtensions QV4::VTable::preventExtensions
extern "C" Q_DECL_EXPORT
void ritual_set_3QV46VTable17preventExtensions(
    QV4::VTable *self,
    void *value) {
  self->preventExtensions = reinterpret_cast<QV4::VTable::PreventExtensions>(value);
}

//  reads the data member GetPrototypeOf QV4::VTable::getPrototypeOf
extern "C" Q_DECL_EXPORT
void *ritual_get_3QV46VTable14getPrototypeOf(QV4::VTable *self) {
  return reinterpret_cast<void *>(self->getPrototypeOf);
}

//  writes the data member GetPrototypeOf QV4::VTable::getPrototypeOf
extern "C" Q_DECL_EXPORT
void ritual_set_3QV46VTable14getPrototypeOf(QV4::VTable *self, void *value) {
  self->getPrototypeOf = reinterpret_cast<QV4::VTable::GetPrototypeOf>(value);
}

//  reads the data member SetPrototypeOf QV4::VTable::setPrototypeOf
extern "C" Q_DECL_EXPORT
void *ritual_get_3QV46VTable14setPrototypeOf(QV4::VTable *self) {
  return reinterpret_cast<void *>(self->setPrototypeOf);
}

//  writes the data member SetPrototypeOf QV4::VTable::setPrototypeOf
extern "C" Q_DECL_EXPORT
void ritual_set_3QV46VTable14setPrototypeOf(QV4::VTable *self, void *value) {
  self->setPrototypeOf = reinterpret_cast<QV4::VTable::SetPrototypeOf>(value);
}

//  reads the data member GetLength QV4::VTable::getLength
extern "C" Q_DECL_EXPORT
void *ritual_get_3QV46VTable9getLength(QV4::VTable *self) {
  return reinterpret_cast<void *>(self->getLength);
}

//  writes the data member GetLength QV4::VTable::getLength
extern "C" Q_DECL_EXPORT
void ritual_set_3QV46VTable9getLength(QV4::VTable *self, void *value) {
  self->getLength = reinterpret_cast<QV4::VTable::GetLength>(value);
}

//  reads the data member OwnPropertyKeys QV4::VTable::ownPropertyKeys
extern "C" Q_DECL_EXPORT
void *ritual_get_3QV46VTable15ownPropertyKeys(QV4::VTable *self) {
  return reinterpret_cast<void *>(self->ownPropertyKeys);
}

//  writes the data member OwnPropertyKeys QV4::VTable::ownPropertyKeys
extern "C" Q_DECL_EXPORT
void ritual_set_3QV46VTable15ownPropertyKeys(
    QV4::VTable *self,
    void *value) {
  self->ownPropertyKeys = reinterpret_cast<QV4::VTable::OwnPropertyKeys>(value);
}

//  reads the data member InstanceOf QV4::VTable::instanceOf
extern "C" Q_DECL_EXPORT
void *ritual_get_3QV46VTable10instanceOf(QV4::VTable *self) {
  return reinterpret_cast<void *>(self->instanceOf);
}

//  writes the data member InstanceOf QV4::VTable::instanceOf
extern "C" Q_DECL_EXPORT
void ritual_set_3QV46VTable10instanceOf(QV4::VTable *self, void *value) {
  self->instanceOf = reinterpret_cast<QV4::VTable::InstanceOf>(value);
}

//  reads the data member Call QV4::VTable::call
extern "C" Q_DECL_EXPORT
void *ritual_get_3QV46VTable4call(QV4::VTable *self) {
  return reinterpret_cast<void *>(self->call);
}

//  writes the data member Call QV4::VTable::call
extern "C" Q_DECL_EXPORT
void ritual_set_3QV46VTable4call(QV4::VTable *self, void *value) {
  self->call = reinterpret_cast<QV4::VTable::Call>(value);
}

//  reads the data member CallAsConstructor QV4::VTable::callAsConstructor
extern "C" Q_DECL_EXPORT
void *ritual_get_3QV46VTable17callAsConstructor(QV4::VTable *self) {
  return reinterpret_cast<void *>(self->callAsConstructor);
}

//  writes the data member CallAsConstructor QV4::VTable::callAsConstructor
extern "C" Q_DECL_EXPORT
void ritual_set_3QV46VTable17callAsConstructor(
    QV4::VTable *self,
    void *value) {
  self->callAsConstructor = reinterpret_cast<QV4::VTable::CallAsConstructor>(value);
}

//  reads the data member CallWithMetaTypes QV4::VTable::callWithMetaTypes
extern "C" Q_DECL_EXPORT
void *ritual_get_3QV46VTable17callWithMetaTypes(QV4::VTable *self) {
  return reinterpret_cast<void *>(self->callWithMetaTypes);
}

//  writes the data member CallWithMetaTypes QV4::VTable::callWithMetaTypes
extern "C" Q_DECL_EXPORT
void ritual_set_3QV46VTable17callWithMetaTypes(
    QV4::VTable *self,
    void *value) {
  self->callWithMetaTypes = reinterpret_cast<QV4::VTable::CallWithMetaTypes>(value);
}

//  reads the data member ResolveLookupGetter
//      QV4::VTable::resolveLookupGetter
extern "C" Q_DECL_EXPORT
void *ritual_get_3QV46VTable19resolveLookupGetter(QV4::VTable *self) {
  return reinterpret_cast<void *>(self->resolveLookupGetter);
}

//  writes the data member ResolveLookupGetter
//      QV4::VTable::resolveLookupGetter
extern "C" Q_DECL_EXPORT
void ritual_set_3QV46VTable19resolveLookupGetter(
    QV4::VTable *self,
    void *value) {
  self->resolveLookupGetter = reinterpret_cast<QV4::VTable::ResolveLookupGetter>(value);
}

//  reads the data member ResolveLookupSetter
//      QV4::VTable::resolveLookupSetter
extern "C" Q_DECL_EXPORT
void *ritual_get_3QV46VTable19resolveLookupSetter(QV4::VTable *self) {
  return reinterpret_cast<void *>(self->resolveLookupSetter);
}

//  writes the data member ResolveLookupSetter
//      QV4::VTable::resolveLookupSetter
extern "C" Q_DECL_EXPORT
void ritual_set_3QV46VTable19resolveLookupSetter(
    QV4::VTable *self,
    void *value) {
  self->resolveLookupSetter = reinterpret_cast<QV4::VTable::ResolveLookupSetter>(value);
}

//  reads the data member Metacall QV4::VTable::metacall
extern "C" Q_DECL_EXPORT
void *ritual_get_3QV46VTable8metacall(QV4::VTable *self) {
  return reinterpret_cast<void *>(self->metacall);
}

//  writes the data member Metacall QV4::VTable::metacall
extern "C" Q_DECL_EXPORT
void ritual_set_3QV46VTable8metacall(QV4::VTable *self, void *value) {
  self->metacall = reinterpret_cast<QV4::VTable::Metacall>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::VTable, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_VTable() {
  return new QMetaType(QMetaType::fromType<QV4::VTable>());
}

//  the QMetaType of QList<QV4::VTable>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QV4__VTable() {
  return new QMetaType(QMetaType::fromType<QList<QV4::VTable>>());
}
