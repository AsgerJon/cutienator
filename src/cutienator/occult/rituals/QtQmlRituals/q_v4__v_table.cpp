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
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#include <QtQml/6.12.0/QtQml/private/qv4object_p.h>
#include <QtQml/6.12.0/QtQml/private/qv4vtable_p.h>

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
