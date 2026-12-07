//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljsscopesbyid_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtQmlCompiler/QtQmlCompiler>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlCompiler/private/qqmljsscopesbyid_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlJSScopesById::IdWithScope::~IdWithScope()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlJSScopesById11IdWithScopeD1Ev(
    QQmlJSScopesById::IdWithScope *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>

//  QQmlJSScopesById::IdWithScope::IdWithScope()
extern "C" Q_DECL_EXPORT
QQmlJSScopesById::IdWithScope *ritual_ZN16QQmlJSScopesById11IdWithScopeC1Ev() {
  return new QQmlJSScopesById::IdWithScope();
}

//  QQmlJSScopesById::IdWithScope::IdWithScope(const
//      QQmlJSScopesById::IdWithScope &other)
extern "C" Q_DECL_EXPORT
QQmlJSScopesById::IdWithScope *ritual_ZN16QQmlJSScopesById11IdWithScopeC1ERKS0_(
    const QQmlJSScopesById::IdWithScope *other) {
  return new QQmlJSScopesById::IdWithScope(*other);
}

//  reads the data member QString QQmlJSScopesById::IdWithScope::id
extern "C" Q_DECL_EXPORT
QString *ritual_get_16QQmlJSScopesById11IdWithScope2id(
    QQmlJSScopesById::IdWithScope *self) {
  return new QString(self->id);
}

//  writes the data member QString QQmlJSScopesById::IdWithScope::id
extern "C" Q_DECL_EXPORT
void ritual_set_16QQmlJSScopesById11IdWithScope2id(
    QQmlJSScopesById::IdWithScope *self,
    const QString *value) {
  self->id = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJSScopesById::IdWithScope, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJSScopesById_IdWithScope() {
  return new QMetaType(QMetaType::fromType<QQmlJSScopesById::IdWithScope>());
}
