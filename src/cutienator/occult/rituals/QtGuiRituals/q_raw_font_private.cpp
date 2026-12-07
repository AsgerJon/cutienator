//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qrawfont_p.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if !defined(QT_NO_RAWFONT)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qrawfont_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#include <QtGui/qrawfont.h>

//  QRawFontPrivate::QRawFontPrivate()
extern "C" Q_DECL_EXPORT
QRawFontPrivate *ritual_ZN15QRawFontPrivateC1Ev() {
  return new QRawFontPrivate();
}

//  QRawFontPrivate::QRawFontPrivate(const QRawFontPrivate &other)
extern "C" Q_DECL_EXPORT
QRawFontPrivate *ritual_ZN15QRawFontPrivateC1ERKS_(
    const QRawFontPrivate *other) {
  return new QRawFontPrivate(*other);
}

//  QRawFontPrivate::~QRawFontPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QRawFontPrivateD1Ev(QRawFontPrivate *self) {
  delete self;
}

//  void QRawFontPrivate::cleanUp()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QRawFontPrivate7cleanUpEv(QRawFontPrivate *self) {
  self->cleanUp();
}

//  bool QRawFontPrivate::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QRawFontPrivate7isValidEv(const QRawFontPrivate *self) {
  return self->isValid();
}

//  void QRawFontPrivate::setFontEngine(QFontEngine *engine)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QRawFontPrivate13setFontEngineEP11QFontEngine(
    QRawFontPrivate *self,
    QFontEngine *engine) {
  self->setFontEngine(engine);
}

//  void QRawFontPrivate::loadFromData(const QByteArray &fontData, qreal
//      pixelSize, QFont::HintingPreference hintingPreference)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QRawFontPrivate12loadFromDataERK10QByteArraydN5QFont17HintingPreferenceE(
    QRawFontPrivate *self,
    const QByteArray *fontData,
    qreal pixelSize,
    QFont::HintingPreference hintingPreference) {
  self->loadFromData(*fontData, pixelSize, hintingPreference);
}

//  QRawFontPrivate *QRawFontPrivate::get(const QRawFont &font)
extern "C" Q_DECL_EXPORT
QRawFontPrivate *ritual_ZN15QRawFontPrivate3getERK8QRawFont(
    const QRawFont *font) {
  return QRawFontPrivate::get(*font);
}

#endif  // !defined(QT_NO_RAWFONT)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_RAWFONT)
#include <QtCore/qatomic.h>

//  reads the data member QFontEngine * QRawFontPrivate::fontEngine
extern "C" Q_DECL_EXPORT
QFontEngine *ritual_get_15QRawFontPrivate10fontEngine(
    QRawFontPrivate *self) {
  return self->fontEngine;
}

//  writes the data member QFontEngine * QRawFontPrivate::fontEngine
extern "C" Q_DECL_EXPORT
void ritual_set_15QRawFontPrivate10fontEngine(
    QRawFontPrivate *self,
    QFontEngine *value) {
  self->fontEngine = value;
}

//  reads the data member QFont::HintingPreference
//      QRawFontPrivate::hintingPreference
extern "C" Q_DECL_EXPORT
QFont::HintingPreference ritual_get_15QRawFontPrivate17hintingPreference(
    QRawFontPrivate *self) {
  return self->hintingPreference;
}

//  writes the data member QFont::HintingPreference
//      QRawFontPrivate::hintingPreference
extern "C" Q_DECL_EXPORT
void ritual_set_15QRawFontPrivate17hintingPreference(
    QRawFontPrivate *self,
    QFont::HintingPreference value) {
  self->hintingPreference = value;
}

//  reads the data member QAtomicInt QRawFontPrivate::ref
extern "C" Q_DECL_EXPORT
QAtomicInt *ritual_get_15QRawFontPrivate3ref(QRawFontPrivate *self) {
  return &self->ref;
}

//  writes the data member QAtomicInt QRawFontPrivate::ref
extern "C" Q_DECL_EXPORT
void ritual_set_15QRawFontPrivate3ref(
    QRawFontPrivate *self,
    const QAtomicInt *value) {
  self->ref = *value;
}

//  reads the data member QThread * QRawFontPrivate::thread
extern "C" Q_DECL_EXPORT
QThread *ritual_get_15QRawFontPrivate6thread(QRawFontPrivate *self) {
  return self->thread;
}

//  writes the data member QThread * QRawFontPrivate::thread
extern "C" Q_DECL_EXPORT
void ritual_set_15QRawFontPrivate6thread(
    QRawFontPrivate *self,
    QThread *value) {
  self->thread = value;
}

#endif  // !defined(QT_NO_RAWFONT)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_RAWFONT)

//  the QMetaType of QRawFontPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRawFontPrivate() {
  return new QMetaType(QMetaType::fromType<QRawFontPrivate>());
}

#endif  // !defined(QT_NO_RAWFONT)
