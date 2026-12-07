//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4urlobject_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4urlobject_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QV4::UrlSearchParamsCtor::__dataTest()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV419UrlSearchParamsCtor10__dataTestEv(
    QV4::UrlSearchParamsCtor *self) {
  self->__dataTest();
}

//  QV4::Heap::UrlSearchParamsCtor *QV4::UrlSearchParamsCtor::d_unchecked()
//      const
extern "C" Q_DECL_EXPORT
QV4::Heap::UrlSearchParamsCtor *ritual_ZNK3QV419UrlSearchParamsCtor11d_uncheckedEv(
    const QV4::UrlSearchParamsCtor *self) {
  return self->d_unchecked();
}

//  QV4::Heap::UrlSearchParamsCtor *QV4::UrlSearchParamsCtor::d() const
extern "C" Q_DECL_EXPORT
QV4::Heap::UrlSearchParamsCtor *ritual_ZNK3QV419UrlSearchParamsCtor1dEv(
    const QV4::UrlSearchParamsCtor *self) {
  return self->d();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::UrlSearchParamsCtor, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_UrlSearchParamsCtor() {
  return new QMetaType(QMetaType::fromType<QV4::UrlSearchParamsCtor>());
}
