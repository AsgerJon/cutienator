//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qmimeprovider_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/qglobal.h>
#include <QtCore/private/qglobal_p.h>
#if QT_CONFIG(mimetype)
#if QT_CONFIG(mimetype)
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qmimeprovider_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  QMimeBinaryProvider::MimeTypeExtra::MimeTypeExtra()
extern "C" Q_DECL_EXPORT
QMimeBinaryProvider::MimeTypeExtra *ritual_ZN19QMimeBinaryProvider13MimeTypeExtraC1Ev() {
  return new QMimeBinaryProvider::MimeTypeExtra();
}

//  reads the data member QStringList
//      QMimeBinaryProvider::MimeTypeExtra::globPatterns
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_19QMimeBinaryProvider13MimeTypeExtra12globPatterns(
    QMimeBinaryProvider::MimeTypeExtra *self) {
  return &self->globPatterns;
}

//  writes the data member QStringList
//      QMimeBinaryProvider::MimeTypeExtra::globPatterns
extern "C" Q_DECL_EXPORT
void ritual_set_19QMimeBinaryProvider13MimeTypeExtra12globPatterns(
    QMimeBinaryProvider::MimeTypeExtra *self,
    const QList<QString> *value) {
  self->globPatterns = *value;
}

//  reads the data member bool
//      QMimeBinaryProvider::MimeTypeExtra::hasGlobDeleteAll
extern "C" Q_DECL_EXPORT
bool ritual_get_19QMimeBinaryProvider13MimeTypeExtra16hasGlobDeleteAll(
    QMimeBinaryProvider::MimeTypeExtra *self) {
  return self->hasGlobDeleteAll;
}

//  writes the data member bool
//      QMimeBinaryProvider::MimeTypeExtra::hasGlobDeleteAll
extern "C" Q_DECL_EXPORT
void ritual_set_19QMimeBinaryProvider13MimeTypeExtra16hasGlobDeleteAll(
    QMimeBinaryProvider::MimeTypeExtra *self,
    bool value) {
  self->hasGlobDeleteAll = value;
}

#endif  // QT_CONFIG(mimetype)
#endif  // QT_CONFIG(mimetype)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(mimetype)
#if QT_CONFIG(mimetype)

//  QMimeBinaryProvider::MimeTypeExtra::~MimeTypeExtra()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QMimeBinaryProvider13MimeTypeExtraD1Ev(
    QMimeBinaryProvider::MimeTypeExtra *self) {
  delete self;
}

#endif  // QT_CONFIG(mimetype)
#endif  // QT_CONFIG(mimetype)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(mimetype)
#if QT_CONFIG(mimetype)

//  the QMetaType of QMimeBinaryProvider::MimeTypeExtra, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QMimeBinaryProvider_MimeTypeExtra() {
  return new QMetaType(QMetaType::fromType<QMimeBinaryProvider::MimeTypeExtra>());
}

#endif  // QT_CONFIG(mimetype)
#endif  // QT_CONFIG(mimetype)
