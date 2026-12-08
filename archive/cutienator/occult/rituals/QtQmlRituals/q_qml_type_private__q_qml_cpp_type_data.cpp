//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmltype_p_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmltype_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlTypePrivate::QQmlCppTypeData::~QQmlCppTypeData()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlTypePrivate15QQmlCppTypeDataD1Ev(
    QQmlTypePrivate::QQmlCppTypeData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>

//  QQmlTypePrivate::QQmlCppTypeData::QQmlCppTypeData()
extern "C" Q_DECL_EXPORT
QQmlTypePrivate::QQmlCppTypeData *ritual_ZN15QQmlTypePrivate15QQmlCppTypeDataC1Ev() {
  return new QQmlTypePrivate::QQmlCppTypeData();
}

//  QQmlTypePrivate::QQmlCppTypeData::QQmlCppTypeData(const
//      QQmlTypePrivate::QQmlCppTypeData &other)
extern "C" Q_DECL_EXPORT
QQmlTypePrivate::QQmlCppTypeData *ritual_ZN15QQmlTypePrivate15QQmlCppTypeDataC1ERKS0_(
    const QQmlTypePrivate::QQmlCppTypeData *other) {
  return new QQmlTypePrivate::QQmlCppTypeData(*other);
}

//  reads the data member int
//      QQmlTypePrivate::QQmlCppTypeData::allocationSize
extern "C" Q_DECL_EXPORT
int ritual_get_15QQmlTypePrivate15QQmlCppTypeData14allocationSize(
    QQmlTypePrivate::QQmlCppTypeData *self) {
  return self->allocationSize;
}

//  writes the data member int
//      QQmlTypePrivate::QQmlCppTypeData::allocationSize
extern "C" Q_DECL_EXPORT
void ritual_set_15QQmlTypePrivate15QQmlCppTypeData14allocationSize(
    QQmlTypePrivate::QQmlCppTypeData *self,
    int value) {
  self->allocationSize = value;
}

//  reads the data member void (*)(void *, void *)
//      QQmlTypePrivate::QQmlCppTypeData::newFunc
extern "C" Q_DECL_EXPORT
void *ritual_get_15QQmlTypePrivate15QQmlCppTypeData7newFunc(
    QQmlTypePrivate::QQmlCppTypeData *self) {
  return reinterpret_cast<void *>(self->newFunc);
}

//  writes the data member void (*)(void *, void *)
//      QQmlTypePrivate::QQmlCppTypeData::newFunc
extern "C" Q_DECL_EXPORT
void ritual_set_15QQmlTypePrivate15QQmlCppTypeData7newFunc(
    QQmlTypePrivate::QQmlCppTypeData *self,
    void *value) {
  self->newFunc = reinterpret_cast<void (*)(void *, void *)>(value);
}

//  reads the data member void * QQmlTypePrivate::QQmlCppTypeData::userdata
extern "C" Q_DECL_EXPORT
void *ritual_get_15QQmlTypePrivate15QQmlCppTypeData8userdata(
    QQmlTypePrivate::QQmlCppTypeData *self) {
  return self->userdata;
}

//  writes the data member void * QQmlTypePrivate::QQmlCppTypeData::userdata
extern "C" Q_DECL_EXPORT
void ritual_set_15QQmlTypePrivate15QQmlCppTypeData8userdata(
    QQmlTypePrivate::QQmlCppTypeData *self,
    void *value) {
  self->userdata = value;
}

//  reads the data member QString
//      QQmlTypePrivate::QQmlCppTypeData::noCreationReason
extern "C" Q_DECL_EXPORT
QString *ritual_get_15QQmlTypePrivate15QQmlCppTypeData16noCreationReason(
    QQmlTypePrivate::QQmlCppTypeData *self) {
  return new QString(self->noCreationReason);
}

//  writes the data member QString
//      QQmlTypePrivate::QQmlCppTypeData::noCreationReason
extern "C" Q_DECL_EXPORT
void ritual_set_15QQmlTypePrivate15QQmlCppTypeData16noCreationReason(
    QQmlTypePrivate::QQmlCppTypeData *self,
    const QString *value) {
  self->noCreationReason = *value;
}

//  reads the data member QVariant (*)(const QJSValue &)
//      QQmlTypePrivate::QQmlCppTypeData::createValueTypeFunc
extern "C" Q_DECL_EXPORT
void *ritual_get_15QQmlTypePrivate15QQmlCppTypeData19createValueTypeFunc(
    QQmlTypePrivate::QQmlCppTypeData *self) {
  return reinterpret_cast<void *>(self->createValueTypeFunc);
}

//  writes the data member QVariant (*)(const QJSValue &)
//      QQmlTypePrivate::QQmlCppTypeData::createValueTypeFunc
extern "C" Q_DECL_EXPORT
void ritual_set_15QQmlTypePrivate15QQmlCppTypeData19createValueTypeFunc(
    QQmlTypePrivate::QQmlCppTypeData *self,
    void *value) {
  self->createValueTypeFunc = reinterpret_cast<QVariant (*)(const QJSValue &)>(value);
}

//  reads the data member int
//      QQmlTypePrivate::QQmlCppTypeData::parserStatusCast
extern "C" Q_DECL_EXPORT
int ritual_get_15QQmlTypePrivate15QQmlCppTypeData16parserStatusCast(
    QQmlTypePrivate::QQmlCppTypeData *self) {
  return self->parserStatusCast;
}

//  writes the data member int
//      QQmlTypePrivate::QQmlCppTypeData::parserStatusCast
extern "C" Q_DECL_EXPORT
void ritual_set_15QQmlTypePrivate15QQmlCppTypeData16parserStatusCast(
    QQmlTypePrivate::QQmlCppTypeData *self,
    int value) {
  self->parserStatusCast = value;
}

//  reads the data member QObject *(*)(QObject *)
//      QQmlTypePrivate::QQmlCppTypeData::extFunc
extern "C" Q_DECL_EXPORT
void *ritual_get_15QQmlTypePrivate15QQmlCppTypeData7extFunc(
    QQmlTypePrivate::QQmlCppTypeData *self) {
  return reinterpret_cast<void *>(self->extFunc);
}

//  writes the data member QObject *(*)(QObject *)
//      QQmlTypePrivate::QQmlCppTypeData::extFunc
extern "C" Q_DECL_EXPORT
void ritual_set_15QQmlTypePrivate15QQmlCppTypeData7extFunc(
    QQmlTypePrivate::QQmlCppTypeData *self,
    void *value) {
  self->extFunc = reinterpret_cast<QObject *(*)(QObject *)>(value);
}

//  reads the data member const QMetaObject *
//      QQmlTypePrivate::QQmlCppTypeData::extMetaObject
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_get_15QQmlTypePrivate15QQmlCppTypeData13extMetaObject(
    QQmlTypePrivate::QQmlCppTypeData *self) {
  return self->extMetaObject;
}

//  writes the data member const QMetaObject *
//      QQmlTypePrivate::QQmlCppTypeData::extMetaObject
extern "C" Q_DECL_EXPORT
void ritual_set_15QQmlTypePrivate15QQmlCppTypeData13extMetaObject(
    QQmlTypePrivate::QQmlCppTypeData *self,
    const QMetaObject *value) {
  self->extMetaObject = value;
}

//  reads the data member QQmlCustomParser *
//      QQmlTypePrivate::QQmlCppTypeData::customParser
extern "C" Q_DECL_EXPORT
QQmlCustomParser *ritual_get_15QQmlTypePrivate15QQmlCppTypeData12customParser(
    QQmlTypePrivate::QQmlCppTypeData *self) {
  return self->customParser;
}

//  writes the data member QQmlCustomParser *
//      QQmlTypePrivate::QQmlCppTypeData::customParser
extern "C" Q_DECL_EXPORT
void ritual_set_15QQmlTypePrivate15QQmlCppTypeData12customParser(
    QQmlTypePrivate::QQmlCppTypeData *self,
    QQmlCustomParser *value) {
  self->customParser = value;
}

//  reads the data member QQmlAttachedPropertiesFunc
//      QQmlTypePrivate::QQmlCppTypeData::attachedPropertiesFunc
extern "C" Q_DECL_EXPORT
void *ritual_get_15QQmlTypePrivate15QQmlCppTypeData22attachedPropertiesFunc(
    QQmlTypePrivate::QQmlCppTypeData *self) {
  return reinterpret_cast<void *>(self->attachedPropertiesFunc);
}

//  writes the data member QQmlAttachedPropertiesFunc
//      QQmlTypePrivate::QQmlCppTypeData::attachedPropertiesFunc
extern "C" Q_DECL_EXPORT
void ritual_set_15QQmlTypePrivate15QQmlCppTypeData22attachedPropertiesFunc(
    QQmlTypePrivate::QQmlCppTypeData *self,
    void *value) {
  self->attachedPropertiesFunc = reinterpret_cast<QQmlAttachedPropertiesFunc>(value);
}

//  reads the data member const QMetaObject *
//      QQmlTypePrivate::QQmlCppTypeData::attachedPropertiesType
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_get_15QQmlTypePrivate15QQmlCppTypeData22attachedPropertiesType(
    QQmlTypePrivate::QQmlCppTypeData *self) {
  return self->attachedPropertiesType;
}

//  writes the data member const QMetaObject *
//      QQmlTypePrivate::QQmlCppTypeData::attachedPropertiesType
extern "C" Q_DECL_EXPORT
void ritual_set_15QQmlTypePrivate15QQmlCppTypeData22attachedPropertiesType(
    QQmlTypePrivate::QQmlCppTypeData *self,
    const QMetaObject *value) {
  self->attachedPropertiesType = value;
}

//  reads the data member int
//      QQmlTypePrivate::QQmlCppTypeData::propertyValueSourceCast
extern "C" Q_DECL_EXPORT
int ritual_get_15QQmlTypePrivate15QQmlCppTypeData23propertyValueSourceCast(
    QQmlTypePrivate::QQmlCppTypeData *self) {
  return self->propertyValueSourceCast;
}

//  writes the data member int
//      QQmlTypePrivate::QQmlCppTypeData::propertyValueSourceCast
extern "C" Q_DECL_EXPORT
void ritual_set_15QQmlTypePrivate15QQmlCppTypeData23propertyValueSourceCast(
    QQmlTypePrivate::QQmlCppTypeData *self,
    int value) {
  self->propertyValueSourceCast = value;
}

//  reads the data member int
//      QQmlTypePrivate::QQmlCppTypeData::propertyValueInterceptorCast
extern "C" Q_DECL_EXPORT
int ritual_get_15QQmlTypePrivate15QQmlCppTypeData28propertyValueInterceptorCast(
    QQmlTypePrivate::QQmlCppTypeData *self) {
  return self->propertyValueInterceptorCast;
}

//  writes the data member int
//      QQmlTypePrivate::QQmlCppTypeData::propertyValueInterceptorCast
extern "C" Q_DECL_EXPORT
void ritual_set_15QQmlTypePrivate15QQmlCppTypeData28propertyValueInterceptorCast(
    QQmlTypePrivate::QQmlCppTypeData *self,
    int value) {
  self->propertyValueInterceptorCast = value;
}

//  reads the data member int QQmlTypePrivate::QQmlCppTypeData::finalizerCast
extern "C" Q_DECL_EXPORT
int ritual_get_15QQmlTypePrivate15QQmlCppTypeData13finalizerCast(
    QQmlTypePrivate::QQmlCppTypeData *self) {
  return self->finalizerCast;
}

//  writes the data member int
//      QQmlTypePrivate::QQmlCppTypeData::finalizerCast
extern "C" Q_DECL_EXPORT
void ritual_set_15QQmlTypePrivate15QQmlCppTypeData13finalizerCast(
    QQmlTypePrivate::QQmlCppTypeData *self,
    int value) {
  self->finalizerCast = value;
}

//  reads the data member bool
//      QQmlTypePrivate::QQmlCppTypeData::registerEnumClassesUnscoped
extern "C" Q_DECL_EXPORT
bool ritual_get_15QQmlTypePrivate15QQmlCppTypeData27registerEnumClassesUnscoped(
    QQmlTypePrivate::QQmlCppTypeData *self) {
  return self->registerEnumClassesUnscoped;
}

//  writes the data member bool
//      QQmlTypePrivate::QQmlCppTypeData::registerEnumClassesUnscoped
extern "C" Q_DECL_EXPORT
void ritual_set_15QQmlTypePrivate15QQmlCppTypeData27registerEnumClassesUnscoped(
    QQmlTypePrivate::QQmlCppTypeData *self,
    bool value) {
  self->registerEnumClassesUnscoped = value;
}

//  reads the data member bool
//      QQmlTypePrivate::QQmlCppTypeData::registerEnumsFromRelatedTypes
extern "C" Q_DECL_EXPORT
bool ritual_get_15QQmlTypePrivate15QQmlCppTypeData29registerEnumsFromRelatedTypes(
    QQmlTypePrivate::QQmlCppTypeData *self) {
  return self->registerEnumsFromRelatedTypes;
}

//  writes the data member bool
//      QQmlTypePrivate::QQmlCppTypeData::registerEnumsFromRelatedTypes
extern "C" Q_DECL_EXPORT
void ritual_set_15QQmlTypePrivate15QQmlCppTypeData29registerEnumsFromRelatedTypes(
    QQmlTypePrivate::QQmlCppTypeData *self,
    bool value) {
  self->registerEnumsFromRelatedTypes = value;
}

//  reads the data member bool
//      QQmlTypePrivate::QQmlCppTypeData::constructValueType
extern "C" Q_DECL_EXPORT
bool ritual_get_15QQmlTypePrivate15QQmlCppTypeData18constructValueType(
    QQmlTypePrivate::QQmlCppTypeData *self) {
  return self->constructValueType;
}

//  writes the data member bool
//      QQmlTypePrivate::QQmlCppTypeData::constructValueType
extern "C" Q_DECL_EXPORT
void ritual_set_15QQmlTypePrivate15QQmlCppTypeData18constructValueType(
    QQmlTypePrivate::QQmlCppTypeData *self,
    bool value) {
  self->constructValueType = value;
}

//  reads the data member bool
//      QQmlTypePrivate::QQmlCppTypeData::populateValueType
extern "C" Q_DECL_EXPORT
bool ritual_get_15QQmlTypePrivate15QQmlCppTypeData17populateValueType(
    QQmlTypePrivate::QQmlCppTypeData *self) {
  return self->populateValueType;
}

//  writes the data member bool
//      QQmlTypePrivate::QQmlCppTypeData::populateValueType
extern "C" Q_DECL_EXPORT
void ritual_set_15QQmlTypePrivate15QQmlCppTypeData17populateValueType(
    QQmlTypePrivate::QQmlCppTypeData *self,
    bool value) {
  self->populateValueType = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlTypePrivate::QQmlCppTypeData, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlTypePrivate_QQmlCppTypeData() {
  return new QMetaType(QMetaType::fromType<QQmlTypePrivate::QQmlCppTypeData>());
}
