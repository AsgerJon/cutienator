//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/6.12.0/QtNetwork/private/qhttp2configuration_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtNetwork/qtnetworkglobal.h>
#include <QtNetwork/private/qtnetworkglobal_p.h>
#if QT_CONFIG(http)
#include <QtNetwork/private/qtnetworkglobal_p.h>
#include <QtNetwork/QtNetwork>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/private/qhttp2configuration_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#if QT_CONFIG(http)
#include <QtNetwork/qhttp2configuration.h>
#endif

//  QHttp2ConfigurationPrivate
//      *QHttp2ConfigurationPrivate::get(QHttp2Configuration &config)
extern "C" Q_DECL_EXPORT
QHttp2ConfigurationPrivate *ritual_ZN26QHttp2ConfigurationPrivate3getER19QHttp2Configuration(
    QHttp2Configuration *config) {
  return QHttp2ConfigurationPrivate::get(*config);
}

//  const QHttp2ConfigurationPrivate *QHttp2ConfigurationPrivate::get(const
//      QHttp2Configuration &config)
extern "C" Q_DECL_EXPORT
const QHttp2ConfigurationPrivate *ritual_ZN26QHttp2ConfigurationPrivate3getERK19QHttp2Configuration(
    const QHttp2Configuration *config) {
  return QHttp2ConfigurationPrivate::get(*config);
}

//  QHttp2ConfigurationPrivate::~QHttp2ConfigurationPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QHttp2ConfigurationPrivateD1Ev(
    QHttp2ConfigurationPrivate *self) {
  delete self;
}

#endif  // QT_CONFIG(http)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(http)

//  QHttp2ConfigurationPrivate::QHttp2ConfigurationPrivate()
extern "C" Q_DECL_EXPORT
QHttp2ConfigurationPrivate *ritual_ZN26QHttp2ConfigurationPrivateC1Ev() {
  return new QHttp2ConfigurationPrivate();
}

//  QHttp2ConfigurationPrivate::QHttp2ConfigurationPrivate(const
//      QHttp2ConfigurationPrivate &other)
extern "C" Q_DECL_EXPORT
QHttp2ConfigurationPrivate *ritual_ZN26QHttp2ConfigurationPrivateC1ERKS_(
    const QHttp2ConfigurationPrivate *other) {
  return new QHttp2ConfigurationPrivate(*other);
}

//  reads the data member unsigned int
//      QHttp2ConfigurationPrivate::sessionWindowSize
extern "C" Q_DECL_EXPORT
unsigned int ritual_get_26QHttp2ConfigurationPrivate17sessionWindowSize(
    QHttp2ConfigurationPrivate *self) {
  return self->sessionWindowSize;
}

//  writes the data member unsigned int
//      QHttp2ConfigurationPrivate::sessionWindowSize
extern "C" Q_DECL_EXPORT
void ritual_set_26QHttp2ConfigurationPrivate17sessionWindowSize(
    QHttp2ConfigurationPrivate *self,
    unsigned int value) {
  self->sessionWindowSize = value;
}

//  reads the data member unsigned int
//      QHttp2ConfigurationPrivate::streamWindowSize
extern "C" Q_DECL_EXPORT
unsigned int ritual_get_26QHttp2ConfigurationPrivate16streamWindowSize(
    QHttp2ConfigurationPrivate *self) {
  return self->streamWindowSize;
}

//  writes the data member unsigned int
//      QHttp2ConfigurationPrivate::streamWindowSize
extern "C" Q_DECL_EXPORT
void ritual_set_26QHttp2ConfigurationPrivate16streamWindowSize(
    QHttp2ConfigurationPrivate *self,
    unsigned int value) {
  self->streamWindowSize = value;
}

//  reads the data member unsigned int
//      QHttp2ConfigurationPrivate::maxFrameSize
extern "C" Q_DECL_EXPORT
unsigned int ritual_get_26QHttp2ConfigurationPrivate12maxFrameSize(
    QHttp2ConfigurationPrivate *self) {
  return self->maxFrameSize;
}

//  writes the data member unsigned int
//      QHttp2ConfigurationPrivate::maxFrameSize
extern "C" Q_DECL_EXPORT
void ritual_set_26QHttp2ConfigurationPrivate12maxFrameSize(
    QHttp2ConfigurationPrivate *self,
    unsigned int value) {
  self->maxFrameSize = value;
}

//  reads the data member unsigned int
//      QHttp2ConfigurationPrivate::maxConcurrentStreams
extern "C" Q_DECL_EXPORT
unsigned int ritual_get_26QHttp2ConfigurationPrivate20maxConcurrentStreams(
    QHttp2ConfigurationPrivate *self) {
  return self->maxConcurrentStreams;
}

//  writes the data member unsigned int
//      QHttp2ConfigurationPrivate::maxConcurrentStreams
extern "C" Q_DECL_EXPORT
void ritual_set_26QHttp2ConfigurationPrivate20maxConcurrentStreams(
    QHttp2ConfigurationPrivate *self,
    unsigned int value) {
  self->maxConcurrentStreams = value;
}

//  reads the data member quint32
//      QHttp2ConfigurationPrivate::maxHeaderListSize
extern "C" Q_DECL_EXPORT
quint32 ritual_get_26QHttp2ConfigurationPrivate17maxHeaderListSize(
    QHttp2ConfigurationPrivate *self) {
  return self->maxHeaderListSize;
}

//  writes the data member quint32
//      QHttp2ConfigurationPrivate::maxHeaderListSize
extern "C" Q_DECL_EXPORT
void ritual_set_26QHttp2ConfigurationPrivate17maxHeaderListSize(
    QHttp2ConfigurationPrivate *self,
    quint32 value) {
  self->maxHeaderListSize = value;
}

//  reads the data member bool QHttp2ConfigurationPrivate::pushEnabled
extern "C" Q_DECL_EXPORT
bool ritual_get_26QHttp2ConfigurationPrivate11pushEnabled(
    QHttp2ConfigurationPrivate *self) {
  return self->pushEnabled;
}

//  writes the data member bool QHttp2ConfigurationPrivate::pushEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_26QHttp2ConfigurationPrivate11pushEnabled(
    QHttp2ConfigurationPrivate *self,
    bool value) {
  self->pushEnabled = value;
}

//  reads the data member bool
//      QHttp2ConfigurationPrivate::huffmanCompressionEnabled
extern "C" Q_DECL_EXPORT
bool ritual_get_26QHttp2ConfigurationPrivate25huffmanCompressionEnabled(
    QHttp2ConfigurationPrivate *self) {
  return self->huffmanCompressionEnabled;
}

//  writes the data member bool
//      QHttp2ConfigurationPrivate::huffmanCompressionEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_26QHttp2ConfigurationPrivate25huffmanCompressionEnabled(
    QHttp2ConfigurationPrivate *self,
    bool value) {
  self->huffmanCompressionEnabled = value;
}

#endif  // QT_CONFIG(http)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(http)

//  the QMetaType of QHttp2ConfigurationPrivate, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QHttp2ConfigurationPrivate() {
  return new QMetaType(QMetaType::fromType<QHttp2ConfigurationPrivate>());
}

#endif  // QT_CONFIG(http)
