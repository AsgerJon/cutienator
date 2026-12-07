//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/qqmlmoduleregistration.h, Qt 6.12.0. Changes made here are lost.
#include <QtQml/QtQml>
#include <QtQml/qqmlmoduleregistration.h>

//  QQmlModuleRegistration::QQmlModuleRegistration(const char *uri, void
//      (*)() registerFunction)
extern "C" Q_DECL_EXPORT
QQmlModuleRegistration *ritual_ZN22QQmlModuleRegistrationC1EPKcPFvvE(
    const char *uri,
    void *registerFunction) {
  return new QQmlModuleRegistration(
      uri,
      reinterpret_cast<void (*)()>(registerFunction));
}

//  QQmlModuleRegistration::~QQmlModuleRegistration()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQmlModuleRegistrationD1Ev(QQmlModuleRegistration *self) {
  delete self;
}

#if QT_DEPRECATED_SINCE(6, 0)
//  QQmlModuleRegistration::QQmlModuleRegistration(const char *uri, int
//      majorVersion, void (*)() registerFunction)
extern "C" Q_DECL_EXPORT
QQmlModuleRegistration *ritual_ZN22QQmlModuleRegistrationC1EPKciPFvvE(
    const char *uri,
    int majorVersion,
    void *registerFunction) {
  return new QQmlModuleRegistration(
      uri,
      majorVersion,
      reinterpret_cast<void (*)()>(registerFunction));
}
#endif  // QT_DEPRECATED_SINCE(6, 0)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QQmlModuleRegistrationPrivate *
//      QQmlModuleRegistration::d
extern "C" Q_DECL_EXPORT
QQmlModuleRegistrationPrivate *ritual_get_22QQmlModuleRegistration1d(
    QQmlModuleRegistration *self) {
  return self->d;
}

//  writes the data member QQmlModuleRegistrationPrivate *
//      QQmlModuleRegistration::d
extern "C" Q_DECL_EXPORT
void ritual_set_22QQmlModuleRegistration1d(
    QQmlModuleRegistration *self,
    QQmlModuleRegistrationPrivate *value) {
  self->d = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlModuleRegistration, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlModuleRegistration() {
  return new QMetaType(QMetaType::fromType<QQmlModuleRegistration>());
}
