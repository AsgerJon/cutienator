//  Written by dev_tooling.RitualGenerator from the records of QtWebEngineCor
//  e/6.12.0/QtWebEngineCore/private/qwebenginecontextmenurequest_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtWebEngineCore/private/qtwebenginecoreglobal_p.h>
#include <QtWebEngineCore/QtWebEngineCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWebEngineCore/private/qwebenginecontextmenurequest_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QWebEngineContextMenuRequestPrivate::~QWebEngineContextMenuRequestPrivate
//      ()
extern "C" Q_DECL_EXPORT
void ritual_ZN35QWebEngineContextMenuRequestPrivateD1Ev(
    QWebEngineContextMenuRequestPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qpoint.h>
#include <QtCore/qurl.h>
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  QWebEngineContextMenuRequestPrivate::QWebEngineContextMenuRequestPrivate(
//      )
extern "C" Q_DECL_EXPORT
QWebEngineContextMenuRequestPrivate *ritual_ZN35QWebEngineContextMenuRequestPrivateC1Ev() {
  return new QWebEngineContextMenuRequestPrivate();
}

//  QWebEngineContextMenuRequestPrivate::QWebEngineContextMenuRequestPrivate(
//      const QWebEngineContextMenuRequestPrivate &other)
extern "C" Q_DECL_EXPORT
QWebEngineContextMenuRequestPrivate *ritual_ZN35QWebEngineContextMenuRequestPrivateC1ERKS_(
    const QWebEngineContextMenuRequestPrivate *other) {
  return new QWebEngineContextMenuRequestPrivate(*other);
}

//  reads the data member bool
//      QWebEngineContextMenuRequestPrivate::m_accepted
extern "C" Q_DECL_EXPORT
bool ritual_get_35QWebEngineContextMenuRequestPrivate10m_accepted(
    QWebEngineContextMenuRequestPrivate *self) {
  return self->m_accepted;
}

//  writes the data member bool
//      QWebEngineContextMenuRequestPrivate::m_accepted
extern "C" Q_DECL_EXPORT
void ritual_set_35QWebEngineContextMenuRequestPrivate10m_accepted(
    QWebEngineContextMenuRequestPrivate *self,
    bool value) {
  self->m_accepted = value;
}

//  reads the data member bool
//      QWebEngineContextMenuRequestPrivate::m_hasImageContent
extern "C" Q_DECL_EXPORT
bool ritual_get_35QWebEngineContextMenuRequestPrivate17m_hasImageContent(
    QWebEngineContextMenuRequestPrivate *self) {
  return self->m_hasImageContent;
}

//  writes the data member bool
//      QWebEngineContextMenuRequestPrivate::m_hasImageContent
extern "C" Q_DECL_EXPORT
void ritual_set_35QWebEngineContextMenuRequestPrivate17m_hasImageContent(
    QWebEngineContextMenuRequestPrivate *self,
    bool value) {
  self->m_hasImageContent = value;
}

//  reads the data member bool
//      QWebEngineContextMenuRequestPrivate::m_isEditable
extern "C" Q_DECL_EXPORT
bool ritual_get_35QWebEngineContextMenuRequestPrivate12m_isEditable(
    QWebEngineContextMenuRequestPrivate *self) {
  return self->m_isEditable;
}

//  writes the data member bool
//      QWebEngineContextMenuRequestPrivate::m_isEditable
extern "C" Q_DECL_EXPORT
void ritual_set_35QWebEngineContextMenuRequestPrivate12m_isEditable(
    QWebEngineContextMenuRequestPrivate *self,
    bool value) {
  self->m_isEditable = value;
}

//  reads the data member bool
//      QWebEngineContextMenuRequestPrivate::m_isSpellCheckerEnabled
extern "C" Q_DECL_EXPORT
bool ritual_get_35QWebEngineContextMenuRequestPrivate23m_isSpellCheckerEnabled(
    QWebEngineContextMenuRequestPrivate *self) {
  return self->m_isSpellCheckerEnabled;
}

//  writes the data member bool
//      QWebEngineContextMenuRequestPrivate::m_isSpellCheckerEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_35QWebEngineContextMenuRequestPrivate23m_isSpellCheckerEnabled(
    QWebEngineContextMenuRequestPrivate *self,
    bool value) {
  self->m_isSpellCheckerEnabled = value;
}

//  reads the data member uint
//      QWebEngineContextMenuRequestPrivate::m_mediaType
extern "C" Q_DECL_EXPORT
uint ritual_get_35QWebEngineContextMenuRequestPrivate11m_mediaType(
    QWebEngineContextMenuRequestPrivate *self) {
  return self->m_mediaType;
}

//  writes the data member uint
//      QWebEngineContextMenuRequestPrivate::m_mediaType
extern "C" Q_DECL_EXPORT
void ritual_set_35QWebEngineContextMenuRequestPrivate11m_mediaType(
    QWebEngineContextMenuRequestPrivate *self,
    uint value) {
  self->m_mediaType = value;
}

//  reads the data member uint
//      QWebEngineContextMenuRequestPrivate::m_mediaFlags
extern "C" Q_DECL_EXPORT
uint ritual_get_35QWebEngineContextMenuRequestPrivate12m_mediaFlags(
    QWebEngineContextMenuRequestPrivate *self) {
  return self->m_mediaFlags;
}

//  writes the data member uint
//      QWebEngineContextMenuRequestPrivate::m_mediaFlags
extern "C" Q_DECL_EXPORT
void ritual_set_35QWebEngineContextMenuRequestPrivate12m_mediaFlags(
    QWebEngineContextMenuRequestPrivate *self,
    uint value) {
  self->m_mediaFlags = value;
}

//  reads the data member uint
//      QWebEngineContextMenuRequestPrivate::m_editFlags
extern "C" Q_DECL_EXPORT
uint ritual_get_35QWebEngineContextMenuRequestPrivate11m_editFlags(
    QWebEngineContextMenuRequestPrivate *self) {
  return self->m_editFlags;
}

//  writes the data member uint
//      QWebEngineContextMenuRequestPrivate::m_editFlags
extern "C" Q_DECL_EXPORT
void ritual_set_35QWebEngineContextMenuRequestPrivate11m_editFlags(
    QWebEngineContextMenuRequestPrivate *self,
    uint value) {
  self->m_editFlags = value;
}

//  reads the data member QPoint
//      QWebEngineContextMenuRequestPrivate::m_position
extern "C" Q_DECL_EXPORT
QPoint *ritual_get_35QWebEngineContextMenuRequestPrivate10m_position(
    QWebEngineContextMenuRequestPrivate *self) {
  return &self->m_position;
}

//  writes the data member QPoint
//      QWebEngineContextMenuRequestPrivate::m_position
extern "C" Q_DECL_EXPORT
void ritual_set_35QWebEngineContextMenuRequestPrivate10m_position(
    QWebEngineContextMenuRequestPrivate *self,
    const QPoint *value) {
  self->m_position = *value;
}

//  reads the data member QUrl
//      QWebEngineContextMenuRequestPrivate::m_filteredLinkUrl
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_35QWebEngineContextMenuRequestPrivate17m_filteredLinkUrl(
    QWebEngineContextMenuRequestPrivate *self) {
  return &self->m_filteredLinkUrl;
}

//  writes the data member QUrl
//      QWebEngineContextMenuRequestPrivate::m_filteredLinkUrl
extern "C" Q_DECL_EXPORT
void ritual_set_35QWebEngineContextMenuRequestPrivate17m_filteredLinkUrl(
    QWebEngineContextMenuRequestPrivate *self,
    const QUrl *value) {
  self->m_filteredLinkUrl = *value;
}

//  reads the data member QUrl
//      QWebEngineContextMenuRequestPrivate::m_unfilteredLinkUrl
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_35QWebEngineContextMenuRequestPrivate19m_unfilteredLinkUrl(
    QWebEngineContextMenuRequestPrivate *self) {
  return &self->m_unfilteredLinkUrl;
}

//  writes the data member QUrl
//      QWebEngineContextMenuRequestPrivate::m_unfilteredLinkUrl
extern "C" Q_DECL_EXPORT
void ritual_set_35QWebEngineContextMenuRequestPrivate19m_unfilteredLinkUrl(
    QWebEngineContextMenuRequestPrivate *self,
    const QUrl *value) {
  self->m_unfilteredLinkUrl = *value;
}

//  reads the data member QUrl
//      QWebEngineContextMenuRequestPrivate::m_mediaUrl
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_35QWebEngineContextMenuRequestPrivate10m_mediaUrl(
    QWebEngineContextMenuRequestPrivate *self) {
  return &self->m_mediaUrl;
}

//  writes the data member QUrl
//      QWebEngineContextMenuRequestPrivate::m_mediaUrl
extern "C" Q_DECL_EXPORT
void ritual_set_35QWebEngineContextMenuRequestPrivate10m_mediaUrl(
    QWebEngineContextMenuRequestPrivate *self,
    const QUrl *value) {
  self->m_mediaUrl = *value;
}

//  reads the data member QString
//      QWebEngineContextMenuRequestPrivate::m_altText
extern "C" Q_DECL_EXPORT
QString *ritual_get_35QWebEngineContextMenuRequestPrivate9m_altText(
    QWebEngineContextMenuRequestPrivate *self) {
  return new QString(self->m_altText);
}

//  writes the data member QString
//      QWebEngineContextMenuRequestPrivate::m_altText
extern "C" Q_DECL_EXPORT
void ritual_set_35QWebEngineContextMenuRequestPrivate9m_altText(
    QWebEngineContextMenuRequestPrivate *self,
    const QString *value) {
  self->m_altText = *value;
}

//  reads the data member QString
//      QWebEngineContextMenuRequestPrivate::m_linkText
extern "C" Q_DECL_EXPORT
QString *ritual_get_35QWebEngineContextMenuRequestPrivate10m_linkText(
    QWebEngineContextMenuRequestPrivate *self) {
  return new QString(self->m_linkText);
}

//  writes the data member QString
//      QWebEngineContextMenuRequestPrivate::m_linkText
extern "C" Q_DECL_EXPORT
void ritual_set_35QWebEngineContextMenuRequestPrivate10m_linkText(
    QWebEngineContextMenuRequestPrivate *self,
    const QString *value) {
  self->m_linkText = *value;
}

//  reads the data member QString
//      QWebEngineContextMenuRequestPrivate::m_titleText
extern "C" Q_DECL_EXPORT
QString *ritual_get_35QWebEngineContextMenuRequestPrivate11m_titleText(
    QWebEngineContextMenuRequestPrivate *self) {
  return new QString(self->m_titleText);
}

//  writes the data member QString
//      QWebEngineContextMenuRequestPrivate::m_titleText
extern "C" Q_DECL_EXPORT
void ritual_set_35QWebEngineContextMenuRequestPrivate11m_titleText(
    QWebEngineContextMenuRequestPrivate *self,
    const QString *value) {
  self->m_titleText = *value;
}

//  reads the data member QString
//      QWebEngineContextMenuRequestPrivate::m_selectedText
extern "C" Q_DECL_EXPORT
QString *ritual_get_35QWebEngineContextMenuRequestPrivate14m_selectedText(
    QWebEngineContextMenuRequestPrivate *self) {
  return new QString(self->m_selectedText);
}

//  writes the data member QString
//      QWebEngineContextMenuRequestPrivate::m_selectedText
extern "C" Q_DECL_EXPORT
void ritual_set_35QWebEngineContextMenuRequestPrivate14m_selectedText(
    QWebEngineContextMenuRequestPrivate *self,
    const QString *value) {
  self->m_selectedText = *value;
}

//  reads the data member QString
//      QWebEngineContextMenuRequestPrivate::m_suggestedFileName
extern "C" Q_DECL_EXPORT
QString *ritual_get_35QWebEngineContextMenuRequestPrivate19m_suggestedFileName(
    QWebEngineContextMenuRequestPrivate *self) {
  return new QString(self->m_suggestedFileName);
}

//  writes the data member QString
//      QWebEngineContextMenuRequestPrivate::m_suggestedFileName
extern "C" Q_DECL_EXPORT
void ritual_set_35QWebEngineContextMenuRequestPrivate19m_suggestedFileName(
    QWebEngineContextMenuRequestPrivate *self,
    const QString *value) {
  self->m_suggestedFileName = *value;
}

//  reads the data member QString
//      QWebEngineContextMenuRequestPrivate::m_misspelledWord
extern "C" Q_DECL_EXPORT
QString *ritual_get_35QWebEngineContextMenuRequestPrivate16m_misspelledWord(
    QWebEngineContextMenuRequestPrivate *self) {
  return new QString(self->m_misspelledWord);
}

//  writes the data member QString
//      QWebEngineContextMenuRequestPrivate::m_misspelledWord
extern "C" Q_DECL_EXPORT
void ritual_set_35QWebEngineContextMenuRequestPrivate16m_misspelledWord(
    QWebEngineContextMenuRequestPrivate *self,
    const QString *value) {
  self->m_misspelledWord = *value;
}

//  reads the data member QStringList
//      QWebEngineContextMenuRequestPrivate::m_spellCheckerSuggestions
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_35QWebEngineContextMenuRequestPrivate25m_spellCheckerSuggestions(
    QWebEngineContextMenuRequestPrivate *self) {
  return &self->m_spellCheckerSuggestions;
}

//  writes the data member QStringList
//      QWebEngineContextMenuRequestPrivate::m_spellCheckerSuggestions
extern "C" Q_DECL_EXPORT
void ritual_set_35QWebEngineContextMenuRequestPrivate25m_spellCheckerSuggestions(
    QWebEngineContextMenuRequestPrivate *self,
    const QList<QString> *value) {
  self->m_spellCheckerSuggestions = *value;
}

//  reads the data member QUrl QWebEngineContextMenuRequestPrivate::m_pageUrl
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_35QWebEngineContextMenuRequestPrivate9m_pageUrl(
    QWebEngineContextMenuRequestPrivate *self) {
  return &self->m_pageUrl;
}

//  writes the data member QUrl
//      QWebEngineContextMenuRequestPrivate::m_pageUrl
extern "C" Q_DECL_EXPORT
void ritual_set_35QWebEngineContextMenuRequestPrivate9m_pageUrl(
    QWebEngineContextMenuRequestPrivate *self,
    const QUrl *value) {
  self->m_pageUrl = *value;
}

//  reads the data member QUrl
//      QWebEngineContextMenuRequestPrivate::m_frameUrl
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_35QWebEngineContextMenuRequestPrivate10m_frameUrl(
    QWebEngineContextMenuRequestPrivate *self) {
  return &self->m_frameUrl;
}

//  writes the data member QUrl
//      QWebEngineContextMenuRequestPrivate::m_frameUrl
extern "C" Q_DECL_EXPORT
void ritual_set_35QWebEngineContextMenuRequestPrivate10m_frameUrl(
    QWebEngineContextMenuRequestPrivate *self,
    const QUrl *value) {
  self->m_frameUrl = *value;
}

//  reads the data member QtWebEngineCore::ReferrerPolicy
//      QWebEngineContextMenuRequestPrivate::m_referrerPolicy
extern "C" Q_DECL_EXPORT
QtWebEngineCore::ReferrerPolicy ritual_get_35QWebEngineContextMenuRequestPrivate16m_referrerPolicy(
    QWebEngineContextMenuRequestPrivate *self) {
  return self->m_referrerPolicy;
}

//  writes the data member QtWebEngineCore::ReferrerPolicy
//      QWebEngineContextMenuRequestPrivate::m_referrerPolicy
extern "C" Q_DECL_EXPORT
void ritual_set_35QWebEngineContextMenuRequestPrivate16m_referrerPolicy(
    QWebEngineContextMenuRequestPrivate *self,
    QtWebEngineCore::ReferrerPolicy value) {
  self->m_referrerPolicy = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QWebEngineContextMenuRequestPrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWebEngineContextMenuRequestPrivate() {
  return new QMetaType(QMetaType::fromType<QWebEngineContextMenuRequestPrivate>());
}
