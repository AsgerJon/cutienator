//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickpixmap_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickpixmap_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuickImageProviderPrivate::~QQuickImageProviderPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickImageProviderPrivateD1Ev(
    QQuickImageProviderPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQuickImageProviderPrivate::QQuickImageProviderPrivate()
extern "C" Q_DECL_EXPORT
QQuickImageProviderPrivate *ritual_ZN26QQuickImageProviderPrivateC1Ev() {
  return new QQuickImageProviderPrivate();
}

//  QQuickImageProviderPrivate::QQuickImageProviderPrivate(const
//      QQuickImageProviderPrivate &other)
extern "C" Q_DECL_EXPORT
QQuickImageProviderPrivate *ritual_ZN26QQuickImageProviderPrivateC1ERKS_(
    const QQuickImageProviderPrivate *other) {
  return new QQuickImageProviderPrivate(*other);
}

//  reads the data member QQuickImageProvider::Flags
//      QQuickImageProviderPrivate::flags
extern "C" Q_DECL_EXPORT
int ritual_get_26QQuickImageProviderPrivate5flags(
    QQuickImageProviderPrivate *self) {
  return static_cast<int>(self->flags.toInt());
}

//  writes the data member QQuickImageProvider::Flags
//      QQuickImageProviderPrivate::flags
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickImageProviderPrivate5flags(
    QQuickImageProviderPrivate *self,
    int value) {
  self->flags = QFlags<QQmlImageProviderBase::Flag>::fromInt(value);
}

//  reads the data member bool
//      QQuickImageProviderPrivate::isProviderWithOptions
extern "C" Q_DECL_EXPORT
bool ritual_get_26QQuickImageProviderPrivate21isProviderWithOptions(
    QQuickImageProviderPrivate *self) {
  return self->isProviderWithOptions;
}

//  writes the data member bool
//      QQuickImageProviderPrivate::isProviderWithOptions
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickImageProviderPrivate21isProviderWithOptions(
    QQuickImageProviderPrivate *self,
    bool value) {
  self->isProviderWithOptions = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  reads the data member QQuickImageProvider::ImageType
//      QQuickImageProviderPrivate::type
extern "C" Q_DECL_EXPORT
QQuickImageProvider::ImageType ritual_get_26QQuickImageProviderPrivate4type(
    QQuickImageProviderPrivate *self) {
  return self->type;
}

//  writes the data member QQuickImageProvider::ImageType
//      QQuickImageProviderPrivate::type
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickImageProviderPrivate4type(
    QQuickImageProviderPrivate *self,
    QQuickImageProvider::ImageType value) {
  self->type = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickImageProviderPrivate, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickImageProviderPrivate() {
  return new QMetaType(QMetaType::fromType<QQuickImageProviderPrivate>());
}
