//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qproperty_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/6.12.0/QtCore/private/qproperty_p.h>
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
