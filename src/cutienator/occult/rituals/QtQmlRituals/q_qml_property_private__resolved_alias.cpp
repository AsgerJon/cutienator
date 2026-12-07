//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlproperty_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlproperty_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlPropertyPrivate::ResolvedAlias::~ResolvedAlias()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQmlPropertyPrivate13ResolvedAliasD1Ev(
    QQmlPropertyPrivate::ResolvedAlias *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQml/private/qqmlpropertyindex_p.h>

//  QQmlPropertyPrivate::ResolvedAlias::ResolvedAlias()
extern "C" Q_DECL_EXPORT
QQmlPropertyPrivate::ResolvedAlias *ritual_ZN19QQmlPropertyPrivate13ResolvedAliasC1Ev() {
  return new QQmlPropertyPrivate::ResolvedAlias();
}

//  QQmlPropertyPrivate::ResolvedAlias::ResolvedAlias(const
//      QQmlPropertyPrivate::ResolvedAlias &other)
extern "C" Q_DECL_EXPORT
QQmlPropertyPrivate::ResolvedAlias *ritual_ZN19QQmlPropertyPrivate13ResolvedAliasC1ERKS0_(
    const QQmlPropertyPrivate::ResolvedAlias *other) {
  return new QQmlPropertyPrivate::ResolvedAlias(*other);
}

//  reads the data member QObject *
//      QQmlPropertyPrivate::ResolvedAlias::targetObject
extern "C" Q_DECL_EXPORT
QObject *ritual_get_19QQmlPropertyPrivate13ResolvedAlias12targetObject(
    QQmlPropertyPrivate::ResolvedAlias *self) {
  return self->targetObject;
}

//  writes the data member QObject *
//      QQmlPropertyPrivate::ResolvedAlias::targetObject
extern "C" Q_DECL_EXPORT
void ritual_set_19QQmlPropertyPrivate13ResolvedAlias12targetObject(
    QQmlPropertyPrivate::ResolvedAlias *self,
    QObject *value) {
  self->targetObject = value;
}

//  reads the data member QQmlPropertyIndex
//      QQmlPropertyPrivate::ResolvedAlias::targetIndex
extern "C" Q_DECL_EXPORT
QQmlPropertyIndex *ritual_get_19QQmlPropertyPrivate13ResolvedAlias11targetIndex(
    QQmlPropertyPrivate::ResolvedAlias *self) {
  return &self->targetIndex;
}

//  writes the data member QQmlPropertyIndex
//      QQmlPropertyPrivate::ResolvedAlias::targetIndex
extern "C" Q_DECL_EXPORT
void ritual_set_19QQmlPropertyPrivate13ResolvedAlias11targetIndex(
    QQmlPropertyPrivate::ResolvedAlias *self,
    const QQmlPropertyIndex *value) {
  self->targetIndex = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlPropertyPrivate::ResolvedAlias, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlPropertyPrivate_ResolvedAlias() {
  return new QMetaType(QMetaType::fromType<QQmlPropertyPrivate::ResolvedAlias>());
}
