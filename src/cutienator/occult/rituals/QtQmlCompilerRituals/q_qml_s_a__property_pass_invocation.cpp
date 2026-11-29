//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmlsa_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtQmlCompiler/QtQmlCompiler>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmlsa_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlSA::PropertyPassInvocation::~PropertyPassInvocation()
extern "C" Q_DECL_EXPORT
void ritual_ZN6QQmlSA22PropertyPassInvocationD1Ev(
    QQmlSA::PropertyPassInvocation *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>

//  QQmlSA::PropertyPassInvocation::PropertyPassInvocation()
extern "C" Q_DECL_EXPORT
QQmlSA::PropertyPassInvocation *ritual_ZN6QQmlSA22PropertyPassInvocationC1Ev() {
  return new QQmlSA::PropertyPassInvocation();
}

//  QQmlSA::PropertyPassInvocation::PropertyPassInvocation(const
//      QQmlSA::PropertyPassInvocation &other)
extern "C" Q_DECL_EXPORT
QQmlSA::PropertyPassInvocation *ritual_ZN6QQmlSA22PropertyPassInvocationC1ERKS0_(
    const QQmlSA::PropertyPassInvocation *other) {
  return new QQmlSA::PropertyPassInvocation(*other);
}

//  reads the data member QString QQmlSA::PropertyPassInvocation::property
extern "C" Q_DECL_EXPORT
QString *ritual_get_6QQmlSA22PropertyPassInvocation8property(
    QQmlSA::PropertyPassInvocation *self) {
  return new QString(self->property);
}

//  writes the data member QString QQmlSA::PropertyPassInvocation::property
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlSA22PropertyPassInvocation8property(
    QQmlSA::PropertyPassInvocation *self,
    const QString *value) {
  self->property = *value;
}

//  reads the data member bool
//      QQmlSA::PropertyPassInvocation::allowInheritance
extern "C" Q_DECL_EXPORT
bool ritual_get_6QQmlSA22PropertyPassInvocation16allowInheritance(
    QQmlSA::PropertyPassInvocation *self) {
  return self->allowInheritance;
}

//  writes the data member bool
//      QQmlSA::PropertyPassInvocation::allowInheritance
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlSA22PropertyPassInvocation16allowInheritance(
    QQmlSA::PropertyPassInvocation *self,
    bool value) {
  self->allowInheritance = value;
}
