//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qproperty_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qproperty_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QtPrivate::QBindingStatusAccessToken::~QBindingStatusAccessToken()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QtPrivate25QBindingStatusAccessTokenD1Ev(
    QtPrivate::QBindingStatusAccessToken *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QtPrivate::QBindingStatusAccessToken::QBindingStatusAccessToken()
extern "C" Q_DECL_EXPORT
QtPrivate::QBindingStatusAccessToken *ritual_ZN9QtPrivate25QBindingStatusAccessTokenC1Ev() {
  return new QtPrivate::QBindingStatusAccessToken();
}

//  QtPrivate::QBindingStatusAccessToken::QBindingStatusAccessToken(const
//      QtPrivate::QBindingStatusAccessToken &other)
extern "C" Q_DECL_EXPORT
QtPrivate::QBindingStatusAccessToken *ritual_ZN9QtPrivate25QBindingStatusAccessTokenC1ERKS0_(
    const QtPrivate::QBindingStatusAccessToken *other) {
  return new QtPrivate::QBindingStatusAccessToken(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QtPrivate::QBindingStatusAccessToken, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtPrivate_QBindingStatusAccessToken() {
  return new QMetaType(QMetaType::fromType<QtPrivate::QBindingStatusAccessToken>());
}
