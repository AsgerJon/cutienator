//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/selectsignaldialog_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/6.12.0/QtDesigner/private/selectsignaldialog_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  qdesigner_internal::SelectSignalDialog::Method::Method()
extern "C" Q_DECL_EXPORT
qdesigner_internal::SelectSignalDialog::Method *ritual_ZN18qdesigner_internal18SelectSignalDialog6MethodC1Ev() {
  return new qdesigner_internal::SelectSignalDialog::Method();
}

//  qdesigner_internal::SelectSignalDialog::Method::Method(const QString &c,
//      const QString &s, const QStringList &p)
extern "C" Q_DECL_EXPORT
qdesigner_internal::SelectSignalDialog::Method *ritual_ZN18qdesigner_internal18SelectSignalDialog6MethodC1ERK7QStringS4_RK5QListIS2_E(
    const QString *c,
    const QString *s,
    const QList<QString> *p) {
  return new qdesigner_internal::SelectSignalDialog::Method(*c, *s, *p);
}

//  bool qdesigner_internal::SelectSignalDialog::Method::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18qdesigner_internal18SelectSignalDialog6Method7isValidEv(
    const qdesigner_internal::SelectSignalDialog::Method *self) {
  return self->isValid();
}

//  qdesigner_internal::SelectSignalDialog::Method::~Method()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal18SelectSignalDialog6MethodD1Ev(
    qdesigner_internal::SelectSignalDialog::Method *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  qdesigner_internal::SelectSignalDialog::Method::Method(const
//      qdesigner_internal::SelectSignalDialog::Method &other)
extern "C" Q_DECL_EXPORT
qdesigner_internal::SelectSignalDialog::Method *ritual_ZN18qdesigner_internal18SelectSignalDialog6MethodC1ERKS1_(
    const qdesigner_internal::SelectSignalDialog::Method *other) {
  return new qdesigner_internal::SelectSignalDialog::Method(*other);
}

//  reads the data member QString
//      qdesigner_internal::SelectSignalDialog::Method::className
extern "C" Q_DECL_EXPORT
QString *ritual_get_18qdesigner_internal18SelectSignalDialog6Method9className(
    qdesigner_internal::SelectSignalDialog::Method *self) {
  return new QString(self->className);
}

//  writes the data member QString
//      qdesigner_internal::SelectSignalDialog::Method::className
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal18SelectSignalDialog6Method9className(
    qdesigner_internal::SelectSignalDialog::Method *self,
    const QString *value) {
  self->className = *value;
}

//  reads the data member QString
//      qdesigner_internal::SelectSignalDialog::Method::signature
extern "C" Q_DECL_EXPORT
QString *ritual_get_18qdesigner_internal18SelectSignalDialog6Method9signature(
    qdesigner_internal::SelectSignalDialog::Method *self) {
  return new QString(self->signature);
}

//  writes the data member QString
//      qdesigner_internal::SelectSignalDialog::Method::signature
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal18SelectSignalDialog6Method9signature(
    qdesigner_internal::SelectSignalDialog::Method *self,
    const QString *value) {
  self->signature = *value;
}

//  reads the data member QStringList
//      qdesigner_internal::SelectSignalDialog::Method::parameterNames
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_18qdesigner_internal18SelectSignalDialog6Method14parameterNames(
    qdesigner_internal::SelectSignalDialog::Method *self) {
  return &self->parameterNames;
}

//  writes the data member QStringList
//      qdesigner_internal::SelectSignalDialog::Method::parameterNames
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal18SelectSignalDialog6Method14parameterNames(
    qdesigner_internal::SelectSignalDialog::Method *self,
    const QList<QString> *value) {
  self->parameterNames = *value;
}
