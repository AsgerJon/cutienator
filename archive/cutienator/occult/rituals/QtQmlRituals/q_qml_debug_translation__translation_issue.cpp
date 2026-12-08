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
#include <QtCore/qstring.h>

//  QDataStream &operator>>(QDataStream &stream, TranslationIssue &issue)
extern "C" Q_DECL_EXPORT
QDataStream *ritual_ZN20QQmlDebugTranslationrsER11QDataStreamRNS_16TranslationIssueE(
    QDataStream *stream,
    QQmlDebugTranslation::TranslationIssue *issue) {
  return &(operator>>(*stream, *issue));
}

//  QDataStream &operator<<(QDataStream &stream, const TranslationIssue
//      &issue)
extern "C" Q_DECL_EXPORT
QDataStream *ritual_ZN20QQmlDebugTranslationlsER11QDataStreamRKNS_16TranslationIssueE(
    QDataStream *stream,
    const QQmlDebugTranslation::TranslationIssue *issue) {
  return &(operator<<(*stream, *issue));
}

//  bool operator==(const TranslationIssue &first, const TranslationIssue
//      &second)
extern "C" Q_DECL_EXPORT
bool ritual_ZN20QQmlDebugTranslationeqERKNS_16TranslationIssueES2_(
    const QQmlDebugTranslation::TranslationIssue *first,
    const QQmlDebugTranslation::TranslationIssue *second) {
  return operator==(*first, *second);
}

//  QString QQmlDebugTranslation::TranslationIssue::toDebugString() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK20QQmlDebugTranslation16TranslationIssue13toDebugStringEv(
    const QQmlDebugTranslation::TranslationIssue *self) {
  return new QString(self->toDebugString());
}

//  QQmlDebugTranslation::TranslationIssue::~TranslationIssue()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQmlDebugTranslation16TranslationIssueD1Ev(
    QQmlDebugTranslation::TranslationIssue *self) {
  delete self;
}

#endif  // QT_CONFIG(qml_debug)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(qml_debug)

//  QQmlDebugTranslation::TranslationIssue::TranslationIssue()
extern "C" Q_DECL_EXPORT
QQmlDebugTranslation::TranslationIssue *ritual_ZN20QQmlDebugTranslation16TranslationIssueC1Ev() {
  return new QQmlDebugTranslation::TranslationIssue();
}

//  QQmlDebugTranslation::TranslationIssue::TranslationIssue(const
//      QQmlDebugTranslation::TranslationIssue &other)
extern "C" Q_DECL_EXPORT
QQmlDebugTranslation::TranslationIssue *ritual_ZN20QQmlDebugTranslation16TranslationIssueC1ERKS0_(
    const QQmlDebugTranslation::TranslationIssue *other) {
  return new QQmlDebugTranslation::TranslationIssue(*other);
}

//  reads the data member QString
//      QQmlDebugTranslation::TranslationIssue::language
extern "C" Q_DECL_EXPORT
QString *ritual_get_20QQmlDebugTranslation16TranslationIssue8language(
    QQmlDebugTranslation::TranslationIssue *self) {
  return new QString(self->language);
}

//  writes the data member QString
//      QQmlDebugTranslation::TranslationIssue::language
extern "C" Q_DECL_EXPORT
void ritual_set_20QQmlDebugTranslation16TranslationIssue8language(
    QQmlDebugTranslation::TranslationIssue *self,
    const QString *value) {
  self->language = *value;
}

//  reads the data member Type QQmlDebugTranslation::TranslationIssue::type
extern "C" Q_DECL_EXPORT
QQmlDebugTranslation::TranslationIssue::Type ritual_get_20QQmlDebugTranslation16TranslationIssue4type(
    QQmlDebugTranslation::TranslationIssue *self) {
  return self->type;
}

//  writes the data member Type QQmlDebugTranslation::TranslationIssue::type
extern "C" Q_DECL_EXPORT
void ritual_set_20QQmlDebugTranslation16TranslationIssue4type(
    QQmlDebugTranslation::TranslationIssue *self,
    QQmlDebugTranslation::TranslationIssue::Type value) {
  self->type = value;
}

//  reads the data member CodeMarker
//      QQmlDebugTranslation::TranslationIssue::codeMarker
extern "C" Q_DECL_EXPORT
QQmlDebugTranslation::CodeMarker *ritual_get_20QQmlDebugTranslation16TranslationIssue10codeMarker(
    QQmlDebugTranslation::TranslationIssue *self) {
  return &self->codeMarker;
}

//  writes the data member CodeMarker
//      QQmlDebugTranslation::TranslationIssue::codeMarker
extern "C" Q_DECL_EXPORT
void ritual_set_20QQmlDebugTranslation16TranslationIssue10codeMarker(
    QQmlDebugTranslation::TranslationIssue *self,
    const QQmlDebugTranslation::CodeMarker *value) {
  self->codeMarker = *value;
}

#endif  // QT_CONFIG(qml_debug)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(qml_debug)

//  the QMetaType of QQmlDebugTranslation::TranslationIssue, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlDebugTranslation_TranslationIssue() {
  return new QMetaType(QMetaType::fromType<QQmlDebugTranslation::TranslationIssue>());
}

#endif  // QT_CONFIG(qml_debug)
