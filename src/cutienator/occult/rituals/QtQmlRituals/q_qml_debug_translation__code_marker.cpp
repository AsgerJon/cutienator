//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmldebugtranslationprotocol_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQml/qtqmlglobal.h>
#include <QtQml/private/qtqmlglobal_p.h>
#if QT_CONFIG(qml_debug)
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmldebugtranslationprotocol_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QDataStream &operator>>(QDataStream &stream, CodeMarker &codeMarker)
extern "C" Q_DECL_EXPORT
QDataStream *ritual_ZN20QQmlDebugTranslationrsER11QDataStreamRNS_10CodeMarkerE(
    QDataStream *stream,
    QQmlDebugTranslation::CodeMarker *codeMarker) {
  return &(operator>>(*stream, *codeMarker));
}

//  QDataStream &operator<<(QDataStream &stream, const CodeMarker
//      &codeMarker)
extern "C" Q_DECL_EXPORT
QDataStream *ritual_ZN20QQmlDebugTranslationlsER11QDataStreamRKNS_10CodeMarkerE(
    QDataStream *stream,
    const QQmlDebugTranslation::CodeMarker *codeMarker) {
  return &(operator<<(*stream, *codeMarker));
}

//  bool operator<(const CodeMarker &first, const CodeMarker &second)
extern "C" Q_DECL_EXPORT
bool ritual_ZN20QQmlDebugTranslationltERKNS_10CodeMarkerES2_(
    const QQmlDebugTranslation::CodeMarker *first,
    const QQmlDebugTranslation::CodeMarker *second) {
  return operator<(*first, *second);
}

//  bool operator==(const CodeMarker &first, const CodeMarker &second)
extern "C" Q_DECL_EXPORT
bool ritual_ZN20QQmlDebugTranslationeqERKNS_10CodeMarkerES2_(
    const QQmlDebugTranslation::CodeMarker *first,
    const QQmlDebugTranslation::CodeMarker *second) {
  return operator==(*first, *second);
}

//  QQmlDebugTranslation::CodeMarker::~CodeMarker()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQmlDebugTranslation10CodeMarkerD1Ev(
    QQmlDebugTranslation::CodeMarker *self) {
  delete self;
}

#endif  // QT_CONFIG(qml_debug)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(qml_debug)
#include <QtCore/qurl.h>

//  QQmlDebugTranslation::CodeMarker::CodeMarker()
extern "C" Q_DECL_EXPORT
QQmlDebugTranslation::CodeMarker *ritual_ZN20QQmlDebugTranslation10CodeMarkerC1Ev() {
  return new QQmlDebugTranslation::CodeMarker();
}

//  QQmlDebugTranslation::CodeMarker::CodeMarker(const
//      QQmlDebugTranslation::CodeMarker &other)
extern "C" Q_DECL_EXPORT
QQmlDebugTranslation::CodeMarker *ritual_ZN20QQmlDebugTranslation10CodeMarkerC1ERKS0_(
    const QQmlDebugTranslation::CodeMarker *other) {
  return new QQmlDebugTranslation::CodeMarker(*other);
}

//  reads the data member QUrl QQmlDebugTranslation::CodeMarker::url
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_20QQmlDebugTranslation10CodeMarker3url(
    QQmlDebugTranslation::CodeMarker *self) {
  return &self->url;
}

//  writes the data member QUrl QQmlDebugTranslation::CodeMarker::url
extern "C" Q_DECL_EXPORT
void ritual_set_20QQmlDebugTranslation10CodeMarker3url(
    QQmlDebugTranslation::CodeMarker *self,
    const QUrl *value) {
  self->url = *value;
}

//  reads the data member int QQmlDebugTranslation::CodeMarker::line
extern "C" Q_DECL_EXPORT
int ritual_get_20QQmlDebugTranslation10CodeMarker4line(
    QQmlDebugTranslation::CodeMarker *self) {
  return self->line;
}

//  writes the data member int QQmlDebugTranslation::CodeMarker::line
extern "C" Q_DECL_EXPORT
void ritual_set_20QQmlDebugTranslation10CodeMarker4line(
    QQmlDebugTranslation::CodeMarker *self,
    int value) {
  self->line = value;
}

//  reads the data member int QQmlDebugTranslation::CodeMarker::column
extern "C" Q_DECL_EXPORT
int ritual_get_20QQmlDebugTranslation10CodeMarker6column(
    QQmlDebugTranslation::CodeMarker *self) {
  return self->column;
}

//  writes the data member int QQmlDebugTranslation::CodeMarker::column
extern "C" Q_DECL_EXPORT
void ritual_set_20QQmlDebugTranslation10CodeMarker6column(
    QQmlDebugTranslation::CodeMarker *self,
    int value) {
  self->column = value;
}

#endif  // QT_CONFIG(qml_debug)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(qml_debug)

//  the QMetaType of QQmlDebugTranslation::CodeMarker, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlDebugTranslation_CodeMarker() {
  return new QMetaType(QMetaType::fromType<QQmlDebugTranslation::CodeMarker>());
}

#endif  // QT_CONFIG(qml_debug)
