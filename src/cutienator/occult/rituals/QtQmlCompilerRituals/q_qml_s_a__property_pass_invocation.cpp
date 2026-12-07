//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmlsa_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtQmlCompiler/QtQmlCompiler>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlCompiler/private/qqmlsa_p.h>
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

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtQmlCompiler/qqmlsa.h>

//  reads the data member std::shared_ptr<QQmlSA::PropertyPass>
//      QQmlSA::PropertyPassInvocation::pass
extern "C" Q_DECL_EXPORT
std::shared_ptr<QQmlSA::PropertyPass> *ritual_get_6QQmlSA22PropertyPassInvocation4pass(
    QQmlSA::PropertyPassInvocation *self) {
  return new std::shared_ptr<QQmlSA::PropertyPass>(self->pass);
}

//  writes the data member std::shared_ptr<QQmlSA::PropertyPass>
//      QQmlSA::PropertyPassInvocation::pass
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlSA22PropertyPassInvocation4pass(
    QQmlSA::PropertyPassInvocation *self,
    const std::shared_ptr<QQmlSA::PropertyPass> *value) {
  self->pass = value ? *value : std::shared_ptr<QQmlSA::PropertyPass>();
}

//  a std::shared_ptr<QQmlSA::PropertyPass> Python holds (get)
extern "C" Q_DECL_EXPORT
QQmlSA::PropertyPass *ritual_get_QQmlSA_PropertyPassInvocation__ssp_QQmlSA_PropertyPass(
    std::shared_ptr<QQmlSA::PropertyPass> *self) {
  return self->get();
}

//  a std::shared_ptr<QQmlSA::PropertyPass> Python holds (share)
extern "C" Q_DECL_EXPORT
std::shared_ptr<QQmlSA::PropertyPass> *ritual_share_QQmlSA_PropertyPassInvocation__ssp_QQmlSA_PropertyPass(
    QQmlSA::PropertyPass *self) {
  return new std::shared_ptr<QQmlSA::PropertyPass>(self);
}

//  a std::shared_ptr<QQmlSA::PropertyPass> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_QQmlSA_PropertyPassInvocation__ssp_QQmlSA_PropertyPass(
    std::shared_ptr<QQmlSA::PropertyPass> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlSA::PropertyPassInvocation, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlSA_PropertyPassInvocation() {
  return new QMetaType(QMetaType::fromType<QQmlSA::PropertyPassInvocation>());
}
