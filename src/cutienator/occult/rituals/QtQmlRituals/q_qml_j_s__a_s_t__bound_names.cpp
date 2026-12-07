//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmljsast_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmljsast_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  int QQmlJS::AST::BoundNames::indexOf(const QString &name, int from) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK6QQmlJS3AST10BoundNames7indexOfERK7QStringi(
    const QQmlJS::AST::BoundNames *self,
    const QString *name,
    int from) {
  return self->indexOf(*name, from);
}

//  bool QQmlJS::AST::BoundNames::contains(const QString &name) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK6QQmlJS3AST10BoundNames8containsERK7QString(
    const QQmlJS::AST::BoundNames *self,
    const QString *name) {
  return self->contains(*name);
}

//  QQmlJS::AST::BoundNames::~BoundNames()
extern "C" Q_DECL_EXPORT
void ritual_ZN6QQmlJS3AST10BoundNamesD1Ev(QQmlJS::AST::BoundNames *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlJS::AST::BoundNames::BoundNames()
extern "C" Q_DECL_EXPORT
QQmlJS::AST::BoundNames *ritual_ZN6QQmlJS3AST10BoundNamesC1Ev() {
  return new QQmlJS::AST::BoundNames();
}

//  QQmlJS::AST::BoundNames::BoundNames(const QQmlJS::AST::BoundNames &other)
extern "C" Q_DECL_EXPORT
QQmlJS::AST::BoundNames *ritual_ZN6QQmlJS3AST10BoundNamesC1ERKS1_(
    const QQmlJS::AST::BoundNames *other) {
  return new QQmlJS::AST::BoundNames(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJS::AST::BoundNames, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJS_AST_BoundNames() {
  return new QMetaType(QMetaType::fromType<QQmlJS::AST::BoundNames>());
}
